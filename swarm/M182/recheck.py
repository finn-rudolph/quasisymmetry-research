"""Resolution re-evaluation of T2 pool-0 decision candidates and all T3 steps (PROTOCOL_CHANGES 4 and 13:28).

Usage: recheck.py CONFIG GRIDNAME   (GRIDNAME: refined | conv = (64, 64, 256, 1024))
Candidates are regenerated from the recorded seeds (same RNG sequence as t23.py).
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import direct  # noqa: E402
import t23  # noqa: E402

GRID = {"refined": "refined", "conv": (64, 64, 256, 1024)}


def t2_x(cfg, pool, K=12, rho=0.5):
    rng = np.random.default_rng(182000 + 10 * cfg.ci + pool)
    xs = []
    for _ in range(K):
        x = rng.standard_normal(len(cfg.keys)) * cfg.off
        xs.append(x * rho / cfg.budget(x))
    return xs


def main(name, gname):
    grid = GRID[gname]
    cfg = t23.Config(name)
    out = HERE / f"recheck_{name}_{gname}.json"
    res = json.loads(out.read_text()) if out.exists() else dict(config=name, grid=gname, t2={}, t3={})
    t3p = HERE / f"t3_{name}.json"
    if t3p.exists():
        t3 = json.loads(t3p.read_text())
        rng = np.random.default_rng(183000 + cfg.ci)
        V = rng.standard_normal((len(cfg.keys), t3["dim"])) * cfg.off[:, None]
        todo = [("start", np.zeros(len(cfg.keys)))] + [(f"{s['rho']}:{s['objective']}", V @ np.array(s["y"]))
                                                       for s in t3["steps"]]
        for lab, x in todo:
            if lab in res["t3"]:
                continue
            ev = cfg.evaluate(x, grid)
            res["t3"][lab] = dict(direct=t23.summarize(ev), raw=ev)
            out.write_text(json.dumps(res, indent=1))
            print(name, "t3", lab, json.dumps(res["t3"][lab]["direct"]), flush=True)
    t2p = HERE / f"t2_{name}.json"
    if t2p.exists():
        t2 = json.loads(t2p.read_text())
        pool = [p for p in t2["pools"] if p["pool"] == 0][0]
        cands = pool["cands"]
        sel = set()
        for m in ("R", "Q1", "E"):
            sel.add(int(np.argmin([c["metrics"][m] for c in cands])))
        for crit in ("T_design", "H_design", "H_wide", "H_excl"):
            vals = [c["direct"].get(crit) for c in cands]
            if all(v is not None for v in vals):
                sel.update(int(i) for i in np.argsort(vals)[:3])
        xs = t2_x(cfg, 0)
        for i in sorted(sel):
            if str(i) in res["t2"]:
                continue
            ev = cfg.evaluate(xs[i], grid)
            res["t2"][str(i)] = dict(direct=t23.summarize(ev), raw=ev)
            out.write_text(json.dumps(res, indent=1))
            print(name, "t2 pool0 cand", i, json.dumps(res["t2"][str(i)]["direct"]), flush=True)
    print("done", name, gname)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
