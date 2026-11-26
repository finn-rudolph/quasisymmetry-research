"""M97: U35, second step.  u35.py: kappa_6 dRow . k(g) = O(g^2) identically for the rows read by F1, F2 and for all
rows read by F1..F4 except x^3 z^3 (= R3), where the g^1 coefficient is 400 P3, and the row x^3 y^2 z (read by F5's
l5o: M99's rho), where it is 3600 P5, with
  P3 = e3_1 h^2 + 5 e3_2 h^2 - 4 e3_2 h s + h^2 s + 24 e3_0 s^2 + 24 e3_0 e3_3 + 2 e3_1 e3_3 + 10 e3_2 e3_3 + 2 e3_3 h
       + 4 e4_4 h + 4 e4_4 s - 3 e4_1 + e4_3,
  P5 = h^5 - h^4 s + 4 e3_3 h^3 - 4 e3_3 h^2 s + 4 e3_3^2 h + 6 e3_0 h^2 - 2 e3_2 h^2 - h^3 - 4 e3_3^2 s + 12 e3_0 e3_3
       - 4 e3_2 e3_3 - 2 e3_3 h - e4_0 + e4_1   (re-derived here from u35.py's rows, then compared).
Here: (1) P3 and P5 against the stage-9 conditions: is P3 a combination of the stage-9 rows (mod g)?  Tested by
composing with the constant-pivot substitution of M40's stage-9 model (reduce_even; (h, g, s) symbolic): the g-parts
of P3 o esub, and (2) at g = 0, P3 and P5 on (AX0)'s stage-9 curve: carried through prior/z0lib.py's eliminations
and evaluated at the 2311 points of the h-line h = 3 (msolve's parametrisation, scratch/line).  Exact mod p.
usage: swarm/sw run M97 swarm/M97/u35b.py P [LINE.answer PKL]
Last updated 2026-11-26 12:35 by M97 (Claude Opus 5.5)
"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
sys.path.insert(0, os.path.join(HERE, 'prior'))
from m40_engine import Model
import m40_red

p = int(sys.argv[1])
t0 = time.time()


def polys_in(ctx):
    G = dict(zip(ctx.names(), ctx.gens()))
    h, s = G['hh'], G['ss']
    e = lambda n: G[n]
    P3 = (e('e3_1') * h ** 2 + 5 * e('e3_2') * h ** 2 - 4 * e('e3_2') * h * s + h ** 2 * s + 24 * e('e3_0') * s ** 2
          + 24 * e('e3_0') * e('e3_3') + 2 * e('e3_1') * e('e3_3') + 10 * e('e3_2') * e('e3_3') + 2 * e('e3_3') * h
          + 4 * e('e4_4') * h + 4 * e('e4_4') * s - 3 * e('e4_1') + e('e4_3'))
    P5 = (h ** 5 - h ** 4 * s + 4 * e('e3_3') * h ** 3 - 4 * e('e3_3') * h ** 2 * s + 4 * e('e3_3') ** 2 * h
          + 6 * e('e3_0') * h ** 2 - 2 * e('e3_2') * h ** 2 - h ** 3 - 4 * e('e3_3') ** 2 * s + 12 * e('e3_0') * e('e3_3')
          - 4 * e('e3_2') * e('e3_3') - 2 * e('e3_3') * h - e('e4_0') + e('e4_1'))
    return {'P3': P3, 'P5': P5}


# (1) (h, g, s) symbolic
M9 = Model(p, 9, verbose=False)
B = M9.build(0, 0, 0, params={'hh': (1, 0, 0), 'gg': (0, 1, 0), 'ss': (0, 0, 1)}, verbose=False)
Rd = m40_red.reduce_even(B, verbose=True)
ctx = B['ctx']
names = list(ctx.names())
ig = names.index('gg')
low = {}
for st, mon, f in B['inv']:
    if not f.is_zero():
        low[(st, tuple(int(x) for x in mon))] = f
for lab, P in polys_in(ctx).items():
    Q = P.compose(*Rd['esub'])
    parts = {}
    for m in Q.monoms():
        parts[m[ig]] = parts.get(m[ig], 0) + 1
    Q0 = ctx.from_dict({m: c for m, c in Q.to_dict().items() if m[ig] == 0})
    print('(1) %s o esub: %s, variables %s; g-powers (terms) %s; at g = 0: %s' % (lab, 'ZERO' if Q.is_zero() else
          '%d terms' % len(Q), [n for n, d in zip(names, Q.degrees()) if d],
          dict(sorted(parts.items())), 'zero' if Q0.is_zero() else '%d terms, variables %s'
          % (len(Q0), [n for n, d in zip(names, Q0.degrees()) if d])), flush=True)
    if lab == 'P3':
        E = low[(5, (0, 1, 0))]
        print('    the full row E_5(0,1,0) (g symbolic): %d terms, variables %s; E + 4 P3 = %s' % (len(E),
              [n for n, d in zip(names, E.degrees()) if d], E + 4 * P))
    # is P (before substitution) one of the rows, up to a factor?  compare with the rows of stage <= 6
    for key, f in low.items():
        if key[0] <= 6:
            r = f.compose(*[g if n != 'gg' else ctx.from_dict({}) for n, g in zip(names, ctx.gens())])
            if not r.is_zero() and len(r) == len(P.compose(*[g if n != 'gg' else ctx.from_dict({}) for n, g in
                                                           zip(names, ctx.gens())])):
                q, rem = divmod(P, r)
                if rem.is_zero():
                    print('    %s = (%s) x row %s at g = 0' % (lab, q, key), flush=True)
print('(1) done (%.1fs)' % (time.time() - t0), flush=True)

# (2) at g = 0 on the curve
if len(sys.argv) > 3:
    from flint import nmod_poly
    import z0lib
    from qslib import msolve
    ans_path, pkl = sys.argv[2], sys.argv[3]
    M9b = Model(p, 9, verbose=False)
    B0 = M9b.build(0, 0, 0, params={'hh': (1, 0, 0), 'ss': (0, 0, 1)}, verbose=False)
    R0 = m40_red.reduce_even(B0, verbose=False)
    C = z0lib.load(pkl, verbose=False)
    ctxz, nz = C['ctx'], C['names']

    def toz(f):
        n0 = list(B0['ctx'].names())
        d = {}
        for mon, c in f.to_dict().items():
            e = [0] * len(nz)
            for j, ej in enumerate(mon):
                if ej:
                    e[nz.index(n0[j])] = ej
            d[tuple(e)] = c
        return ctxz.from_dict(d)
    unit_idx = [nz.index('hh'), nz.index('ss')]
    kapn = C['kap'] * pow(int(C['kap'].leading_coefficient()), -1, p)

    def subst(f, i, num, cf, divs=()):
        d = f.degrees()[i]
        if not d:
            return f
        acc = ctxz.from_dict({})
        for k, ck in m40_red._coeffs_in(f, i, ctxz).items():
            acc = acc + ck * num ** k * cf ** (d - k)
        acc = m40_red._strip_units(acc, unit_idx, ctxz)
        for gdiv in divs:
            while not acc.is_zero():
                q, r = divmod(acc, gdiv)
                if r.is_zero():
                    acc = q
                else:
                    break
        return acc
    ans = msolve.parse_answer(open(ans_path).read(), mode='solve')
    par = ans.parametrization()
    w = nmod_poly(list(par.eliminant), p)
    X = {v: nmod_poly(num, p) for v, (num, den) in par.coordinates().items()}
    X['hh'] = nmod_poly([3], p)
    cache = {}

    def ev(f):
        acc = nmod_poly([0], p)
        for mon, c in zip(f.monoms(), f.coeffs()):
            t = nmod_poly([int(c)], p)
            for i, k in enumerate(mon):
                if k:
                    key = (i, k)
                    if key not in cache:
                        cache[key] = (X[nz[i]] ** k) % w
                    t = (t * cache[key]) % w
            acc += t
        return acc % w
    for lab, P in polys_in(B0['ctx']).items():
        f = toz(P.compose(*R0['esub']))
        for var, num, cf in C['elim']:
            f = subst(f, nz.index(var), num, cf)
        for var, num, cf in C['elim2']:
            f = subst(f, nz.index(var), num, cf, divs=(kapn,))
        if f.is_zero():
            print('(2) %s vanishes identically on the core (after the substitutions)' % lab, flush=True)
            continue
        v = ev(f)
        print('(2) %s on the curve over h = 3: %d terms in %s; zero at %d of %d points'
              % (lab, len(f), [n for n, d in zip(nz, f.degrees()) if d], w.gcd(v).degree() if not v.is_zero()
                 else w.degree(), w.degree()), flush=True)
print('done (%.1fs)' % (time.time() - t0), flush=True)
