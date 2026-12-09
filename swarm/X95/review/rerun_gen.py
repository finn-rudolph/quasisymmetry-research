"""Rerun lean/gen/tstar_gradings.py with its outputs redirected to a scratch root; print sha256 of both outputs."""
import hashlib, sys
from pathlib import Path
wt = Path(sys.argv[1]); out = Path(sys.argv[2])
sys.path.insert(0, str(wt / "lean/gen"))
import tstar_gradings as tg
tg.ROOT = out
tg.main()
for rel in ("lean/QS/Data/TStarUpperCoefficients.lean", "lean/QS/Tests/TStarUpperCoefficients.lean"):
    a = hashlib.sha256((out / rel).read_bytes()).hexdigest()
    b = hashlib.sha256((wt / rel).read_bytes()).hexdigest()
    print(rel, a, "matches committed" if a == b else f"DIFFERS from committed {b}")
