import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from elim import Elim, gb_with_inverse, linear_candidates, derive
R = sys.argv[1]
E = Elim(str(Path(__file__).resolve().parents[2] / "brief" / f"fin_R{R}w_N3.txt"))
E.unit_pivots(allow_units=True, verbose=False)
E.drop_zero()
t0 = time.time()
cnt = 0
for lev in (1, 2, 3):
    while True:
        names = [n for n in E.eqs if not n.startswith("g") and int(n.split("[")[1][:-1]) <= lev and E.eqs[n] != 0]
        gb = gb_with_inverse(E, names, timeout=90)
        if gb is None:
            print(f"level {lev}: GB timeout", flush=True); break
        if any(g.is_constant() and g != 0 for g in gb):
            print(f"level {lev}: GB = [1]", flush=True); break
        cands = linear_candidates(E, gb)
        print(f"level {lev}: GB {len(gb)} elements, {len(cands)} linear candidates", flush=True)
        if not cands:
            break
        sz, h, v, unit = cands[0]
        res = derive(E, names, h, f"g{cnt}")
        if res is None:
            print("  derive failed for", v, str(h)[:100]); break
        E.pivot(res[0], v, unit)
        cnt += 1
        print(f"  derived g{cnt-1} ({sz} terms; dl^{res[1]}; multipliers {res[2]} chars), pivot {v} unit {unit}; "
              f"{E.size()[:2]}; {time.time()-t0:.1f}s", flush=True)
        E.unit_pivots(allow_units=True, verbose=True)
        E.drop_zero()
print(E.size())
import json
E.dump("/tmp/claude-1000/s/846515430040/scratchpad/R1_derived.json")
