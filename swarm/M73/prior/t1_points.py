"""M73 prior-art check, test 1 (pointwise): M63's five stage-10 functionals F1..F5 (fact f306189d; formulas copied
from swarm/M63/e4_functions.py, unchanged) at every Galois orbit of the invariant stage-9 jets over (h, g, s) mod p,
in M40's engine; marks the orbit that is the t = 0 point of M70's Newton branch of E_T (matched through
nr2 = q/2 = -e3_3 - 2hs and ni2 = -r/2 = -e3_1, M70 REVIEW verdict 3).
The t-adic valuation of F_i along the branch is 0 iff F_i != 0 at that orbit.
usage (from the root of a scratch copy of the repository): t1_points.py p h g s [branch.pkl]
Last updated 2026-11-22 15:36 by the prior-art checker of M73 (Claude Opus 5.5)
"""
import sys, os, time, pickle
ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M63'))
import m63lib as L
from m63lib import mp, modp

p = int(sys.argv[1]); h, g, s = sys.argv[2:5]
br = pickle.load(open(sys.argv[5], 'rb')) if len(sys.argv) > 5 else None
t0 = time.time()
sl = L.Slice(p, h, g, s)
hh, gg, ss = [modp(a, p) for a in sl.hgs]
M10 = sl.M10
names3, Tm3 = L.to_canon(M10, 3, 'even')
row = {m: i for i, m in enumerate(sl.mons10)}
e3 = [n for n in sl.names9 if n.startswith('e3_')]
if br:
    X = br['X']
    assert br['p'] == p and tuple(br['P0']) == (hh, gg, ss)
    nr2_0 = (-X['e3_3'][0] - 2 * hh * ss) % p
    ni2_0 = (-X['e3_1'][0]) % p
    print('branch t = 0: nr2 = %d, ni2 = %d (from e3_3 = %d, e3_1 = %d)' % (nr2_0, ni2_0, X['e3_3'][0], X['e3_1'][0]))


def kint(x):
    return int(str(x)) % p


tot = {i: 0 for i in range(5)}
nmatch = 0
for ob in sorted(sl.orbits, key=lambda o: o.deg):
    K = ob.K; d = ob.deg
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
    Om = (K(40320 * hh) * (s03 - s23) + K(161280 * ss) * g3
          + q * K(134400 * hh * hh + 134400 * hh * ss - 107520 * ss * ss)
          + K(967680 * hh ** 3 * ss - 436800 * hh * hh * gg * ss + 322560 * hh * hh * ss * ss
              - 430080 * hh * gg * ss * ss - 967680 * hh * ss ** 3 + 13440 * hh * ss - 10080 * gg * ss))
    Phi = sy['b']
    R3 = Phi[row[(3, 0, 3)]]
    F1 = Phi[row[(1, 0, 5)]]
    F2 = Phi[row[(1, 1, 4)]]
    F3 = K(3) * R3 + Phi[row[(1, 2, 3)]]
    F4 = Phi[row[(3, 1, 2)]] + Phi[row[(1, 3, 2)]] - K(12 * (hh + 2 * ss)) * R3
    l5o = (Phi[row[(3, 2, 1)]] + K(2) * Phi[row[(1, 4, 1)]]
           - K(2 * (hh + 2 * ss)) * (Phi[row[(3, 1, 2)]] - Phi[row[(1, 3, 2)]]))
    F5 = K(2240 * hh * ss) * l5o - Om * R3
    F = [F1, F2, F3, F4, F5]
    pat = ''.join('Z' if x.is_zero() else '.' for x in F)
    for i in range(5):
        tot[i] += d if F[i].is_zero() else 0
    tag = ''
    if d == 1:
        nr2 = kint(q * K(pow(2, -1, p))); ni2 = kint(-r * K(pow(2, -1, p)))
        tag = ' nr2 = %d, ni2 = %d' % (nr2, ni2)
        if br and (nr2, ni2) == (nr2_0, ni2_0):
            tag += '  <== the E_T branch point'
            nmatch += 1
            vals = ', '.join('F%d = %d' % (i + 1, kint(x)) for i, x in enumerate(F))
            tag += '\n      values: %s; Omega = %d; R3 = [x^3 z^3]Phi_6 = %d; l5o = %d' % (vals, kint(Om), kint(R3), kint(l5o))
    print('orbit deg %3d: rank A %d, rank [A|b] %d, F1..F5 zero: %s%s (%.1fs)' % (d, rA, rAb, pat, tag, time.time() - t0),
          flush=True)
print('F_i zero at how many of the %d jets: %s' % (sum(o.deg for o in sl.orbits), [tot[i] for i in range(5)]))
if br:
    print('orbits matching the branch point: %d' % nmatch)
print('done (%.1fs)' % (time.time() - t0))
