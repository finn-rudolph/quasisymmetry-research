"""M63 e1: first look at the invariant stage-10 system in canonical kernel coordinates (NOTES.md H0-H3).
usage: swarm/sw run M63 swarm/M63/e1_explore.py p h g s [max_orbit_degree]
Prints, at the orbits of degree <= max_orbit_degree (default 20):
  (1) A_9 in canonical coordinates against the hand formula H1;
  (2) the five free directions of the stage-9 fibre in canonical coordinates of levels 7 and 8;
  (3) the free block by z-exponent of the rows; ranks; the kernel of A; the left kernel of A.
Last updated 2026-11-21 by M63 (Claude Fable 5.2)
"""
import sys, time
import numpy as np
import m63lib as L
from m63lib import mp

p = int(sys.argv[1])
h, g, s = sys.argv[2:5]
maxdeg = int(sys.argv[5]) if len(sys.argv) > 5 else 20
t0 = time.time()
sl = L.Slice(p, h, g, s)
M10 = sl.M10
hh, gg, ss = [L.modp(a, p) for a in sl.hgs]
names7, Tm7 = L.to_canon(M10, 7, 'even')
names8, Tm8 = L.to_canon(M10, 8, 'even')
names9, Tm9 = L.to_canon(M10, 9, 'even')
Tm9inv = L.solve_mod(Tm9, np.eye(Tm9.shape[0], dtype=np.int64), p)
mons = sl.mons10
print('rows (monomials of Phi_6):', mons)
print('canonical even bases: level 7', names7, '| level 8', names8, '| level 9', names9)


def predicted_T(n, name, hh, ss):
    """hand formula H1 for the canonical even element `name` of level n (P = u11 = 0): dict monomial -> value mod p"""
    re_m, im_m = L.re_im_zeta(n - 1)
    if name.startswith('s'):
        j = int(name[1:])
        psi = {(n - j, j, 0): 1}
        lap2 = L.padd(L.pd(L.pd(psi, 0), 0), L.pd(L.pd(psi, 1), 1))
        return {m: 2 * c % p for m, c in L.pd(lap2, 1).items()}
    if name == 'g':
        return {}
    kxy = L.pd(L.pd(re_m, 0), 1)
    return {m: 8 * (hh + ss) * c % p for m, c in kxy.items()}


first = True
for ob in sorted(sl.orbits, key=lambda o: o.deg):
    if ob.deg > maxdeg:
        continue
    K = ob.K
    sy = sl.system(ob)
    Af, A9, b, Dfree = sy['Af'], sy['A9'], sy['b'], sy['Dfree']
    print('\n=== orbit of degree %d (%.1fs)' % (ob.deg, time.time() - t0), flush=True)
    # (1) A_9 in canonical coordinates
    A9c = L.kmul(A9, L.kmat(Tm9inv, K), K)
    okH1 = True
    for j, nm in enumerate(names9):
        pred = predicted_T(9, nm, hh, ss)
        for i, m in enumerate(mons):
            okH1 &= (A9c[i][j] - K(pred.get(m, 0))).is_zero()
    print('(1) A_9 in canonical coordinates equals the hand formula H1 (T(s) = 2 d_y Lap_2 psi, T(g) = 0, '
          'T(k) = 8(h+s) k_xy): %s' % okH1)
    if first:
        for i, m in enumerate(mons):
            print('     row %s: %s' % (m, ' '.join('%6s' % L.kstr(x, p) for x in A9c[i])))
    # (2) free directions in canonical coordinates
    lev = {n: int(n[1:n.index('_')]) for n in sl.names9}
    low = [n for n in sl.names9 if lev[n] <= 6 and any(not x.is_zero() for x in Dfree[n])]
    D7 = [Dfree[n] for n in sl.names9 if lev[n] == 7]
    D8 = [Dfree[n] for n in sl.names9 if lev[n] == 8]
    c7 = L.kmul(L.kmat(Tm7, K), D7, K)
    c8 = L.kmul(L.kmat(Tm8, K), D8, K)
    print('(2) free directions %s; components at levels <= 6: %s' % (sl.free, low))
    print('    level-7 canonical components (rows %s):' % names7)
    for i, nm in enumerate(names7):
        print('     %3s: %s' % (nm, ' '.join('%8s' % L.kstr(x, p) for x in c7[i])))
    print('    level-8 canonical components (rows %s):' % names8)
    for i, nm in enumerate(names8):
        print('     %3s: %s' % (nm, ' '.join('%8s' % L.kstr(x, p) for x in c8[i])))
    # (3) the free block by z-exponent
    zc = L.zclass(mons)
    print('(3) A_free rows by z-exponent (columns = free directions %s):' % sl.free)
    for c in sorted(zc):
        for i in zc[c]:
            print('     z^%d %s: %s' % (c, mons[i], ' '.join('%8s' % L.kstr(x, p) for x in Af[i])))
    A = [Af[i] + A9[i] for i in range(12)]
    zrows = [i for i in range(12) if mons[i][2] >= 1]
    z1 = zc[1]; z2 = [i for i in range(12) if mons[i][2] >= 2]
    print('    ranks: A %d; A_free %d; A_free on z-type rows %d; on z^1 rows %d; on z^(>=2) rows %d'
          % (mp.rank_K(A, K), mp.rank_K(Af, K), mp.rank_K([Af[i] for i in zrows], K),
             mp.rank_K([Af[i] for i in z1], K), mp.rank_K([Af[i] for i in z2], K)))
    for j, n in enumerate(sl.free):
        print('     column %s: nonzero rows %s' % (n, [mons[i] for i in range(12) if not Af[i][j].is_zero()]))
    ker, piv = mp.kernel_K(A, K)
    print('    kernel of A: dim %d; basis (columns %s):' % (len(ker), sl.free + sl.e9))
    for v in ker:
        print('     ' + ' '.join('%7s' % L.kstr(x, p) for x in v))
    lk, _ = mp.kernel_K(L.ktrans(A), K)
    print('    left kernel of A: dim %d; basis (rows %s):' % (len(lk), mons))
    for v in lk:
        print('     ' + ' '.join('%7s' % L.kstr(x, p) for x in v))
    first = False
print('done (%.1fs)' % (time.time() - t0))
