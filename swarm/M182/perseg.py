"""Post hoc: per-surface drift ratios (step/start) of the T3 steps, design band and excluded pieces."""
import json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
for name in sys.argv[1:]:
    t3 = json.loads((HERE / f"t3_{name}.json").read_text())
    st = {e["s"]: e for e in t3["start"]["raw"]}
    print(name)
    for s in t3["steps"]:
        line = []
        for e in s["raw"]:
            b = st[e["s"]]
            ns = "*" if any(p["nonsimple"] for p in (e["pieces"][1], b["pieces"][1])) else ""
            d = np.sqrt(e["pieces"][1]["D2"] / b["pieces"][1]["D2"])
            x = np.sqrt((e["pieces"][0]["D2"] + e["pieces"][2]["D2"]) / (b["pieces"][0]["D2"] + b["pieces"][2]["D2"]))
            line.append(f"{e['role']}{e['s']:.2f}:{d:.3f}{ns}/{x:.3f}")
        print(f"  rho={s['rho']} {s['objective']:6s} " + " ".join(line))
