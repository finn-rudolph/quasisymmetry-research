"""R3b: as run1.py, with balanced x-scaling between stages and scale-invariant monitors
cos(B,gF) (G0 = 0 is the degenerate stratum), sin(gF,gG), sin(u,B); strain eigenvalue / |grad u| at the point.
usage: run2.py seed L0 Lmax [rho] [tag]"""
import sys, time, json
import numpy as np
from vj import Stage
from cont import newton, embed, fill_top, homotopy, analyse, strain_norms, balance, cosines

seed, L0, Lmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rho = float(sys.argv[4]) if len(sys.argv) > 4 else 0.7
tag = sys.argv[5] if len(sys.argv) > 5 else f"b{seed}"
rng = np.random.default_rng(seed)
t0 = time.time()
S = Stage(L0)
X = rng.standard_normal(S.nunk) * rho ** (S.collev - 1.0)
X, ok, hist = newton(S, X, maxit=40)
print(f"[{tag}] stage {L0}: newton ok={ok} |F| {hist[-1]:.2e}", flush=True)
if not ok:
    sys.exit(1)
X = balance(S, X)
for L in range(L0, Lmax + 1):
    if L > L0:
        Sn = Stage(L)
        Xn = fill_top(Sn, embed(S, X, Sn))
        r0 = np.linalg.norm(Sn.residual(Xn))
        Xn, ok, t = homotopy(Sn, Xn, h0=0.02)
        Xn, ok2, hist = newton(Sn, Xn, maxit=10)
        print(f"[{tag}] stage {L}: pad residual {r0:.2e}; homotopy ok={ok} (t={t:.4f}); polish |F| {hist[-1]:.2e}"
              f"  [{time.time() - t0:.0f}s]", flush=True)
        if not (ok and ok2):
            np.save(f"swarm/M16/runs/{tag}_fail_L{L}.npy", Xn)
            break
        S, X = Sn, balance(Sn, Xn)
    a = analyse(S, X)
    c1, c2, c3 = cosines(S, X)
    sn = strain_norms(S, X)
    print(f"   L={L}: rank {a['rank']} (gap {a['gap'][0]:.1e}|{a['gap'][1]:.1e}) dimT {a['dimT']} proj {a['proj']}; "
          f"cos(B,gF) {c1:+.3f} sin(gF,gG) {c2:.3f} sin(u,B) {c3:.3f}; |S_u|_d/|S_u|_0 "
          f"{[f'{v / sn[0]:.1e}' for v in sn[1:]]}; max|X_l| {[f'{np.abs(X[S.collev == l]).max():.0e}' for l in range(1, L + 1)]}",
          flush=True)
    np.save(f"swarm/M16/runs/{tag}_L{L}.npy", X)
