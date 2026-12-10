"""Rerun lean/gen/germ_orbit.py with its output redirected into swarm/X98/review/regen/ (referee copy)."""
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "lean/gen"))
import tstar4  # noqa: E402
import germ_orbit  # noqa: E402

tstar4.ROOT = HERE / "regen"  # SOURCE was fixed at import; only the output path moves
(HERE / "regen/lean/QS/Data").mkdir(parents=True, exist_ok=True)
germ_orbit.main()
out = HERE / "regen/lean/QS/Data/GermOrbit.lean"
committed = ROOT / "lean/QS/Data/GermOrbit.lean"
for p in (out, committed):
    print(hashlib.sha256(p.read_bytes()).hexdigest(), p.relative_to(ROOT))
print("identical" if out.read_bytes() == committed.read_bytes() else "DIFFERENT")
