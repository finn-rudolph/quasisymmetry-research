"""X143 brief, first test part 2: in an odd toroidal sector kappa, the extended closed-line linearisation (dLS
recursion with the degree-0/1 data free) has a 2-dim formal kernel of first-order perturbations keeping the torus
|y| = r0 QS; its harmonic data grow factorially in two sequences (+N, -N).  A convergent kernel needs both growing modes
cancelled: scan r0 for zeros of sigma_2/sigma_1 of the per-sign-normalised tail matrix (2 kernel vectors x tail).
Usage: stokes_scan.py kappa D r0min r0max step [window_lo window_hi]"""
import sys, numpy as np
sys.path.insert(0, 'swarm/X143/brief')
import dls_lin as L
kap, D = int(sys.argv[1]), int(sys.argv[2])
r0s = np.arange(float(sys.argv[3]), float(sys.argv[4]) + 1e-12, float(sys.argv[5]))
wlo = int(sys.argv[6]) if len(sys.argv) > 6 else D - 10
whi = int(sys.argv[7]) if len(sys.argv) > 7 else D - 4
A, units = L.degree0_constraints(kap)
u, s, vh = np.linalg.svd(A); null = vh[4:].conj()
inp = [L.combine_units(units, v) for v in null]; n01 = len(inp)
harm = [(N, s) for N in range(2, D + 1) for s in (1, -1)]
F, p, Xs, checks, res, nt = L.response(kap, D, inp, harm)
print(f"kappa={kap} D={D}: reduced-equation residuals {max(res):.1e}; tail window N={wlo}..{whi}")
for r0 in r0s:
    M = L.matrix(F, kap, nt, D, r0)
    cs = np.array([1.0] * n01 + [r0 ** (-N) for (N, s) in harm]); S = M * cs[None, :]
    rows = np.arange(-D, D + 1); sq, low = np.abs(rows) >= 2, np.abs(rows) <= 1
    hc = list(range(n01, n01 + len(harm)))
    G = -np.linalg.solve(S[np.ix_(sq, hc)], S[np.ix_(sq, list(range(n01)))])
    Beff = S[np.ix_(low, list(range(n01)))] + S[np.ix_(low, hc)] @ G
    sb = np.linalg.svd(Beff, compute_uv=False)
    _, _, vb = np.linalg.svd(Beff); K = vb[3:].conj()
    Dk = G @ K.T
    Tp = Dk[[2*(N-2) for N in range(wlo, whi + 1)], :]
    Tm = Dk[[2*(N-2) + 1 for N in range(wlo, whi + 1)], :]
    T = np.vstack([Tp / np.linalg.norm(Tp), Tm / np.linalg.norm(Tm)])
    st = np.linalg.svd(T, compute_uv=False)
    # growth check: is the tail factorial? ratio of successive |d+| maxima over the two kernel vectors
    g = [np.max(np.abs(Dk[2*(N-2), :])) for N in range(wlo, whi + 1)]
    rat = g[-1] / g[-2] if g[-2] > 0 else np.nan
    print(f"  r0={r0:.3f}: B_eff sv3 {sb[2]:.2e}; tail sigma2/sigma1 = {st[1]/st[0]:.3e}; last tail ratio {rat:.2f}",
          flush=True)
