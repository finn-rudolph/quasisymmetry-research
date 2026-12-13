"""Post hoc: does chi = (E/|w|)/depth (or Q1/depth) separate simple from non-simple design-band surfaces?"""
import json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sv = json.loads((HERE / "survey.json").read_text())
rows = []
for it in sv:
    b = it["base"]
    depth = b["bmax_s"] - b["bmin_s"]
    ns = b["pieces"][1]["nonsimple"] + it["refined"]["pieces"][1]["nonsimple"]
    chi = it["qs"]["E"] / abs(it["w"]) / depth
    rows.append((chi, it["qs"]["Q1"] / depth, ns == 0, it["config"], it["s"], b["pieces"][1]["nonsimple"] / (b["grid"][0] * b["grid"][1])))
rows.sort()
for chi, q, simple, c, s, frac in rows:
    print(f"chi={chi:.4f} Q1/depth={q:.4f} {'simple' if simple else 'NON-SIMPLE'} frac_base={frac:.3f} {c} s={s:.3f}")
ok = [r[0] for r in rows if r[2]]; bad = [r[0] for r in rows if not r[2]]
print(f"chi: max over simple {max(ok):.4f}, min over non-simple {min(bad):.4f} -> {'separates' if max(ok) < min(bad) else 'overlaps'}")
ok = [r[1] for r in rows if r[2]]; bad = [r[1] for r in rows if not r[2]]
print(f"Q1/depth: max over simple {max(ok):.4f}, min over non-simple {min(bad):.4f} -> {'separates' if max(ok) < min(bad) else 'overlaps'}")
