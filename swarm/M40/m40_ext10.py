"""M40: pointwise stage-10 extension test at an invariant stage-9 jet (exact mod p, over K = F_p[theta]/phi).

The even conditions of stage 10 (12 of them), evaluated at an invariant stage-9 jet, are affine-linear in the even
kernel coordinates that stage 9 leaves free (levels 7, 8) and in the 7 even kernel coordinates of level 9 (checked at
every call by a random evaluation).  The jet extends to an INVARIANT stage-10 jet iff this linear system is consistent.
This is a direct decision of stage 10 at the point, independent of the re-centring argument.
"""
import random
import m40_point as mp


def ext10_at_point(M10, B10, point_fn, free_names, K, seed=7):
    """point_fn(free: dict name -> K) -> dict of all even coordinates of levels <= 8 (and parameters) in K.
    Returns dict(nunk, rankA, rankAb, consistent, affine_ok)."""
    names = B10['names']
    eqs = [f for st, mon, f in B10['inv'] if st == 10]
    e9 = [n for n in M10.enames if n.startswith('e9_')]
    unk = list(free_names) + e9
    zero = K(0)

    def F(u):
        v = point_fn({n: u[n] for n in free_names})
        for n in e9:
            v[n] = u[n]
        cache = {}
        return [mp.eval_poly(f, names, v, K, cache) for f in eqs]
    u0 = {n: zero for n in unk}
    b = F(u0)
    cols = []
    for n in unk:
        u = dict(u0); u[n] = K(1)
        Fu = F(u)
        cols.append([x - y for x, y in zip(Fu, b)])
    A = [[cols[j][i] for j in range(len(unk))] for i in range(len(eqs))]
    rnd = random.Random(seed)
    p = M10.p
    ur = {n: K(rnd.randrange(1, p)) for n in unk}
    Fr = F(ur)
    pred = [sum((A[i][j] * ur[n] for j, n in enumerate(unk)), b[i]) for i in range(len(eqs))]
    affine_ok = all((x - y).is_zero() for x, y in zip(Fr, pred))
    rA = mp.rank_K(A, K) if A and A[0] else 0
    Ab = [row + [-bi] for row, bi in zip(A, b)]
    rAb = mp.rank_K(Ab, K)
    return dict(neq=len(eqs), nunk=len(unk), rankA=rA, rankAb=rAb, consistent=(rA == rAb), affine_ok=affine_ok)
