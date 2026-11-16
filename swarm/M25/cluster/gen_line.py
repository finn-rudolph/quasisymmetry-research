#!/usr/bin/env python3
"""M25 cluster generator: msolve inputs for the line system with symbolic parameters.

Runs from a clean checkout of branch swarm (python-flint only):
    python3 swarm/M25/cluster/gen_line.py MODE --sym <names> --pars <values> --p <prime> --L <stage> --out <file>
and prints `EXPORTED <file>` when the msolve input is written.  The prime must be 1 mod 4 (65521, 32009, 2147483629, ...).

Modes (notation: swarm/M25/theorem.md, Lemma 3; dilation normalisation k0 = 1):
  generic     parameters h0, a0, g0, s0; unknowns k1,k2,k3,h1,h2,g1,g2 (h3 by CA).  Expected answer at L = 10: [1].
              The exported ideal is saturated by the product of the declared units (g0, a0, a0^2+1, s0, h0 if symbolic).
  umbilic     h = 0 identically on the line; parameters a0, g0, s0.  Expected answer at L = 9: [1].
  zerostrain  s = 0 identically on the line; parameters h0, a0, g0; targets U_re, U_im (u0'' = 0).  Two inputs are
              written (<out>.re.ms, <out>.im.ms), each with the Rabinowitsch equation target*tt - 1.  Expected at L = 9: [1], [1].
For every mode: `--sym` lists the parameters kept symbolic; the others take the integer values of `--pars`
(order h0,a0,g0,s0 / a0,g0,s0 / h0,a0,g0).  Memory grows quickly with the number of symbolic parameters
(umbilic with 3: 3 GB; generic and zerostrain with 2 or more: tens of GB expected).

What the answer means.  [1] (unit ideal): for every value of the symbolic parameters in the algebraic closure of F_p at
which the declared units do not vanish there is no jet of the stated kind (generic, umbilic), resp. the target vanishes on
every jet (zerostrain).  A non-unit answer is a finding: rerun msolve with elimination of the unknowns (`-e <number of
unknowns>` after reordering) to get the exceptional parameter locus; complex-only loci are expected to be possible
(M22 / M24 found 4h^2 + k^2 = 0).
"""
import sys, os, time, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from pjet2 import *


def write_ms(path, E, polys, p):
    used = set()
    for f in polys:
        for i, d in enumerate(f.degrees()):
            if d:
                used.add(E.names[i])
    vs = [n for n in E.names if n in used]
    with open(path, 'w') as fh:
        fh.write(','.join(vs) + '\n' + str(p) + '\n')
        fh.write(',\n'.join(str(f).replace(' ', '') for f in polys) + '\n')
    return vs


def unit_list(sym, with_h=True, with_s=True, with_e=False):
    units = []
    if 'g0' in sym:
        units.append(('zg', lambda g, E: g['g0']))
    if 'a0' in sym:
        units += [('za', lambda g, E: g['a0']), ('zp', lambda g, E: g['a0'] + E.I), ('zm', lambda g, E: g['a0'] - E.I)]
    if with_s and 's0' in sym:
        units.append(('zs', lambda g, E: g['s0']))
    if with_h and 'h0' in sym:
        units.append(('zh', lambda g, E: g['h0']))
    if with_e and ('h0' in sym or 'g0' in sym):
        units.append(('ze', lambda g, E: E.val['h0'] * 8 + E.val['g0']))
    return units


