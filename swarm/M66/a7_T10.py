# Last updated 2026-11-22 05:05 by M66 (Claude Fable 5.2)
"""M66 a7: first-generation transfer T_(n+1) on the whole level-n symbol kernel at a general axis-type jet (exact,
2-jet symbolic), n = 6..9:  T(s(psi)) = 2 d_y Lap_2 psi;  T(g(f)) = 0;
T(kk(Re(c zeta^(n-1)))) = 8 (n-1)(n-2) Re(mu c zeta^(n-3)), mu = sigma + eta.  In particular every column is z-free,
and the stream part is onto P_(n-3)(x, y): the z-free rows of stage n+1 never obstruct, at any 2-jet.
usage: swarm/sw run M66 swarm/M66/a7_T10.py
"""
from m66lib import *

E = Engine(9, verbose=False)
cj = complex_2jet(E)
ok = True
for n in range(6, 10):
    ren, imn = ReIm(n)
    rek, imk = ReIm(n - 1)
    re3, im3 = ReIm(n - 3)
    good = True
    for j in range(n + 1):
        psi = x ** (n - j) * y ** j
        col = E.dPsi(stream(psi), n - 3)
        want = bysp(cst(2) * D(lap2(psi), 1))
        good &= all((col.get(m, ZERO) - want.get(m, ZERO)).is_zero() for m in set(col) | set(want))
    for f in (ren, imn):
        good &= not E.dPsi(gel(f), n - 3)
    for c, k in (((1, 0), rek), ((0, 1), -imk)):
        col = E.dPsi(kkel(k), n - 3)
        want = bysp(cst(8 * (n - 1) * (n - 2)) * cre(cj['mu'], c, re3, im3))
        good &= all((col.get(m, ZERO) - want.get(m, ZERO)).is_zero() for m in set(col) | set(want))
    # rank of 2 d_y Lap_2 on P_n(x, y): onto P_(n-3)
    from flint import fmpq_mat
    M = fmpq_mat(n - 2, n + 1)
    for j in range(n + 1):
        for m, c in bysp(cst(2) * D(lap2(x ** (n - j) * y ** j), 1)).items():
            M[m[1], j] = c.to_dict()[(0,) * NV]
    good &= M.rank() == n - 2
    print('n = %d: T_(n+1) on the %d kernel elements as stated (z-free; stream onto P_%d(x,y), rank %d): %s'
          % (n, n + 5, n - 3, M.rank(), good))
    ok &= good
print('ALL CHECKS PASS' if ok else 'SOME CHECK FAILED')
