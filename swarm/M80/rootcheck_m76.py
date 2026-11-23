# Last updated 2026-11-23 12:20 by M80 (Claude Opus 5.5): unchanged copy of swarm/M76/rootcheck.py (M76, ACCEPTED method)
"""Exact check at the roots of an irreducible f in Q[tau] (a common content factor of all eliminations of uelim.py):
does every target e_(0, u) lie in the row space of the Macaulay matrix A_K(tau0) over the number field Q(tau0),
f(tau0) = 0?  Exact over Q: every entry p(tau) is replaced by the d x d block p(C_f) (C_f = companion matrix of f,
the regular representation of Q[tau]/(f)); then rank_K(A) = rank_Q(A_Q)/d and e in rowspace_K(A) iff
rank_Q([A_Q; e (x) I_d]) = rank_Q(A_Q). A yes at every target gives Prop. 1's hypothesis at (tau0, A2) for every A2
(the identity sum_k q_ik(tau0) A2^k row_i(tau0, A2) = e_u holds as polynomials in A2), at every conjugate tau0.
usage: rootcheck.py line K 'c0,c1,...'  (coefficients of f, ascending; line may be raw:<line>)"""
import sys, time
sys.path.insert(0, 'swarm/M76')
import m76lib
from math import lcm
from fractions import Fraction
from flint import fmpq_mat, fmpq, fmpz_poly
def LOAD(line, lmax=11):
    if line.startswith('raw:'): return m76lib.load_raw(line[4:], lmax)
    if line.startswith('chart:'): return m76lib.load_chart_line(line[6:])
    if line.startswith('curve:'): return m76lib.load_chart_curve(line[6:].split(','))
    if line.startswith('chartalg:'): return m76lib.load_chart_line_alg(line[9:].split(','))
    if line.startswith('curvequad:'):
        a, b, c = line[10:].split('/'); return m76lib.load_chart_curve_quad(a.split(','), b.split(','), c.split(','))
    if line.startswith('curverat:'):
        P, Q = line[9:].split('/'); return m76lib.load_chart_curve_rat(P.split(','), Q.split(','))
    return m76lib.load_line(line, lmax)
line = sys.argv[1]; K = int(sys.argv[2]); fc = [int(x) for x in sys.argv[3].split(',')]
f = fmpz_poly(fc); assert f.degree() >= 1 and len(f.factor()[1]) == 1 and f.factor()[1][0][1] == 1, 'f must be irreducible'
dg = f.degree()
d, ucols, N = LOAD(line)
hk, uk = m76lib.columns(N); keys = hk + uk; kidx = {k: i for i, k in enumerate(keys)}
dA = m76lib.a2deg(N); ne = K + dA + 1; nc = ne * len(keys)
# companion matrix of f (multiplication by tau on basis 1, tau, .., tau^(d-1)) and its powers
lc = Fraction(fc[-1])
Cf = [[Fraction(0)] * dg for _ in range(dg)]
for i in range(dg - 1): Cf[i + 1][i] = Fraction(1)
for i in range(dg): Cf[i][dg - 1] = -Fraction(fc[i]) / lc
def mmul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(dg)) for j in range(dg)] for i in range(dg)]
pw = [[[Fraction(int(i == j)) for j in range(dg)] for i in range(dg)]]
tmax = m76lib.tdeg(N)
for _ in range(tmax): pw.append(mmul(pw[-1], Cf))
rows = []
for kk in range(K + 1):
    for r in N:
        row = {}
        for k, fpol in r.items():
            for (i, j), c in fpol.items():
                key = (j + kk, kidx[k])
                row.setdefault(key, {})
                row[key][i] = row[key].get(i, 0) + c
        rows.append(row)
nr = len(rows)
t0 = time.time()
A = fmpq_mat(nr * dg, nc * dg)
for ri, row in enumerate(rows):
    for (e, c), pol in row.items():
        blk = [[sum(co * pw[i][a][b] for i, co in pol.items()) for b in range(dg)] for a in range(dg)]
        cc = e * len(keys) + c
        for a in range(dg):
            for b in range(dg):
                if blk[a][b]: A[ri * dg + a, cc * dg + b] = fmpq(blk[a][b].numerator, blk[a][b].denominator)
rk = A.rank()
print('line %s K=%d f=%s (degree %d): A over Q(tau0) is %d x %d, rank %d (rank_Q %d); %.1fs' % (
    line, K, f, dg, nr, nc, rk // dg, rk, time.time() - t0), flush=True)
res = {}
for u in uk:
    B = fmpq_mat(nr * dg + dg, nc * dg)
    for i in range(nr * dg):
        for j in range(nc * dg):
            v = A[i, j]
            if v != 0: B[i, j] = v
    cc = kidx[u]
    for a in range(dg): B[nr * dg + a, cc * dg + a] = 1
    ok = B.rank() == rk
    res[ucols[u[1]]] = ok
print('  e_(0,u) in the row space over Q(tau0): %s; all: %s; %.1fs' % (res, all(res.values()), time.time() - t0), flush=True)
