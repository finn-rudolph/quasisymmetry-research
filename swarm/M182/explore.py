"""POST HOC exploration (not pre-registered; labelled separately in result.md).

E1 sign-flip pools: each off-line wave flips sign with probability 1/2 (x = -2), same at every radius.
   Q1 is exactly unchanged, E nearly so; only phase/sign information distinguishes candidates. This isolates the
   coherence claim of X166 (signed interference within a k block). Seeds 184000 + 10*ci + pool.
E2 wide-band score step: T3 with the frozen score built on band (0.05, 0.95) instead of (0.15, 0.85), same
   subspace and budgets as T3, to test whether the pitch overfitting of the design-band score step disappears.
Usage: explore.py e1|e2 CONFIG
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import metrics  # noqa: E402
import t23  # noqa: E402


def e1(cfg, pools=4, K=12):
    out = HERE / f"explore_e1_{cfg.name}.json"
    res = json.loads(out.read_text()) if out.exists() else dict(config=cfg.name, pools=[])
    have = {p["pool"] for p in res["pools"]}
    for pool in range(pools):
        if pool in have:
            continue
        rng = np.random.default_rng(184000 + 10 * cfg.ci + pool)
        cands = []
        for c in range(K):
            x = np.where(cfg.off & (rng.random(len(cfg.keys)) < 0.5), -2.0, 0.0)
            m = cfg.metrics_T(x)
            ev = cfg.evaluate(x, "base")
            cands.append(dict(c=c, budget=cfg.budget(x), metrics=m, direct=t23.summarize(ev), raw=ev))
            print(cfg.name, "e1 pool", pool, "cand", c, json.dumps(cands[-1]["direct"]), json.dumps(m), flush=True)
        res["pools"].append(dict(pool=pool, seed=184000 + 10 * cfg.ci + pool, cands=cands))
        out.write_text(json.dumps(res, indent=1))


def e2(cfg, dim=24, rhos=(0.25, 0.5)):
    out = HERE / f"explore_e2_{cfg.name}.json"
    rng = np.random.default_rng(183000 + cfg.ci)          # same subspace as T3
    V = rng.standard_normal((len(cfg.keys), dim)) * cfg.off[:, None]
    Bm = V.T @ (cfg.d[:, None] * V) / cfg.boff2
    nT = len(cfg.train)
    aR, AR = [], []
    for r in cfg.train:
        sc = metrics.Score(r["rows"], r["iota"], r["N"], band=(0.05, 0.95))
        if not sc.ok:
            raise SystemExit(f"wide-band score not applicable: {sc.error}")
        a, M = sc.quad()
        aR.append(a / np.sqrt(nT))
        AR.append(M @ V / np.sqrt(nT))
    a, A = np.concatenate(aR), np.vstack(AR)
    res = dict(config=cfg.name, steps=[])
    for rho in rhos:
        y, mu = t23.tr_solve(a, A, Bm, rho)
        x = V @ y
        ev = cfg.evaluate(x, "base")
        res["steps"].append(dict(rho=rho, objective="R_wide", budget=cfg.budget(x), metrics=cfg.metrics_T(x),
                                 direct=t23.summarize(ev), raw=ev))
        print(cfg.name, rho, "R_wide", json.dumps(res["steps"][-1]["direct"]), flush=True)
        out.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    task, name = sys.argv[1:3]
    cfg = t23.Config(name)
    (e1 if task == "e1" else e2)(cfg)
