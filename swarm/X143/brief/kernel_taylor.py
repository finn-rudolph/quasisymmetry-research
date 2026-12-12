# X143 brief, first test (brief writer, 12 Dec 2026). Run from the repository root: swarm/sw run X143 swarm/X143/brief/kernel_taylor.py <args>
import sys, time, numpy as np
sys.path.insert(0, 'swarm/X143/brief')
import dls_lin as L
kap = int(sys.argv[1]); D = int(sys.argv[2]); r0 = float(sys.argv[3])
A, units = L.degree0_constraints(kap)
u, s, vh = np.linalg.svd(A); null = vh[4:].conj()
inp = [L.combine_units(units, v) for v in null]; n01 = len(inp)
harm = [(N, s) for N in range(2, D + 1) for s in (1, -1)]
F, p, Xs, checks, res, nt = L.response(kap, D, inp, harm)
print(f"kappa={kap} D={D} r0={r0}: residuals {max(res):.1e}")
M = L.matrix(F, kap, nt, D, r0)
cs = np.array([1.0] * n01 + [r0 ** (-N) for (N, s) in harm]); S = M * cs[None, :]
rows = np.arange(-D, D + 1); sq, low = np.abs(rows) >= 2, np.abs(rows) <= 1
hc = list(range(n01, n01 + len(harm)))
G = -np.linalg.solve(S[np.ix_(sq, hc)], S[np.ix_(sq, list(range(n01)))])
Beff = S[np.ix_(low, list(range(n01)))] + S[np.ix_(low, hc)] @ G
_, _, vb = np.linalg.svd(Beff); K = vb[3:].conj()
idx = [2*(N-2) for N in range(10, 15)]
Dk = G @ K.T
_, _, vt = np.linalg.svd(Dk[idx, :]); cspecial = vt[-1].conj()
for name, cvec in [('kernel basis 0', np.array([1, 0])), ('special combination', cspecial)]:
    x = K.T @ cvec; d = Dk @ cvec; c = d * cs[n01:]
    w = np.concatenate([x, c])                     # weights per tag 1..nt
    def comb(f):
        out = {}
        for (t, k, dd), a in f.items():
            if t == 0: continue
            out[dd] = out.get(dd, 0) + w[t - 1] * a
        return out
    Fk = comb(F)
    Xk = [comb(Xs_N[i]) for Xs_N in [L.vadd(*Xs)] for i in range(3)]
    gF = [np.max(np.abs(Fk[dd])) if dd in Fk else 0 for dd in range(D + 1)]
    gX = [max(np.max(np.abs(Xk[i][dd])) if dd in Xk[i] else 0 for i in range(3)) for dd in range(D + 1)]
    print(f" {name}: max coefficient of delta F at degree d (d=0..{D}):")
    print("   " + " ".join(f"{v:.1e}" for v in gF))
    print(f"   ratios: " + " ".join(f"{gF[i+1]/gF[i]:.2f}" for i in range(4, D) if gF[i] > 0))
    print(f" {name}: max coefficient of delta X at degree d:")
    print("   " + " ".join(f"{v:.1e}" for v in gX))
    print(f"   ratios: " + " ".join(f"{gX[i+1]/gX[i]:.2f}" for i in range(4, D) if gX[i] > 0))
    # value of delta F on the circle (should vanish): sum over degrees of row contributions
    tr = np.zeros(2 * D + 1, dtype=complex)
    for dd, a in Fk.items():
        for j in range(dd + 1):
            tr[2 * j - dd + D] += a[j] * r0 ** dd
    print(f"   trace on |y|=r0: max |row| = {np.max(np.abs(tr)):.1e}; |x| = {np.linalg.norm(x):.2f}")
