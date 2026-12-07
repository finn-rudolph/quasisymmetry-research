import sys, time
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from elim import Elim
R = sys.argv[1]
t0 = time.time()
E = Elim(str(__import__("pathlib").Path(__file__).resolve().parents[2] / "brief" / f"fin_R{R}w_N3.txt"))
print("start", E.size()[:2])
if R == "2":
    E.divide("Da[1]", "dl")
    E.pivot("Da[1]", "w0")
E.unit_pivots(max_terms=int(sys.argv[2]) if len(sys.argv) > 2 else None)
n, t, used = E.size()
print(f"left: {n} eqs, {t} terms, vars {used}; {time.time()-t0:.1f}s")
for k, f in sorted(E.eqs.items(), key=lambda kv: len(kv[1])):
    if f != 0:
        print(k, len(f), [v for v, d in zip(E.vars, f.degrees()) if d], str(f)[:150])
E.dump(f"/tmp/claude-1000/s/846515430040/scratchpad/R{R}_piv.json")
