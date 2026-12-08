"""Referee's own question at M163's certified axisymmetric resonant datum p* (fixed constants kappa*):
the second-order structure of the fat point Z_infty(kappa*) at p*, and whether Da*Db lies in the local ideal
I_p = (D^k R_i) O_p to the first power (local form of the open graph fact 79b92cce, M161 open question 3).

Input: hess_axi.txt written by indep.sing (HESS=1) at the 40-digit rational point: Lambda = dD(p), dR_0..dR_7,
the Hessians HD_1..HD_7 of the field components and HR_0..HR_3 of R_0..R_3 (exact rationals; the field and all
rows vanish exactly at p, the resonance holds to ~1e-40).
At a zero p of D: grad(Df) = grad(f) Lambda, Hess(Df) = sum_m grad(f)_m HD_m + Lambda^T Hess(f) + Hess(f) Lambda.
I_infty = (D^k R_i : i <= 3, k >= 0) (rows 4-7 are in the ideal of R_0..R_3, D R_1, D R_2: Theorem A / Lemma H'').
gr_2 of O_p/I_p is Sym^2(T_p^*) modulo the restrictions to T_p = span(e1, e2) of the Hessians of the elements of I
whose linear part vanishes; if that span is all of Sym^2(T_p^*) (dim 3), then m_p^2 is contained in I_p (Nakayama) and
Da*Db (which vanishes to order 2 at p) lies in I_p.
Floating point, 60 digits (numerical, to ~1e-35).  Usage: python fatpoint.py HESSFILE [KMAX]
"""
import sys, re
from fractions import Fraction
import mpmath
from mpmath import mp
mp.dps = 60
HF = sys.argv[1]; KMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 10
toks = open(HF).read().split()
sec, cur = {}, None
for tk in toks:
    if re.match(r"^(LAM|DR\d|HD\d|HR\d)$", tk):
        cur = tk; sec[cur] = []
    else:
        q = Fraction(tk); sec[cur].append(mp.mpf(q.numerator) / q.denominator)
def mat(v): 
    M = mp.matrix(7, 7)
    for i in range(7):
        for j in range(7): M[i, j] = v[7 * i + j]
    return M
L = mat(sec["LAM"]); HD = [mat(sec["HD%d" % (m + 1)]) for m in range(7)]
g0 = [mp.matrix([sec["DR%d" % k]]) for k in range(4)]; H0 = [mat(sec["HR%d" % k]) for k in range(4)]
# T_p from the lane's ansatz (axisymmetric: e+ = (1, x, -x, -dl/2, y, -y, 0), w = Lambda e+), as in indep_driver.py
c = Fraction("-0.1818216669284175270066053412192013380747"); dl = 4 * c
x = mp.mpf("-0.05665343001865039629402156849312006537242"); y = mp.mpf("1.088575433438151659575208788657684436675")
mu = mp.mpf("0.2627605025061430203922294827760399499023"); lam = mp.sqrt(mu)
dlm = mp.mpf(dl.numerator) / dl.denominator
ep = mp.matrix([1, x, -x, -dlm / 2, y, -y, 0]); w = L * ep
e = [ep + w / lam, ep - w / lam]
print("|Lam e1 - lam e1| = %s, |Lam e2 + lam e2| = %s" % (mp.nstr(mp.norm(L * e[0] - lam * e[0]), 3), mp.nstr(mp.norm(L * e[1] + lam * e[1]), 3)))
def restr(H):  # (H[e1,e1], H[e1,e2], H[e2,e2])
    return [(e[a].T * H * e[b])[0, 0] for a, b in ((0, 0), (0, 1), (1, 1))]
rows = []
for i in range(4):
    g, H = g0[i], H0[i]
    for k in range(KMAX + 1):
        rows.append((i, k, g, H))
        Hn = sum((g[0, m] * HD[m] for m in range(7)), mp.zeros(7, 7)) + L.T * H + H * L
        g, H = g * L, Hn
# matrix [grad | restricted Hessian], rows normalised
M = []
for (i, k, g, H) in rows:
    r = [g[0, j] for j in range(7)] + restr(H)
    nr = mp.sqrt(sum(abs(v) ** 2 for v in r)); M.append([v / nr for v in r])
M = mp.matrix(M)
G = mp.matrix([[M[a, j] for j in range(7)] for a in range(M.rows)])
sG = mp.svd_r(G, compute_uv=False); sM = mp.svd_r(M, compute_uv=False)
print("generators D^k R_i, i <= 3, k <= %d: %d" % (KMAX, M.rows))
print("singular values of the gradient block (28+ x 7):", [mp.nstr(s, 3) for s in sG])
print("singular values of [gradient | Hessian on T_p] (x 10):", [mp.nstr(s, 3) for s in sM])
# the frequency structure: in the eigenbasis, D acts on (x1^2, x1x2, x2^2) with weights (2lam, 0, -2lam)
# per-monomial test: project the Hessian part of the left null space of the gradient block
U, S, V = mp.svd_r(G)  # G = U diag(S) V
rk = sum(1 for s in S if s > mp.mpf("1e-25"))
print("numerical rank of the gradient block:", rk, "(expected 5: T_p two-dimensional)")
Uf, Sf, Vf = mp.svd_r(G.T)  # left null space of G = null space of G^T
# null space of G^T: rows of Vf beyond rank
null = [mp.matrix([Vf[r, a] for a in range(G.rows)]) for r in range(rk, Vf.rows)] if Vf.rows > rk else []
# Vf from svd of G^T (7 x n) is n x n only if full; fall back to a direct construction
if len(null) < G.rows - rk:
    # complete via QR of G: project out the column space
    import itertools
    Q = []
    for j in range(7):
        col = mp.matrix([G[a, j] for a in range(G.rows)])
        for q in Q: col = col - (q.T * col)[0, 0] * q
        if mp.norm(col) > mp.mpf("1e-25"):
            Q.append(col / mp.norm(col))
    null = []
    for a in range(G.rows):
        v = mp.zeros(G.rows, 1); v[a] = 1
        for q in Q + null: v = v - (q.T * v)[0, 0] * q
        if mp.norm(v) > mp.mpf("1e-20"): null.append(v / mp.norm(v))
print("dimension of the space of combinations with vanishing linear part:", len(null))
Hpart = mp.matrix([[sum(nv[a] * M[a, 7 + j] for a in range(M.rows)) for j in range(3)] for nv in null])
sH = mp.svd_r(Hpart, compute_uv=False)
print("singular values of the restricted Hessians of those combinations (n x 3):", [mp.nstr(s, 3) for s in sH])
# per monomial: max |coefficient| of each monomial over the combinations
for j, name in enumerate(("e1e1 (freq 2lam)", "e1e2 (freq 0)", "e2e2 (freq -2lam)")):
    print("   max over combinations of |%s component| = %s" % (name, mp.nstr(max(abs(Hpart[r, j]) for r in range(Hpart.rows)), 4)))
# Da * Db
al = mp.matrix([[L[3, j] for j in range(7)]]); be = mp.matrix([[L[3, j] + dlm * L[0, j] for j in range(7)]])
HDaDb = al.T * be + be.T * al
print("Da Db: linear part 0; Hessian on T_p:", [mp.nstr(v, 10) for v in restr(HDaDb)])
print("   dDa.e1, dDa.e2, dDb.e1, dDb.e2:", [mp.nstr((al * e[0])[0, 0], 8), mp.nstr((al * e[1])[0, 0], 8), mp.nstr((be * e[0])[0, 0], 8), mp.nstr((be * e[1])[0, 0], 8)])
