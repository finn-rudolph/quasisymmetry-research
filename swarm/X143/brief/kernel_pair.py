# X143 brief, first test (brief writer, 12 Dec 2026). Run from the repository root: swarm/sw run X143 swarm/X143/brief/kernel_pair.py <args>
import sys, time, numpy as np
sys.path.insert(0, 'swarm/X143/brief')
import dls_lin as L
kap = int(sys.argv[1]); D = int(sys.argv[2]); r0s = [float(x) for x in sys.argv[3].split(',')]
A, units = L.degree0_constraints(kap)
u, s, vh = np.linalg.svd(A); null = vh[4:].conj()
inp = [L.combine_units(units, v) for v in null]; n01 = len(inp)
harm = [(N, s) for N in range(2, D + 1) for s in (1, -1)]
F, p, Xs, checks, res, nt = L.response(kap, D, inp, harm)
print(f"kappa={kap} D={D}: residuals {max(res):.1e}")
for r0 in r0s:
    M = L.matrix(F, kap, nt, D, r0)
    cs = np.array([1.0] * n01 + [r0 ** (-N) for (N, s) in harm]); S = M * cs[None, :]
    rows = np.arange(-D, D + 1); sq, low = np.abs(rows) >= 2, np.abs(rows) <= 1
    hc = list(range(n01, n01 + len(harm)))
    G = -np.linalg.solve(S[np.ix_(sq, hc)], S[np.ix_(sq, list(range(n01)))])
    Beff = S[np.ix_(low, list(range(n01)))] + S[np.ix_(low, hc)] @ G
    sv = np.linalg.svd(Beff, compute_uv=False)
    _, _, vb = np.linalg.svd(Beff); K = vb[3:].conj()          # 2 x 5 kernel basis
    Dk = (G @ K.T)                                              # harmonic data (2(D-1) x 2)
    print(f" r0={r0}: B_eff sv {np.array2string(sv, precision=3)}")
    for i in range(K.shape[0]):
        d = Dk[:, i]
        print(f"   kernel {i}: |d_N+| " + " ".join(f"{abs(d[2*(N-2)]):.1e}" for N in range(2, D + 1)))
        print(f"             |d_N-| " + " ".join(f"{abs(d[2*(N-2)+1]):.1e}" for N in range(2, D + 1)))
    # decaying combination test: tail rows N in [Nlo, Nhi] (both signs), 2 columns
    Nlo, Nhi = D // 2, D - 3
    idx = [2*(N-2) + t for N in range(Nlo, Nhi + 1) for t in (0, 1)]
    head = [2*(N-2) + t for N in range(2, 5) for t in (0, 1)]
    Tm = Dk[idx, :] / np.linalg.norm(Dk[head, :], axis=0)[None, :]
    st = np.linalg.svd(Tm, compute_uv=False)
    print(f"   tail N={Nlo}..{Nhi} (normalised by the head N=2..4): singular values {np.array2string(st, precision=3)}")
