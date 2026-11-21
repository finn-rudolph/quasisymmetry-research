"""M63 e4: the five obstruction functions F1..F5 (NOTES.md item 5) at all invariant stage-9 jets of a slice, in M40's
engine, exact mod p over the Galois orbits.
  F1 = [x z^5] Phi_6,  F2 = [x y z^4] Phi_6,  F3 = (3 [x^3 z^3] + [x y^2 z^3]) Phi_6,
  F4 = ([x^3 y z^2] + [x y^3 z^2] - 12 (h+2s) [x^3 z^3]) Phi_6,
  F5 = 2240 h s ([x^3 y^2 z] + 2 [x y^4 z] - 2 (h+2s) ([x^3 y z^2] - [x y^3 z^2])) Phi_6 - Omega(y) [x^3 z^3] Phi_6.
Checks at every orbit: the F_i do not depend on the free coordinates or on the level-9 coordinates (two random
evaluations); "all F_i = 0" <=> rank [A|b] = rank A (the pointwise stage-10 decision of M40); rank A; Omega.
Output (--save): the F_i as polynomials in T = nr2 + c ni2 modulo the minimal polynomial of T over the fibre
(CRT over the orbits), for the comparison with CORE10 (e5_core10_match.py).
usage: swarm/sw run M63 swarm/M63/e4_functions.py p h g s [--save file.json] [--c 7]
Last updated 2026-11-21 by M63 (Claude Fable 5.2)
"""
import sys, time, json, random
import numpy as np
import m63lib as L
from m63lib import mp, modp
from flint import nmod_poly, nmod_mat

args = sys.argv[1:]
p = int(args[0])
h, g, s = args[1:4]
save = args[args.index('--save') + 1] if '--save' in args else None
cT = int(args[args.index('--c') + 1]) if '--c' in args else 7
t0 = time.time()
chart = args[args.index('--chart') + 1] if '--chart' in args else None
sl = L.Slice(p, h, g, s, chart=chart)
hh, gg, ss = [modp(a, p) for a in sl.hgs]
M10 = sl.M10
names3, Tm3 = L.to_canon(M10, 3, 'even')
mons = sl.mons10
row = {m: i for i, m in enumerate(mons)}
e3 = [n for n in sl.names9 if n.startswith('e3_')]
rnd = random.Random(5)


def klist(x, d):
    """coefficients of an element of K = F_p[theta]/phi (degree d) as a list of d residues"""
    if d == 1:
        return [int(str(x)) % p]
    c = [int(v) for v in x.to_list()]
    return (c + [0] * d)[:d]


def poly_in(Tel, vals, K, d):
    """minimal polynomial m of Tel over F_p (requires degree d) and, for each v in vals, the polynomial P of degree
    < d with P(Tel) = v; coefficient lists (low degree first)"""
    pw = [K(1)]
    for k in range(d):
        pw.append(pw[-1] * Tel)
    Am = nmod_mat(d, d, [klist(pw[k], d)[i] for i in range(d) for k in range(d)], p)
    if Am.rank() < d:
        return None, None
    def solve(v):
        rhs = nmod_mat(d, 1, klist(v, d), p)
        sol = Am.solve(rhs)
        return [int(sol[i, 0]) for i in range(d)]
    top = solve(pw[d])
    m = [(-c) % p for c in top] + [1]
    return m, [solve(v) for v in vals]


