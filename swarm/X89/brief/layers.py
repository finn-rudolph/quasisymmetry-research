"""X89 brief: in which velocity layer (nominal degree minus actual velocity degree) does each profile constant first
enter each of the 24 generators? All 13 profiles symbolic, delta = 1, positions symbolic (X88 referee's engine)."""
import sys
from pathlib import Path

from flint import fmpq

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X88/review"))
import own  # noqa: E402

orders = int(sys.argv[1]) if len(sys.argv) > 1 else 1
F = own.Field({p: None for p in own.PROF}, fmpq(1))
IDX = own.IDX
print("layer = nominal velocity degree - velocity degree of the term; omF is reported through omF itself")
for row, m, ders in F.outputs(orders):
    d0 = own.TABLE_D[row]
    for j, f in enumerate(ders):
        first = {}
        for ex, dd in zip(f.monoms(), own.degrees(f, "velocity")):
            for p in own.PROF:
                if ex[IDX[p]]:
                    first[p] = min(first.get(p, 99), d0 + j - dd)
        print(row, j, "layers:", " ".join(f"{p}:{first[p]}" for p in own.PROF if p in first), flush=True)
