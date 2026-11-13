"""Promote every saved jets3d candidate matching a glob to higher jet degree WITH the deflations kept on
(so the solver cannot slide into the Killing or isodynamic families). A genuine formal solution must survive to
n >= 7 (P1: spurious non-symmetric jets exist up to degree 5).
usage: promote_all.py 'glob' K n nmax class level pinorm [defl] [isodefl] [fix 0|1] [hset]"""
import sys, glob, numpy as np, jax.numpy as jnp
from jets3d import J3, lm
pat, K, n0, nmax, cls, level, pinorm = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), float(sys.argv[7])
defl = float(sys.argv[8]) if len(sys.argv) > 8 else 0.05; isodefl = float(sys.argv[9]) if len(sys.argv) > 9 else 0.05
fix = (sys.argv[10] != "0") if len(sys.argv) > 10 else False
hset = [int(v) for v in sys.argv[11].split(",")] if len(sys.argv) > 11 else None
files = sorted(f for f in glob.glob(pat) if "_p" not in f.split("/")[-1])
Ss = {n: J3(K, n, fix, cls, level, pinorm, defl, isodefl, hset) for n in range(n0, nmax + 1)}
import time; T0 = time.time()
import os
NTRY = int(os.environ.get("NTRY", "3"))
rng = np.random.default_rng(0); summary = []
for f in files:
    th = np.load(f); n = n0; S = Ss[n]
    if fix: 
        for q in Ss.values(): q.amp = np.array(S.diag(th)["amps"])[[k - 1 for k in S.hset]] if hset else np.array(S.diag(th)["amps"])
    d = S.diag(th); print(f"{f.split('/')[-1]}: n={n} res={float(np.linalg.norm(S.res(jnp.asarray(th)))):.1e} killr={d['killr']:.1e} Evar={d['Evar_t']:.1e}", flush=True)
    status = "survived"
    while n < nmax:
        S2 = Ss[n + 1]; co = th[:S.ncoef].reshape(3, S.nb, -1); co2 = np.zeros((3, S2.nb, len(S2.mon)))
        pos = {m: i for i, m in enumerate(S2.mon)}
        for i, m in enumerate(S.mon): co2[:, :, pos[m]] = co[:, :, i]
        base = np.concatenate([co2.ravel(), th[S.ncoef:], np.zeros(S2.nlam - S.nlam)])
        new = np.ones((3, S2.nb, len(S2.mon)), bool)
        for i, m in enumerate(S.mon): new[:, :, pos[m]] = False
        new = np.concatenate([new.ravel(), np.zeros(S.nlam, bool), np.ones(S2.nlam - S.nlam, bool)])
        best = None
        for t in range(NTRY):
            th2, f2 = lm(S2, base + (0.0 if t == 0 else 0.2) * rng.normal(size=S2.nth) * new, maxit=300, stall=60)
            if best is None or f2 < best[1]: best = (th2, f2)
            if f2 < 1e-10: break
        th, S, n = best[0], S2, n + 1; d = S.diag(th)
        if best[1] < 1e-9: np.save(f.replace(f"_n{n0}_", f"_n{n}_"), th)
        print(f"   [{time.time()-T0:.0f}s] n={n}: res={best[1]:.1e} k00={d['k00']:.1e} klow={d['klow']:.1e} killr={d['killr']:.1e} Evar={d['Evar_t']:.1e} planar={d['planar']:.1e}", flush=True)
        if best[1] > 1e-9: status = f"dies at n={n} (res {best[1]:.1e})"; break
    summary.append((f.split("/")[-1], status, d["killr"], d["Evar_t"]))
print("SUMMARY")
for s in summary: print(f"  {s[0]}: {s[1]}  killr={s[2]:.1e} Evar={s[3]:.1e}")
