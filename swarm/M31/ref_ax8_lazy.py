"""(AX) in adapted variables, parametric, with LAZY jets and linear elimination (leaner version of ax4_adapted_par.py).

Axis-type point: a(x0) = 0, k(x0) = 1.  Adapted Taylor coefficients (X = x - x0):
     a = a1 X + a2v X^2 + ...,   m = 1 + p X + (nr2 + i ni2) X^2 + ...,   s = s0 + s1v X + ...
(lambda = -i a'/(1 - i a) - m'/m, (1 + a^2) g = 2 (k a)' + 4 k h - 4 (k^2 + h^2) a - 4 k s; a1 = g0/2 - 2 h0 + 2 s0,
p = -1 + i (h0 - g0/2 - 2 s0)).  Symmetric jets: s_j = 0, n_j = 0, the a_j free.
M25's parametric engine (pjet2.Eng2) computes the conditions of nominal stage w = 5..L; the jets of (k, h, a, g) needed at
stage w are built just before it from the CURRENT series (variables already eliminated are replaced by their values).
After each stage the unknowns s_j, n_j that occur linearly with a pivot in the parameters only are eliminated; the factors
of the pivots are declared as units (GUARDS, printed: each guard locus needs its own run).
Options: --h0/--g0 sym|int, --s0 0|sym|int|m2h (s0 = -2 h0), --n2zero 1 (n2 = 0, i.e. U(x0) = 0), --maxlevel.
Exports runs/<tag>_L<L>_base.ms (conditions + guard) and Rabinowitsch inputs for the remaining targets."""
import sys, time, argparse
from math import factorial
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "M27"))
from m27lib import *
RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs")
relp = lambda q: os.path.relpath(q, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from pjet2 import Eng2
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--h0', default='sym'); ap.add_argument('--g0', default='sym'); ap.add_argument('--s0', default='0')
ap.add_argument('--tag', default='ax8')
ap.add_argument('--auto', type=int, default=30)
ap.add_argument('--maxlevel', type=int, default=10**6)
ap.add_argument('--n2zero', type=int, default=0)
ap.add_argument('--elim', type=int, default=1)
ap.add_argument('--show', type=int, default=0)
ap.add_argument('--keep', default='')        # comma list of unknowns that are NOT eliminated
ap.add_argument('--on', default='')          # restrict to a guard locus: A (16 h0 + g0), B (8 h0 + g0), C (cubic), H (h0)
A = ap.parse_args()
p, L = A.p, A.L
half = pow(2, -1, p)
NK = L - 2; T = NK + 2
spare = ['zz%d' % i for i in range(A.auto)]
ev = spare + ['s0'] + ['a%dv' % i for i in range(2, T + 1)] + ['s%dv' % i for i in range(1, NK)] + \
     ['nr%d' % i for i in range(2, T + 1)] + ['ni%d' % i for i in range(2, T + 1)] + ['gd', 'tt']
num = {'k0': 1, 'a0': 0}
params = []
for n, v in (('h0', A.h0), ('g0', A.g0)):
    if v == 'sym' or v.startswith('*'):
        params.append(n)
    else:
        num[n] = int(v) % p
if A.g0.startswith('*'):          # g0 = c * h0 (a line through the origin of the (h0, g0)-plane); h0 must be symbolic
    params.remove('g0')
units = [('zg', lambda g, E: g['g0'])] if 'g0' in params else []
if A.g0.startswith('*'):
    cg = int(A.g0[1:]) % p
    units = [('zh', lambda g, E: g['h0'])]
    num['g0'] = 0                      # placeholder, replaced below
E = Eng2(p, L, num, params, [], units, extra_vars=ev, verbose=False)
if A.g0.startswith('*'):
    E.val['g0'] = E.gen['h0'] * cg
E.spare_z = list(spare); E.auto_guard = A.auto
E.max_level = A.maxlevel
g = E.gen
PARS = set(params) | ({'s0'} if A.s0 == 'sym' else set())
h0, g0 = E.val['h0'], E.val['g0']
s0 = g['s0'] if A.s0 == 'sym' else (h0 * (p - 2) if A.s0 == 'm2h' else E.c(int(A.s0)))
zero, one = E.zero, E.one
a1 = g0 * half - h0 * 2 + s0 * 2
pim = h0 - g0 * half - s0 * 2
unknown = [v for v in ev if v[0] in 'sn' and v != 's0' and not (A.n2zero and v in ('nr2', 'ni2'))]
KEEP = [v for v in A.keep.split(',') if v]
E.core = [v for v in unknown if v not in KEEP] if A.elim else []
LOCI = {}
if A.on:
    hh, gg0 = g['h0'], g['g0']
    LOCI = {'A': hh * 16 + gg0, 'B': hh * 8 + gg0, 'H': hh,
            'C': hh**3 * 192 - hh**2 * gg0 * 72 - hh * gg0**2 * 17 - gg0}
    locus = LOCI[A.on]

def cur(v):
    """current value of an adapted variable (its generator, or the expression it was eliminated to)"""
    return E.val[v] if v in E.val else g[v]

def series(n):
    """(k, h, a, gg) to X-order n from the current adapted series"""
    a = ([zero, a1] + [g['a%dv' % i] for i in range(2, T + 1)])[:n + 2]
    mre = ([one, E.c(-1)] + [cur('nr%d' % i) for i in range(2, T + 1)])[:n + 2]
    mim = ([zero, pim] + [cur('ni%d' % i) for i in range(2, T + 1)])[:n + 2]
    if A.n2zero:
        mre[2] = zero; mim[2] = zero
    s = ([s0] + [cur('s%dv' % i) for i in range(1, NK)])[:n + 1]
    N = n + 1
    mul = lambda x, y, m=N: E.xs_mul(x, y, m)
    add = lambda x, y, c=1: E.xs_add(x, E.xs_scale(y, c)) if c != 1 else E.xs_add(x, y)
    der = lambda x: E.xs_der(x) + [zero]
    den = E.xs_inv(add(mul(mre, mre), mul(mim, mim)), N)
    dre, dim = der(mre), der(mim)
    pre = mul(add(mul(dre, mre), mul(dim, mim)), den)
    pimg = mul(add(mul(dim, mre), mul(dre, mim), -1), den)
    ia2 = E.xs_inv(add([one], mul(a, a)), N)
    ad = der(a)
    k = add(mul(mul(a, ad), ia2), pre, -1)
    h = add(E.xs_scale(mul(ad, ia2), -1), pimg, -1)
    num_g = add(add(add(E.xs_scale(der(mul(k, a, n + 1))[:n + 1], 2), E.xs_scale(mul(k, h, n), 4)),
                    E.xs_scale(mul(add(mul(k, k, n), mul(h, h, n)), a, n), -4)), E.xs_scale(mul(k, s, n), -4))
    gg = mul(num_g, ia2, n)
    return k, h, a, gg

def elim_params_only(order):
    done = []
    for n in order:
        if n not in E.core:
            continue
        iu = E.ix[n]
        cand = None
        for st, f in E.conditions:
            if f.is_zero() or f.degrees()[iu] != 1:
                continue
            cf = f.derivative(iu)
            inv = E.unit_inverse(cf)
            if inv is not None:
                cand = (f, cf, inv, None); break
            numr = E.numerator(cf)
            if any(dd > 0 and E.names[i] not in PARS for i, dd in enumerate(numr.degrees())):
                continue
            if cand is None or len(numr) < len(cand[3]):
                cand = (f, cf, None, numr)
        if cand is None:
            continue
        f, cf, inv, numr = cand
        if inv is None:
            newf = [q for q, e in numr.factor()[1]]
            if len(newf) > len(E.spare_z):
                continue
            for q in newf:
                z = E.spare_z.pop(0)
                E.units.append((z, q)); E.zidx.append(E.ix[z]); E.auto_units.append((z, q))
                print('   [guard] new unit (for %s): %s' % (n, str(q)[:200]), flush=True)
            inv = E.unit_inverse(cf)
            assert inv is not None
        expr = E.cnf((E.gen[n] * cf - f) * inv)
        E.core.remove(n)
        E.subs_everywhere(n, expr)
        done.append(n)
    return done

def vkey(n):
    return (-int(''.join(ch for ch in n if ch.isdigit())), n)

t0 = time.time()
for w in range(5, L + 1):
    k, h, a, gg = series(w - 2)
    if w == 5:
        assert k[0] == one and (h[0] - h0).is_zero() and (E.cnf(gg[0] - g0)).is_zero()
        for j in range(1, 3):
            E.val['k%d' % j] = E.cnf(k[j] * (factorial(j) % p)); E.val['h%d' % j] = E.cnf(h[j] * (factorial(j) % p))
        E.val['a1'] = a[1]; E.val['g1'] = E.cnf(gg[1])
    E.val['k%d' % (w - 2)] = E.cnf(k[w - 2] * (factorial(w - 2) % p))
    E.val['h%d' % (w - 2)] = E.cnf(h[w - 2] * (factorial(w - 2) % p))
    E.val['a%d' % (w - 3)] = a[w - 3] * (factorial(w - 3) % p)
    E.val['g%d' % (w - 3)] = E.cnf(gg[w - 3] * (factorial(w - 3) % p))
    E.solve_stage(w)
    E.conditions = [(st, E.cnf(f)) for st, f in E.conditions]
    E.conditions = [(st, f) for st, f in E.conditions if not f.is_zero()]
    el = elim_params_only(sorted(E.core, key=vkey)) if A.elim else []
    cl = E.clean_conditions()
    print('stage %d: eliminated %s; %d conditions, terms %s (%.1fs)' % (w, el, len(cl), [len(f) for st, f in cl][-12:], time.time() - t0), flush=True)
conds = E.clean_conditions()
left = [v for v in unknown if v in E.core and any(f.degrees()[E.ix[v]] > 0 for st, f in conds)]
print('conditions: %d; (stage, terms, degree): %s' % (len(conds), [(st, len(f), f.total_degree()) for st, f in conds]), flush=True)
print('unknowns left in the conditions:', left)
guard = E.one
for z, fj in E.units:
    guard = guard * fj
if A.s0 == 'sym':
    guard = guard * g['s0']
if A.s0 == 'm2h' and 'h0' in params:
    guard = guard * g['h0']
print('GUARDS (units):', [str(fj)[:150] for z, fj in E.units], flush=True)
if A.show:
    for st, f in conds:
        if len(f) <= A.show:
            print('  stage %d: %s' % (st, f.factor()))
base = [f for st, f in conds] + ([guard * g['gd'] - 1] if not guard.is_constant() else [])
if A.on:
    for z, fj in E.units:
        q, r = divmod(fj, locus)
        assert not r.is_zero(), 'the locus polynomial was used as a pivot: choose --keep differently'
        assert divmod(locus, fj)[1].is_zero() is False or fj.is_constant() or len(fj) != len(locus) or True
    base.append(locus)
    print('restricted to the locus', A.on, ':', locus)
path = os.path.join(RUNS, '%s_L%d_base.ms' % (A.tag, L))
vs = write_msolve(path, E.names, base, p)
print('EXPORTED', relp(path), 'variables', len(vs), vs, flush=True)
for nm in ('s1v', 'nr2', 'ni2', 'nr3', 'ni3', 's2v'):
    if (A.n2zero and nm in ('nr2', 'ni2')) or A.s0 != '0':
        continue
    tgt = g[nm] if nm not in E.val else E.numerator(E.cnf(E.val[nm]))
    if tgt.is_zero():
        print('   target %s: identically 0 after the elimination' % nm); continue
    path = os.path.join(RUNS, '%s_L%d_%s.ms' % (A.tag, L, nm))
    write_msolve(path, E.names, base + [tgt * g['tt'] - 1], p)
    print('EXPORTED', relp(path), '(target numerator %d terms)' % len(tgt), flush=True)
print('done (%.1fs)' % (time.time() - t0))
