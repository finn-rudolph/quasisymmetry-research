"""Theorem 5(a) of M126: exact ranks of dF_m at the Killing jet p0, m = 5..13; kernel at m = 11 vs Killing tangents;
real-Jacobian cross-check at m = 11.  Usage: thm5.py [point]  (point = p0 (default) or pB)"""
import sys
import time
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M126/review/A2_ranks')
from jetlib import *

T0 = time.time()
which = sys.argv[1] if len(sys.argv) > 1 else 'p0'
S = System()
MMAX = 13
if which == 'p0':
    consts = {'hFF': gq(-616, 125), 'omF': gq(3, 10), 'omG': gq(-1, 5), 'hFFF': gq(1424911, 21875),
              'lFF': gq(-11241, 700), 'lFG': gq(2, 5), 'lGG': gq(1, 2)}
    Q0 = gq(1, 10, 2, 10)
    p = killing_point(G1, 1, Q0, consts, MMAX)
    assert p['g'] == gq(1, 5, 7, 5) and p['hF'] == gq(-4, 5)
    claimed = {5: 9, 6: 12, 7: 15, 8: 18, 9: 21, 10: 24, 11: 27, 12: 29, 13: 31}
else:
    consts = {'hFF': gq(-5008, 625), 'omF': gq(3, 10), 'omG': G0, 'hFFF': gq(144616, 3125),
              'lFF': gq(-55491, 2500), 'lFG': G0, 'lGG': gq(1, 2)}
    Q0 = gq(0, 1, 3, 10)
    p = killing_point(G1, 1, Q0, consts, MMAX)
    assert p['g'] == gq(0, 1, 8, 5) and p['hF'] == gq(-16, 25)
    claimed = {11: 26, 12: 28, 13: 30}
for j in range(MMAX + 1):
    assert p[f'Q{j}'] == gmul(gpow(gmul(G(2), GI), j), Q0)
print(f'point {which}: K={gstr(p["K"])} g={gstr(p["g"])} Q0={gstr(p["Q0"])} hF={gstr(p["hF"])}',
      {c: str(p[c][0]) for c in CONSTS})

# ---- full Jacobian at m = 13
t = time.time()
J13, vals = S.jacobian(p, MMAX)
rows13 = S.rows(MMAX)
cols13 = coords(MMAX)
print(f'J_13: {len(J13)} x {len(J13[0])} (complexified), built in {time.time() - t:.1f} s')
print('F_13(p) = 0 exactly (all 63 complex rows):', all(giszero(x) for x in vals))
assert all(giszero(x) for x in vals)


def sub(m):
    rws = S.rows(m)
    ri = [rows13.index(r) for r in rws]
    cs = coords(m)
    ci = [cols13.index(c) for c in cs]
    other = [i for i in range(len(cols13)) if i not in ci]
    zero_outside = all(giszero(J13[r][c]) for r in ri for c in other)
    return [[J13[r][c] for c in ci] for r in ri], zero_outside


print('m  dimJ  #rows(real 6m-15)  rank(flint)  rank(own rref)  dim-rank  claimed  zero-outside-J_m')
ranks = {}
for m in range(5, MMAX + 1):
    Jm, zo = sub(m)
    r1 = rank_flint(Jm)
    r2 = rank_own(Jm)
    ranks[m] = r1
    dimJ = 2 * m + 14
    cl = claimed.get(m)
    print(f'{m:2d}  {dimJ:3d}  {len(Jm):3d} ({6 * m - 15:3d})  {r1:3d}  {r2:3d}  {dimJ - r1:3d}  {cl}  {zo}'
          + ('' if cl is None or cl == r1 else '   <-- DIFFERS'))
    assert r1 == r2

# ---- independent recomputation at m = 11 and 12 (own truncation L = m+1, own column set)
for m in (11, 12):
    t = time.time()
    Jm_direct, v = S.jacobian(p, m)
    Jm, _ = sub(m)
    print(f'm={m}: direct Jacobian ({time.time() - t:.1f} s) equals the submatrix of J_13:', Jm_direct == Jm,
          ' rank', rank_flint(Jm_direct))

