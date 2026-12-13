"""T0/T1 survey: every configuration x surface in S_T u S_H.

Direct D_b (base and refined grids, three band pieces), frozen score on the design band, Q1, E, S_half,
and the epsilon-scaling check on the surface nearest s=0.5.
Usage: survey.py OUT.json [configs...]
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import data  # noqa: E402
import direct  # noqa: E402
import metrics  # noqa: E402

out_path = HERE / sys.argv[1]
names = sys.argv[2:] or ["NCSX", "LSP53", "QAasym", "HSX", "QHb5", "LPQA"]
results = json.loads(out_path.read_text()) if out_path.exists() else []
done = {(r["config"], round(r["s"], 6)) for r in results}

for name in names:
    surfs = data.surfaces(name, data.S_T + data.S_H)
    seen = set()
    s_mid = min((r["s"] for r in surfs), key=lambda s: abs(s - 0.5))
    for r in surfs:
        key = (name, round(r["s"], 6))
        if key in seen or key in done:
            continue
        seen.add(key)
        tic = time.time()
        item = dict(config=name, set=data.CONFIGS[name][1], s=r["s"], iota=r["iota"], N=r["N"], nfp=r["nfp"],
                    w=r["iota"] - r["N"], nmodes=len(r["rows"]),
                    roles=[lab for lab, ss in (("T", data.S_T), ("H", data.S_H))
                           if any(abs(r["s"] - x) == min(abs(q["s"] - x) for q in surfs) for x in ss)])
        for g in ("base", "refined"):
            item[g] = direct.direct(r["rows"], r["iota"], r["N"], r["nfp"], grid=g)
        sc = metrics.Score(r["rows"], r["iota"], r["N"])
        item["score"] = dict(ok=sc.ok, error=sc.error, guard_build=sc.guard_build)
        if sc.ok:
            t1 = time.time()
            D2, guard = sc.value()
            item["score"].update(D2lin=D2, guard=guard, P_s=sc.probability, seconds_eval=time.time() - t1)
        item["qs"] = metrics.qs_norms(r["rows"], r["N"], r["nfp"])
        if abs(r["s"] - s_mid) < 1e-12:
            item["eps"] = []
            for eps in (0.25, 1 / 16):
                d = direct.direct(r["rows"], r["iota"], r["N"], r["nfp"], grid="base",
                                  pieces=((0.15, 0.85),), scale_off=eps)
                item["eps"].append(dict(eps=eps, D2=d["pieces"][0]["D2"], nonsimple=d["pieces"][0]["nonsimple"]))
        item["seconds"] = time.time() - tic
        results.append(item)
        out_path.write_text(json.dumps(results, indent=1))
        b, f = item["base"]["pieces"][1], item["refined"]["pieces"][1]
        lin = item["score"].get("D2lin")
        print(f"{name:7s} s={r['s']:.3f} w={item['w']:+.3f} Db={np.sqrt(b['D2']):.4e} ref_rel={abs(np.sqrt(f['D2']/b['D2'])-1) if b['D2']>0 else 0:.1e} "
              f"ns={b['nonsimple']}/{f['nonsimple']} pieces_ns={[p['nonsimple'] for p in item['base']['pieces']]} "
              f"lin={np.sqrt(lin) if lin is not None else None} ratio={np.sqrt(lin/b['D2']) if lin and b['D2']>0 else None} "
              f"score={item['score']} Q1={item['qs']['Q1']:.3e} E={item['qs']['E']:.3e} t={item['seconds']:.0f}s",
              flush=True)
print("done")
