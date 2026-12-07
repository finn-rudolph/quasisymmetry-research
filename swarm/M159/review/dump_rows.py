"""M159 referee: export X89's 24 rows from X88's LANE engine raw.py (via X89 referee's indep_rows.rows),
not from own.py (the brief writer's source). Pickles {key: (num, den)} per row into <outdir>/rows.pkl.
Usage: dump_rows.py <outdir>"""
import pickle
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm" / "X89" / "review"))
import indep_rows  # noqa: E402

out = Path(sys.argv[1])
rows = indep_rows.rows(None, log=lambda s: print(s, flush=True))
data = [{k: (int(q.p), int(q.q)) for k, q in r.items()} for r in rows]
with open(out / "rows.pkl", "wb") as f:
    pickle.dump(data, f)
print("rows", len(data), "terms", [len(r) for r in data])
