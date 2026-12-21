"""X324 brief writer. Term counts of the generic lower shapes (b03 = 0, wave and quartics symbolic) in three frames:
Lean's orthonormal (N_f, L_f, T_f) (lean_rows.py), the referee's (N_f/k, k L_f, T_f) (X313 review/disk.py) and
X313's metric frame (N_f/k + k sigma L_f, k L_f, T_f) (X312 curl.py, used by X313 projection.py)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "X312"))
import lean_rows as LR
import disk
from curl import Disk
from io import StringIO
from contextlib import redirect_stdout
for a in (1, 2):
    lean = LR.Lean(a, c03=False).run()
    ref = disk.Frenet(a)
    for m in range(2, 6):
        ref.solve(m)
    x = Disk(a)
    with redirect_stdout(StringIO()):
        x.prepare()
        for m in range(2, 6):
            x.step(m)
    print(f"a = {a}  shape degree m: terms of (N, L, T) components")
    for m in range(1, 6):
        le = [len(c.p.get(m, LR.ZERO)) for c in lean.shape[m]]
        re = [len(disk.normal(z)) for z in ref.shape[m]]
        xe = [len(z) for z in x.V[m]] if m in x.V else None
        print(f"  m={m}: Lean {le} sum {sum(le)} | referee {re} sum {sum(re)} | X313 metric {xe} sum {sum(xe) if xe else '-'}")
