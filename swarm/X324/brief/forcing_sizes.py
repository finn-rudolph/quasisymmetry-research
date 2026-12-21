"""X324 brief writer. Sizes of the degree-five forcing of Lean's recursion, generic data with b03 = 0:
the residuals of X = shape d 4 that beforeFree reads at m = 5 (euler degree 5, longResidual degree 5,
jacResidual degree 4) and the curl du Pv - dv Pu at degree 4. These are scalars, so they do not depend on
the frame. Prints terms and the number of slots [u^(d-i) v^i K^j b^e] with a nonzero coefficient."""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lean_rows as LR

def slots(f):
    keys = set()
    for m in f.to_dict():
        i = m[LR.IX["v"]]
        j = (m[LR.IX["k"]] - m[LR.IX["ki"]])
        assert j % 2 == 0
        keys.add((i, j // 2, m[LR.IX["b"]]))
    return len(keys)

for a in (1, 2):
    t = time.time()
    L = LR.Lean(a, c03=False)
    L.shape = {1: L.leading()}
    for m in range(2, 5):
        L.shape[m] = L.advance(m, L.shape[m - 1])
    X = L.shape[4]
    parts = {"euler5": L.euler(X).part(5), "long5": L.longResidual(X).part(5),
             "jac4": L.jacResidual(X).part(4), "curl4": (L.Pv(X).du() - L.Pu(X).dv()).part(4)}
    print(f"a = {a} ({time.time() - t:.1f}s)")
    for key, p in parts.items():
        f = p.p.get(5 if key.endswith("5") else 4, LR.ZERO)
        print(f"  {key}: {len(f)} terms, {slots(f)} slots")