def saturation(E):
    prod = E.one
    for z, fj in E.units:
        prod = prod * fj
    return prod * E.gen['gd'] - 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['generic', 'umbilic', 'zerostrain'])
    ap.add_argument('--sym', default='')
    ap.add_argument('--pars', default='')
    ap.add_argument('--p', type=int, default=65521)
    ap.add_argument('--L', type=int, default=0)
    ap.add_argument('--out', default='')
    ap.add_argument('--umbilic', type=int, default=0)   # zerostrain only: also h = 0 identically (parameters a0, g0)
    ap.add_argument('--e0', type=int, default=0)        # zerostrain only: also 8kh + g = 0 identically (parameters h0, a0)
    A = ap.parse_args()
    p = A.p
    assert p % 4 == 1, 'the prime must be 1 mod 4'
    sym = [n for n in A.sym.split(',') if n]
    t0 = time.time()
    if A.mode == 'generic':
        names = ('h0', 'a0', 'g0', 's0'); L = A.L or 10
    elif A.mode == 'umbilic':
        names = ('a0', 'g0', 's0'); L = A.L or 9
    else:
        names = ('a0', 'g0') if A.umbilic else (('h0', 'a0') if A.e0 else ('h0', 'a0', 'g0')); L = A.L or 9
    default = {'h0': 5, 'a0': 7, 'g0': 11, 's0': 13}
    vals = dict(default)
    if A.pars:
        vals.update(dict(zip(names, [int(v) for v in A.pars.split(',')])))
    assert all(n in names for n in sym), 'unknown parameter name'
    num = {'k0': 1}
    for n in names:
        if n not in sym and n != 's0':
            num[n] = vals[n]
    out = A.out or os.path.join(os.path.dirname(HERE), 'runs', 'cl_%s_%s_p%d_L%d' % (A.mode, '_'.join(sym) or 'none', p, L))
    print('M25 gen_line: mode %s, p = %d, L = %d, symbolic %s, numeric %s' % (A.mode, p, L, sym, {n: vals[n] for n in names if n not in sym}), flush=True)

    if A.mode in ('generic', 'umbilic'):
        if A.mode == 'umbilic':
            for j in range(L):
                num['h%d' % j] = 0
            core = ['k1', 'k2', 'k3', 'g1', 'g2']
        else:
            core = ['k1', 'k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2']
        units = unit_list(sym, with_h=(A.mode == 'generic'))
        jetpars = [n for n in sym if n != 's0']
        E = Eng2(p, L, num, jetpars, core, units, extra_vars=['s0', 'gd'], verbose=True)
        E.params = list(sym)
        s0 = E.gen['s0'] if 's0' in sym else E.c(vals['s0'])
        h0, a0, g0, k1 = E.val['h0'], E.val['a0'], E.val['g0'], E.val['k1']
        # (E0) at k0 = 1:  2 a1 = 4 s - 2 k1 a - 4 h + 4 (1 + h^2) a + (1 + a^2) g
        E.val['a1'] = (s0 * 4 - h0 * 4 + (h0 * h0 + 1) * a0 * 4 + (a0 * a0 + 1) * g0 - k1 * a0 * 2) * pow(2, -1, p)
        for w in range(5, L + 1):
            E.solve_stage(w)
            el = E.solve_core_linear()
            print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions (%.1fs)' % (w, el, E.core, E.pending, len(E.conditions), time.time() - t0), flush=True)
        conds = [f for st, f in E.clean_conditions()]
        print('conditions: %d, terms %s' % (len(conds), [len(f) for f in conds]), flush=True)
        for m in E.guard_log:
            print('GUARD NOTE:', m)
        if E.units:
            conds.append(saturation(E))
        path = out + '.ms'
        vs = write_ms(path, E, conds, p)
        print('variables:', vs)
        print('EXPORTED', path, flush=True)
    else:
        core = ['k1', 'h1', 'g1', 'k2', 'h2', 'g2', 'k3', 'h3']
        if A.umbilic:
            for j in range(L):
                num['h%d' % j] = 0
            core = ['k1', 'g1', 'k2', 'g2', 'k3']
        units = unit_list(sym, with_s=False, with_e=not (A.umbilic or A.e0))
        if A.e0:
            core = [c for c in core if c[0] != 'g']
            num.pop('g0', None)
        E = Eng2(p, L, num, sym, core, units, extra_vars=['tt', 'gd'], verbose=True)
        E.strain_zero = True
        from math import comb

        def set_g(j):
            tot = E.zero
            for i in range(j + 1):
                tot = tot + E.val['k%d' % i] * E.val['h%d' % (j - i)] * comb(j, i)
            E.val['g%d' % j] = tot * (p - 8)
        if A.e0:
            for j in range(0, 3):
                set_g(j)
        for w in range(5, L + 1):
            if A.e0 and w - 3 >= 3:
                for nm in ('k%d' % (w - 3), 'h%d' % (w - 3)):
                    if nm not in E.val:
                        E.val[nm] = E.gen[nm]
                        if nm not in E.pending:
                            E.pending.append(nm)
                set_g(w - 3)
            E.solve_stage(w)
            el = E.solve_core_linear()
            print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions (%.1fs)' % (w, el, E.core, E.pending, len(E.conditions), time.time() - t0), flush=True)
        conds = [f for st, f in E.clean_conditions()]
        print('conditions: %d, terms %s' % (len(conds), [len(f) for f in conds]), flush=True)
        for m in E.guard_log:
            print('GUARD NOTE:', m)
        kx = E.taylor('k%d', 3); hx = E.taylor('h%d', 3); gx = E.taylor('g%d', 2)
        ax = E.a_series_zero_strain(kx, hx, gx, 2)
        a_0, a_1, a_2 = ax[0], ax[1], ax[2] * 2
        k_0, k_1, h_0, h_1 = E.val['k0'], E.val['k1'], E.val['h0'], E.val['h1']
        Ure = E.numerator(a_1 * h_0 * (-2) + (k_0 * k_0 - h_0 * h_0 - k_1) + (k_0 * h_0 * 2 - h_1) * a_0)
        Uim = E.numerator(-a_2 + a_1 * k_0 * 2 + (k_0 * h_0 * 2 - h_1) - (k_0 * k_0 - h_0 * h_0 - k_1) * a_0)
        sat = [saturation(E)] if E.units else []
        for nm, U in (('re', Ure), ('im', Uim)):
            if U.is_zero():
                print('target', nm, 'vanishes identically'); continue
            path = out + '.%s.ms' % nm
            vs = write_ms(path, E, conds + [U * E.gen['tt'] - 1] + sat, p)
            print('variables:', vs)
            print('EXPORTED', path, flush=True)
    print('done in %.1f s' % (time.time() - t0))


if __name__ == '__main__':
    main()