# ---- Killing tangent space and kernel
for m in (11, 12, 13):
    Jm, _ = sub(m)
    cs = coords(m)
    dP = killing_dP(p, 1, m)               # 12 vectors
    # linearised constraints: the j = 0 rows of the six polynomials
    r0 = [i for i, (n, j) in enumerate(S.rows(m)) if j == 0]
    J0 = [Jm[i] for i in r0]
    Cm = columns_to_matrix([matvec(J0, x) for x in dP])  # 6 x 12
    rC = rank_flint(Cm)
    ns = nullspace(Cm)
    kill = []
    for y in ns:
        x = [G0] * len(cs)
        for coef, d in zip(y, dP):
            if not giszero(coef):
                x = [gadd(a, gmul(coef, b)) for a, b in zip(x, d)]
        kill.append(x)
    Kmat = columns_to_matrix(kill)
    rk_kill = rank_flint(Kmat)
    in_ker = all(all(giszero(z) for z in matvec(Jm, x)) for x in kill)
    ker = nullspace(Jm)
    both = rank_flint(columns_to_matrix(ker + kill))
    print(f'm={m}: Killing constraints rank {rC} on 12 params -> {len(ns)}-dim; Killing tangents rank {rk_kill}, '
          f'in ker dF_m: {in_ker}; dim ker dF_m = {len(ker)}; rank(ker + Killing) = {both}')

# ---- explicit symmetry vectors: frame rotation
m = 11
Jm, _ = sub(m)
cs = coords(m)
rot = {'K': gmul(GI, p['K']), 'Kb': gneg(gmul(GI, p['Kb'])), 'g': gmul(GI, p['g']), 'gb': gneg(gmul(GI, p['gb']))}
for j in range(m + 1):
    rot[f'Q{j}'] = gmul(G(0, 2), p[f'Q{j}'])
    rot[f'Qb{j}'] = gmul(G(0, -2), p[f'Qb{j}'])
rotv = [rot.get(c, G0) for c in cs]
print('m=11: frame rotation vector in ker:', all(giszero(z) for z in matvec(Jm, rotv)))
# s-translation: D applied to the coordinates
DK = gsub(p['g'], gmul(G(2), gmul(p['Kb'], p['Q0'])))
DKb = gsub(p['gb'], gmul(G(2), gmul(p['K'], p['Qb0'])))
Dg = gsub(gmul(p['hF'], p['K']), gmul(G(2), gmul(p['gb'], p['Q0'])))
Dgb = gsub(gmul(p['hF'], p['Kb']), gmul(G(2), gmul(p['g'], p['Qb0'])))
tr = {'K': DK, 'Kb': DKb, 'g': Dg, 'gb': Dgb}
for j in range(m):
    tr[f'Q{j}'] = p[f'Q{j + 1}']
    tr[f'Qb{j}'] = p[f'Qb{j + 1}']
tr[f'Q{m}'] = gmul(G(0, 2), p[f'Q{m}'])   # Killing continuation: Q_{m+1} = 2i tau0 Q_m
tr[f'Qb{m}'] = gmul(G(0, -2), p[f'Qb{m}'])
trv = [tr.get(c, G0) for c in cs]
print('m=11: s-translation vector (Killing continuation Q_12 = 2i Q_11) in ker:',
      all(giszero(z) for z in matvec(Jm, trv)))

# ---- real Jacobian at m = 11 (real coordinates, real and imaginary parts of the complex rows), computed directly
m = 11
t = time.time()
realdirs = []
for x, xb in [('K', 'Kb'), ('g', 'gb')] + [(f'Q{j}', f'Qb{j}') for j in range(m + 1)]:
    realdirs.append({x: G1, xb: G1})                 # d/d Re x
    realdirs.append({x: GI, xb: gneg(GI)})           # d/d Im x
for c in CONSTS:
    realdirs.append({c: G1})
rows = S.rows(m)
realcols = []
ok_real = True
for d in realdirs:
    c0, c1 = S.column(p, d, m, 1)
    col = []
    byrow = dict(zip(rows, c1))
    for n, j in rows:
        val = byrow[(n, j)]
        if n in ('C3', 'w11'):
            ok_real &= (val[1] == 0)
            col.append(val[0])
        elif n in ('e03', 'e12'):
            cv = byrow[(n + 'c', j)]
            ok_real &= (cv == gconj(val))
            col.append(val[0])
            col.append(val[1])
    realcols.append(col)
Rm = fmpq_mat(len(realcols[0]), len(realcols))
for j, col in enumerate(realcols):
    for i, x in enumerate(col):
        Rm[i, j] = x
print(f'm=11 real Jacobian: {Rm.nrows()} x {Rm.ncols()} (6m-15 = {6 * m - 15}, dim J = {2 * m + 14}); '
      f'C3, w11 rows real and conj rows = conjugates: {ok_real}; real rank = {Rm.rank()}  ({time.time() - t:.1f} s)')
print(f'total {time.time() - T0:.1f} s')
