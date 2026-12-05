import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "X84" / "review"))
import eng
rr = eng.rows()
for k, (p, top) in rr.items():
    jets = [v for v in eng.NAMES if v[0] in "cd" and p.degree(eng.IX[v]) > 0] if hasattr(p,'degree') else None
    degs = {v: p.degrees()[eng.IX[v]] for v in eng.NAMES if v[0] in "cd" and p.degrees()[eng.IX[v]] > 0}
    print(k, "terms", len(p), "top", top, "jet degrees", degs, flush=True)
