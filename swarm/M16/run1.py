"""R3: non-symmetric solutions of the stage-L vacuum witness system from random low-stage starts, continued stage by
stage (homotopy from the padded lower solution, top level pre-filled by least squares), with local analysis.
usage: run1.py seed L0 Lmax [rho] [tag]"""
import sys, time, json
import numpy as np
from vj import Stage
from cont import newton, embed, fill_top, homotopy, analyse, strain_norms, invariants, normalise

seed, L0, Lmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rho = float(sys.argv[4]) if len(sys.argv) > 4 else 0.7
tag = sys.argv[5] if len(sys.argv) > 5 else f"s{seed}"
rng = np.random.default_rng(seed)
t0 = time.time()
S = Stage(L0)
X = rng.standard_normal(S.nunk) * rho ** (S.collev - 1.0)
X, ok, hist = newton(S, X, maxit=40)
print(f"[{tag}] stage {L0}: newton ok={ok} |F| {hist[-1]:.2e} its {len(hist)}", flush=True)
if not ok:
    sys.exit(1)
X = normalise(S, X)
out = {}
for L in range(L0, Lmax + 1):
    if L > L0:
        Sn = Stage(L)
        Xn = fill_top(Sn, embed(S, X, Sn))
        r0 = np.linalg.norm(Sn.residual(Xn))
        Xn, ok, t = homotopy(Sn, Xn)
        Xn, ok2, hist = newton(Sn, Xn, maxit=10)
        print(f"[{tag}] stage {L}: genuine residual after pad {r0:.2e}; homotopy ok={ok} (t={t:.4f}); "
              f"polish |F| {hist[-1]:.2e}  [{time.time() - t0:.0f}s]", flush=True)
        if not (ok and ok2):
            np.save(f"swarm/M16/runs/{tag}_fail_L{L}.npy", Xn)
            break
        S, X = Sn, normalise(Sn, Xn)
    a = analyse(S, X)
    inv_ = invariants(S, X)
    sn = strain_norms(S, X)
    print(f"   L={L}: rank {a['rank']} (gap {a['gap'][0]:.1e}|{a['gap'][1]:.1e}), dim T Z = {a['dimT']}, "
          f"proj onto levels<=K: {a['proj']}", flush=True)
    print(f"   |B0| {inv_['B0']:.3f} uperp {inv_['uperp']:.3f} G0 {inv_['G0']:.3f} |gFxgG| {inv_['eFG']:.3f} "
          f"strain ev {np.round(inv_['strain_ev'], 4)}; |S_u| per degree {[f'{v:.2e}' for v in sn]}; "
          f"max|X| by level {[f'{np.abs(X[S.collev == l]).max():.1e}' for l in range(1, L + 1)]}", flush=True)
    np.save(f"swarm/M16/runs/{tag}_L{L}.npy", X)
    out[L] = dict(rank=a['rank'], dimT=a['dimT'], proj=a['proj'], strain=sn)
json.dump(out, open(f"swarm/M16/runs/{tag}.json", "w"))