res = []
allF = []
for ob in sorted(sl.orbits, key=lambda o: o.deg):
    K = ob.K
    d = ob.deg
    sy = sl.system(ob)
    A = [sy['Af'][i] + sy['A9'][i] for i in range(12)]
    rA = mp.rank_K(A, K)
    rAb = mp.rank_K([A[i] + [sy['b'][i]] for i in range(12)], K)
    v0 = sy['v0']
    c3 = L.kmul(L.kmat(Tm3, K), [[v0[n]] for n in e3], K)
    s03, s23, g3, k3 = [c[0] for c in c3]
    names9 = sl.B['names']
    q = mp.eval_poly(sl.q, names9, {**v0, 'zz': K(0)}, K)
    r = mp.eval_poly(sl.r, names9, {**v0, 'zz': K(0)}, K)
    assert (q + 2 * k3 + K(4 * hh * ss)).is_zero() and (r + 6 * s03).is_zero()
    Om = (K(40320 * hh) * (s03 - s23) + K(161280 * ss) * g3
          + q * K(134400 * hh * hh + 134400 * hh * ss - 107520 * ss * ss)
          + K(967680 * hh ** 3 * ss - 436800 * hh * hh * gg * ss + 322560 * hh * hh * ss * ss
              - 430080 * hh * gg * ss * ss - 967680 * hh * ss ** 3 + 13440 * hh * ss - 10080 * gg * ss))

    def Fs(Phi):
        R3 = Phi[row[(3, 0, 3)]]
        F1 = Phi[row[(1, 0, 5)]]
        F2 = Phi[row[(1, 1, 4)]]
        F3 = K(3) * R3 + Phi[row[(1, 2, 3)]]
        F4 = Phi[row[(3, 1, 2)]] + Phi[row[(1, 3, 2)]] - K(12 * (hh + 2 * ss)) * R3
        l5o = (Phi[row[(3, 2, 1)]] + K(2) * Phi[row[(1, 4, 1)]]
               - K(2 * (hh + 2 * ss)) * (Phi[row[(3, 1, 2)]] - Phi[row[(1, 3, 2)]]))
        F5 = K(2240 * hh * ss) * l5o - Om * R3
        if ss == 0:          # s = 0: the five constant functionals (NOTES item 5); l5o is a sixth where Omega_0 = 0
            return [F1, F2, R3, Phi[row[(1, 2, 3)]], Phi[row[(3, 1, 2)]] + Phi[row[(1, 3, 2)]], l5o, R3]
        return [F1, F2, F3, F4, F5, l5o, R3]
    F = Fs(sy['b'])
    # independence of the fibre and of the level-9 coordinates: a second evaluation at random values
    fv = {n: rnd.randrange(1, p) for n in sl.free}
    ev = {n: rnd.randrange(1, p) for n in sl.e9}
    Fb = Fs(sl.F10(ob, sl.point(ob, fv), ev))
    indep = all((x - y).is_zero() for x, y in zip(F[:5], Fb[:5]))
    indep6 = (F[5] - Fb[5]).is_zero()
    zero = [x.is_zero() for x in F[:5]]
    ext = (rA == rAb)
    if (hh * gg * ss) % p:
        ok = (ext == all(zero))
    elif (hh * gg) % p:
        ok = (ext == (all(zero) and (F[5].is_zero() or not Om.is_zero()))) and (rA == (7 if not Om.is_zero() else 6))
    else:
        ok = None
    print('orbit deg %3d: rank A %d, rank [A|b] %d; F1..F5 zero: %s; independent of fibre and e9: %s (l5o alone: %s); '
          'Omega zero: %s; criterion agrees with rank test: %s (%.1fs)'
          % (d, rA, rAb, ''.join('Z' if z else '.' for z in zero), indep, indep6, Om.is_zero(), ok,
             time.time() - t0), flush=True)
    Tel = q * K(pow(2, -1, p)) - K(cT) * r * K(pow(2, -1, p))        # nr2 + c ni2
    extra = [Om * F[i] for i in range(4)] + [q * F[i] for i in range(5)]      # candidates for CORE10's fifth function
    allF.append((d, K, Tel, F[:5] + extra))
print('points with all five F_i = 0 (stage-10 jets): %d of %d'
      % (sum(d for d, K, Tel, F in allF if all(x.is_zero() for x in F[:5])), sum(d for d, K, Tel, F in allF)))
for i in range(5):
    print('F%d vanishes at %d of the points' % (i + 1, sum(d for d, K, Tel, F in allF if F[i].is_zero())))

if save:
    NF_ = len(allF[0][3])
    mods, Ps = [], [[] for _ in range(NF_)]
    for d, K, Tel, F in allF:
        m, sols = poly_in(Tel, F, K, d)
        assert m is not None, 'T does not generate the residue field of an orbit: change --c'
        mods.append(nmod_poly(m, p))
        for i in range(NF_):
            Ps[i].append(nmod_poly(sols[i], p))
    Mtot = nmod_poly([1], p)
    for m in mods:
        Mtot = Mtot * m
    assert Mtot.gcd(Mtot.derivative()).degree() == 0, 'T does not separate the points: change --c'
    out = []
    for i in range(NF_):
        acc = nmod_poly([0], p)
        for m, P in zip(mods, Ps[i]):
            cof = Mtot // m
            g_, u_, v_ = cof.xgcd(m)            # u_ cof + v_ m = g_ (a unit)
            assert g_.degree() == 0
            inv = (u_ * nmod_poly([pow(int(g_[0]), -1, p)], p)) % m
            acc = acc + ((P * inv) % m) * cof
        acc = acc % Mtot
        # check on every orbit
        for m, P in zip(mods, Ps[i]):
            assert ((acc - P) % m).degree() < 0 or all(int(c) == 0 for c in ((acc - P) % m).coeffs())
        out.append([int(c) for c in acc.coeffs()])
    json.dump(dict(p=p, hgs=[str(a) for a in sl.hgs], c=cT, minpoly=[int(c) for c in Mtot.coeffs()], F=out[:5],
                   extra=out[5:], extra_names=['Om*F1', 'Om*F2', 'Om*F3', 'Om*F4', 'q*F1', 'q*F2', 'q*F3', 'q*F4', 'q*F5']),
              open(save, 'w'))
    print('saved: minimal polynomial of T = nr2 + %d ni2 (degree %d) and F1..F5 as polynomials in T -> %s'
          % (cT, Mtot.degree(), save))
print('done (%.1fs)' % (time.time() - t0))
