"""M26: (S0) at stage 9 over Q (formulation J; X29's ParametricModel / InvariantModel with prime = 0, M22's line conditions).

Mode 'slice':  all of (a,h,k,r,t = -r) rational.  The model reduces (constant pivots only) to polynomial equations over Q
               in the remaining kernel coordinates; the script computes the reduced Groebner basis with python-flint /
               sympy when there is a single active variable (gcd), and reports whether alpha_y, alpha_z vanish on it.
Mode 'param':  (h, omega) free at fixed a: writes a Singular script that tests, over Q, whether an explicit polynomial in
               omega alone (without real zeros) lies in the Rabinowitsch ideals  <core, T*alpha - 1>.
Usage: swarm/sw run M26 swarm/M26/audit/s0_exactQ.py slice "1,1,1,1;2,-1,1,3"
       swarm/sw run M26 swarm/M26/audit/s0_exactQ.py param 1 <outdir>
"""
import os, sys, time
from fractions import Fraction
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
os.chdir(ROOT)
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from line_model import line_condition, u2_coords      # noqa: E402
from wline_model import dyG_series, build              # noqa: E402


def slice_mode(specs):
    import sympy as sp
    for spec in specs:
        a, h, k, r = spec.split(',')
        t = r[1:] if r.startswith('-') else ('-' + r if r != '0' else '0')
        pars = [a, h, k, r, t]
        t0 = time.time()
        M = build(9, pars, 0, 'all', True, verbose=False)
        names = list(M.names)
        u2 = u2_coords(M)
        eqs = [e for e in M.eqs if e]
        active = sorted(set(j for e in eqs for j, dg in enumerate(e.degrees()) if dg > 0))
        act = [names[j] for j in active]
        res = dict(pars=pars, equations=len(eqs), active=act, seconds=round(time.time() - t0, 1))
        syms = {n: sp.Symbol(n) for n in names}
        def to_sp(f):
            return sp.sympify(str(f).replace('^', '**'), locals=syms)
        ay, az = to_sp(u2['ux_110']), to_sp(u2['ux_101'])
        if len(act) == 0:
            res['variety'] = 'no equation left (all coordinates eliminated)'
            res['alpha_y'], res['alpha_z'] = str(ay), str(az)
            res['S0_over_Q'] = (ay == 0 and az == 0)
        elif len(act) == 1:
            v = syms[act[0]]
            gcd = sp.Poly(0, v)
            for e in eqs:
                gcd = sp.gcd(gcd, sp.Poly(to_sp(e), v))
            gcd = gcd.monic()
            res['gcd'] = str(gcd.as_expr())
            # alpha vanishes on the zero set of gcd iff gcd's squarefree part divides alpha
            sqf = sp.Poly(sp.sqf_part(gcd.as_expr()), v)
            oky = sp.rem(sp.Poly(ay, v), sqf).is_zero if ay != 0 else True
            okz = sp.rem(sp.Poly(az, v), sqf).is_zero if az != 0 else True
            res['alpha_y'], res['alpha_z'] = str(ay), str(az)
            res['S0_over_Q'] = bool(oky and okz)
        else:
            G = sp.groebner([to_sp(e) for e in eqs], *[syms[n] for n in act], order='grevlex')
            res['groebner'] = [str(g) for g in G.exprs][:8]
            rad_ok = all(G.contains(sp.expand(al**3)) for al in (ay, az) if al != 0)
            res['alpha_y'], res['alpha_z'] = str(ay), str(az)
            res['S0_over_Q'] = bool(rad_ok)
        print(res, flush=True)


def param_mode(a, outdir, mmax=3, seconds=900, lift=False):
    """(h, omega) free at fixed a, over Q: Singular membership tests for the Rabinowitsch ideals."""
    import subprocess
    from parametric_model import ParametricModel
    L = 9
    pars = [a, '1', '1', '1', '-1']
    M = ParametricModel(L, pars, ['h', 'omega'], 0, (), rank=False, relations={})
    M.span = False
    names = list(M.names)
    for lev in range(3, L + 1):
        last = (lev == L and lev >= 4)
        M.step(lev, last)
        if not last:
            M.eqs.append(line_condition(M, lev))
            M.eqs.append(dyG_series(M, lev - 3)[lev - 3])
            M.eliminate(lev)
    u2 = u2_coords(M)
    eqs = [e for e in M.eqs if e]
    active = sorted({j for e in eqs for j, d in enumerate(e.degrees()) if d > 0})
    par = [n for n in ('h', 'omega')]
    kern = [names[j] for j in active if names[j] not in par]
    fa = Fraction(a)
    A2 = 4 * fa.denominator**2
    # the two candidate polynomials without real zeros:  P1 = 4 omega^2 + 1,  P2 = (2 omega - a)^2 + 1
    P1 = '(4*omega^2+1)'
    P2 = '((2*omega-(%s))^2+1)' % a
    tag = 's0Q_a%s' % a.replace('/', 'o').replace('-', 'm')
    out = {}
    for test, target, cands in (('alpha_y', u2['ux_110'], ['%s^%d' % (P1, m) for m in range(1, mmax + 1)]),
                                ('alpha_z', u2['ux_101'], ['%s^%d*%s^%d' % (P1, m, P2, n) for m in range(1, mmax + 1) for n in (2, 3, 4)])):
        vs = ['T'] + kern[::-1] + par
        lines = ['ring R = 0,(%s),dp;' % ','.join(vs), 'option(redSB);']
        gens = [str(e).replace(' ', '') for e in eqs] + ['T*(%s)-1' % str(target).replace(' ', '')]
        lines.append('ideal I = ' + ',\n'.join(gens) + ';')
        lines.append('ideal G = std(I);')
        lines.append('"STD_SIZE", size(G);')
        for c in cands:
            lines.append('poly f = %s; "MEMBER %s", (reduce(f, G) == 0); kill f;' % (c, c))
        lines.append('ideal E = eliminate(G, %s);' % '*'.join(vs[:-2]))
        lines.append('"ELIM"; E;')
        lines.append('quit;')
        src = os.path.join(outdir, '%s_%s.sing' % (tag, test))
        open(src, 'w').write('\n'.join(lines) + '\n')
        t0 = time.time()
        r = subprocess.run('ulimit -v 2000000; taskset -c 0-3 timeout %d Singular -q < %s' % (seconds, src), shell=True,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        txt = r.stdout
        out[test] = txt
        print('=== a = %s, test %s: %d generators, variables %s; Singular rc %d, %.1f s' % (a, test, len(gens), vs, r.returncode, time.time() - t0))
        print(txt[-1500:], flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'slice':
        slice_mode(sys.argv[2].split(';'))
    elif sys.argv[1] == 'param':
        param_mode(sys.argv[2], sys.argv[3])
