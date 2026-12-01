"""Exact description of the extra kernel direction at a stellarator-symmetric Killing jet (see result.md, Section 7b).
Symmetric tangent vectors: dKb = dK, dgb = -dg, dQb_j = (-1)^(j+1) dQ_j, d omG = d lFG = 0."""
import sys, io, contextlib
from fractions import Fraction as Fr
import rigidity_cert as rc
from rigidity_cert import GQ, names, IM

m = int(sys.argv[1]) if len(sys.argv) > 1 else 11
free0 = {'hFFF': Fr(1, 3), 'lFF': Fr(-1, 7), 'lFG': Fr(0), 'lGG': Fr(1, 2)}
tau0 = Fr(1); Q0 = GQ(0, Fr(1, 5)); K = GQ(1)
with contextlib.redirect_stdout(io.StringIO()):
    rc.main(m, tau0=tau0, Q0=Q0, K=K, cx=dict(Kb=GQ(1), Qb0=GQ(0, Fr(-1, 5)), consts=None, omF=Fr(3, 10), omG=Fr(0), free=free0))
L = rc.main.last
cols, n = L['cols'], L['n']
nrow = len(cols[0])
icn = {cn: 4 + 2 * n + k for k, cn in enumerate(names)}
# symmetric coordinates: t = (dK, dg, dQ_0..dQ_m, d hF, d hFF, d omF, d hFFF, d lFF, d lGG)
symc = ['hF', 'hFF', 'omF', 'hFFF', 'lFF', 'lGG']
basis = []
def comb(pairs):
    v = [GQ(0)] * nrow
    for idx_, cf in pairs:
        v = [a + cf * b for a, b in zip(v, cols[idx_])]
    return v
basis.append(comb([(0, 1), (1, 1)])); basis.append(comb([(2, 1), (3, -1)]))
for j in range(n):
    sgn = 1 if (j + 1) % 2 == 0 else -1
    basis.append(comb([(4 + 2 * j, 1), (5 + 2 * j, sgn)]))
for cn in symc:
    basis.append(cols[icn[cn]])
nv = len(basis)
# exact nullspace of the matrix with columns 'basis'
Mx = [[basis[c][r] for c in range(nv)] for r in range(nrow)]
piv = []; r0 = 0
for c in range(nv):
    pr = next((r for r in range(r0, nrow) if not Mx[r][c].is_zero()), None)
    if pr is None:
        continue
    Mx[r0], Mx[pr] = Mx[pr], Mx[r0]
    inv = Mx[r0][c].inv(); Mx[r0] = [x * inv for x in Mx[r0]]
    for r in range(nrow):
        if r != r0 and not Mx[r][c].is_zero():
            f = Mx[r][c]; Mx[r] = [x - f * y for x, y in zip(Mx[r], Mx[r0])]
    piv.append(c); r0 += 1
free = [c for c in range(nv) if c not in piv]
print("m=%d: symmetric unknowns %d, rank %d, kernel %d; free columns: %s" % (m, nv, len(piv), len(free), free))
ker = []
for fc in free:
    v = [GQ(0)] * nv
    v[fc] = GQ(1)
    for i, c in enumerate(piv):
        v[c] = GQ(0) - Mx[i][fc]
    ker.append(v)
# non-Killing diagnostics of a symmetric tangent vector t:
#   dtau := (dQ_1 - 2 i tau0 dQ_0)/(2 i Q0) ;  n_g := dg - [i tau0 dK + i K dtau + 2 Q0 dKb + 2 Kb dQ_0] ;
#   n_j := dQ_j - [(2 i tau0)^j dQ_0 + j (2i)(2 i tau0)^(j-1) Q0 dtau],  j >= 2.     All vanish on Killing directions.
def diag(v):
    dK, dg = v[0], v[1]
    dQ = v[2:2 + n]
    dtau = (dQ[1] - GQ(0, 2 * tau0) * dQ[0]) / (GQ(0, 2) * Q0)
    ng = dg - (GQ(0, tau0) * dK + IM * K * dtau + 2 * Q0 * dK + 2 * K * dQ[0])     # dKb = dK, Kb = K = 1
    ns = [dQ[j] - ((GQ(0, 2 * tau0) ** j) * dQ[0] + GQ(j) * GQ(0, 2) * (GQ(0, 2 * tau0) ** (j - 1)) * Q0 * dtau) for j in range(2, min(n, 7))]
    return dtau, ng, ns
# find a combination of kernel vectors with all Killing diagnostics removed is not needed: print diagnostics of each
nk = []
for v in ker:
    dtau, ng, ns = diag(v)
    isk = ng.is_zero() and all(x.is_zero() for x in ns) and dtau.b == 0
    nk.append(not isk)
print("kernel basis vectors that are NOT Killing-type:", sum(nk), "of", len(ker))
for v, flag in zip(ker, nk):
    if flag:
        dtau, ng, ns = diag(v)
        print("  non-Killing kernel vector: dK=%s dg=%s dQ0=%s dQ1=%s dQ2=%s dQ3=%s" % (v[0], v[1], v[2], v[3], v[4], v[5]))
        print("     constants (hF,hFF,omF,hFFF,lFF,lGG):", [str(x) for x in v[2 + n:]])
        print("     dtau=%s  n_g=%s  n_2..n_6=%s" % (dtau, ng, [str(x) for x in ns]))
