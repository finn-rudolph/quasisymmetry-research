"""Section 7b T4 (as relayed by the referee): ranks at p_B for m = 11, 12, 13 are dim - 10; non-symmetric Killing jets
obtained from p_B by changing one datum (constants re-solved so that the jet is Killing) give dim - 9."""
import sys
import time
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M126/review/A2_ranks')
from jetlib import *

T0 = time.time()
S = System()
MM = 13


def j0(p, d, names):
    """values (t^0) and derivatives (t^1) of the j = 0 rows of the given polynomials at p in direction d"""
    c0, c1 = S.column(p, d, 4, 1, rows=[(n, 0) for n in names])
    return c0, c1


def solve_killing_consts(K, tau0, Q0, free, guess):
    """free: omF, omG, lFG, lGG; solves C3 = 0 for hFF, then w11 = e03 = e12 = 0 for (hFFF, lFF)"""
    consts = dict(guess)
    consts.update(free)
    p = killing_point(K, tau0, Q0, consts, 4)
    v, d = j0(p, {'hFF': G1}, ['C3'])
    assert v[0][1] == 0 and d[0][1] == 0 and d[0][0] != 0
    consts['hFF'] = (consts['hFF'][0] - v[0][0] / d[0][0], fmpq(0))
    p = killing_point(K, tau0, Q0, consts, 4)
    names = ['w11', 'e03', 'e12']
    v, d1 = j0(p, {'hFFF': G1}, names)
    _, d2 = j0(p, {'lFF': G1}, names)
    # real system: Re/Im of v + x1 d1 + x2 d2 = 0
    A, b = [], []
    for i in range(3):
        for part in (0, 1):
            A.append([d1[i][part], d2[i][part]])
            b.append(-v[i][part])
    M = fmpq_mat(len(A), 2, [x for r in A for x in r])
    print('   real coefficient matrix of (hFFF, lFF) in (w11, e03, e12): rank', M.rank())
    # pick two independent rows
    sol = None
    for i in range(len(A)):
        for k in range(i + 1, len(A)):
            det = A[i][0] * A[k][1] - A[i][1] * A[k][0]
            if det != 0:
                x1 = (b[i] * A[k][1] - A[i][1] * b[k]) / det
                x2 = (A[i][0] * b[k] - b[i] * A[k][0]) / det
                sol = (x1, x2)
                break
        if sol:
            break
    consts['hFFF'] = (consts['hFFF'][0] + sol[0], fmpq(0))
    consts['lFF'] = (consts['lFF'][0] + sol[1], fmpq(0))
    p = killing_point(K, tau0, Q0, consts, 4)
    v, _ = j0(p, {'K': G1}, S.names)
    ok = all(giszero(x) for x in v)
    return consts, ok


guessB = {'hFF': gq(-5008, 625), 'omF': gq(3, 10), 'omG': G0, 'hFFF': gq(144616, 3125),
          'lFF': gq(-55491, 2500), 'lFG': G0, 'lGG': gq(1, 2)}
cases = [
    ('p_B (symmetric)', G1, 1, gq(0, 1, 3, 10), {}),
    ('p_B with omG = -1/5', G1, 1, gq(0, 1, 3, 10), {'omG': gq(-1, 5)}),
    ('p_B with lFG = 2/5', G1, 1, gq(0, 1, 3, 10), {'lFG': gq(2, 5)}),
    ('p_B with Q0 = (3/10)(3+4i)/5', G1, 1, gq(9, 50, 12, 50), {}),
    ('p_B with Q0 = (3/10)(4+3i)/5', G1, 1, gq(12, 50, 9, 50), {}),
]
for label, K, tau0, Q0, change in cases:
    free = {c: change.get(c, guessB[c]) for c in ('omF', 'omG', 'lFG', 'lGG')}
    consts, ok = solve_killing_consts(K, tau0, Q0, free, guessB)
    p = killing_point(K, tau0, Q0, consts, MM)
    sym = sigma_vec([p[c] for c in coords(MM)], MM) == [p[c] for c in coords(MM)]
    t = time.time()
    J13, vals = S.jacobian(p, MM)
    rows13 = S.rows(MM)
    cols13 = coords(MM)
    out = []
    for m in (10, 11, 12, 13):
        ri = [rows13.index(r) for r in S.rows(m)]
        ci = [cols13.index(c) for c in coords(m)]
        Jm = [[J13[r][c] for c in ci] for r in ri]
        out.append(f'm={m}: dim-rank = {2 * m + 14 - rank_flint(Jm)}')
    print(f'{label}: Killing constants solved exactly: {ok}; F_13(p) = 0: {all(giszero(x) for x in vals)}; '
          f'sigma-fixed: {sym}; consts', {c: str(consts[c][0]) for c in ('hFF', 'hFFF', 'lFF')})
    print('   ' + '; '.join(out) + f'  ({time.time() - t:.1f} s)')
print(f'total {time.time() - T0:.1f} s')
