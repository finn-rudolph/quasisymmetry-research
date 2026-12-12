# X143 brief, first test (brief writer, 12 Dec 2026). Run from the repository root: swarm/sw run X143 swarm/X143/brief/conv_D.py <args>
import sys, time, numpy as np
sys.path.insert(0, 'swarm/X143/brief')
import dls_lin as L
kap = int(sys.argv[1]); Ds = [int(x) for x in sys.argv[2].split(',')]; r0s = [float(x) for x in sys.argv[3].split(',')]
A, units = L.degree0_constraints(kap)
u, s, vh = np.linalg.svd(A); null = vh[4:].conj()
inp = [L.combine_units(units, v) for v in null]; n01 = len(inp)
for D in Ds:
    t0 = time.time()
    harm = [(N, s) for N in range(2, D + 1) for s in (1, -1)]
    F, p, Xs, checks, res, nt = L.response(kap, D, inp, harm)
    print(f"D={D}: residuals {max(res):.1e}, {time.time()-t0:.0f}s", flush=True)
    for r0 in r0s:
        M = L.matrix(F, kap, nt, D, r0)
        cs = np.array([1.0] * n01 + [r0 ** (-N) for (N, s) in harm]); S = M * cs[None, :]
        rows = np.arange(-D, D + 1); sq, low = np.abs(rows) >= 2, np.abs(rows) <= 1
        hc = list(range(n01, n01 + len(harm)))
        Ssq = S[np.ix_(sq, hc)]
        G = -np.linalg.solve(Ssq, S[np.ix_(sq, list(range(n01)))])
        Beff = S[np.ix_(low, list(range(n01)))] + S[np.ix_(low, hc)] @ G
        svq = np.linalg.svd(Ssq, compute_uv=False)
        sv = np.linalg.svd(Beff, compute_uv=False)
        # fixed test direction: x = first null direction of Beff
        _, _, vb = np.linalg.svd(Beff); x = vb[-1].conj()
        d = G @ x
        mags = [max(abs(d[2*(N-2)]), abs(d[2*(N-2)+1])) for N in range(2, D + 1)]
        # also the response to a fixed degree-0/1 direction (unit x = e1) without the low-row condition
        d1 = G[:, 0]
        m1 = [max(abs(d1[2*(N-2)]), abs(d1[2*(N-2)+1])) for N in range(2, D + 1)]
        print(f"  r0={r0}: square block min sv {svq[-1]:.3e}; B_eff sv {np.array2string(sv, precision=3)}")
        print(f"     |d_N| (kernel), N=2..: " + " ".join(f"{v:.1e}" for v in mags))
        print(f"     |d_N| (direction 1, no low rows): " + " ".join(f"{v:.1e}" for v in m1), flush=True)
