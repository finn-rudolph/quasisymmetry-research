import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from elim import Elim
R = sys.argv[1]
E = Elim(str(Path(__file__).resolve().parents[2] / "brief" / f"fin_R{R}w_N3.txt"))
if R == "2":
    E.divide("Da[1]", "dl"); E.pivot("Da[1]", "w0")
E.unit_pivots(allow_units=True, verbose=False)
E.drop_zero()
n, t, used = E.size()
print(used)
for k, f in sorted(E.eqs.items(), key=lambda kv: len(kv[1])):
    d = dict(zip(E.vars, f.degrees()))
    print(f"{k:12s} {len(f):5d} " + " ".join(f"{v}:{d[v]}" for v in used if d[v]))
    for v in ("mFFG", "mFGG", "mGGG", "lFF", "lFG", "lGG"):
        if d[v] == 1:
            s = f.derivative(v)
            print(f"      d/d{v}: {str(s.factor())[:160]}")
