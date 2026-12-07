import sys, time, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from elim import Elim, singular_lift
R = sys.argv[1]
t0 = time.time()
E = Elim(str(Path(__file__).resolve().parents[2] / "brief" / f"fin_R{R}w_N3.txt"))
if R == "2":
    E.divide("Da[1]", "dl")
    E.pivot("Da[1]", "w0")
E.unit_pivots(allow_units=True)
n, t, used = E.size()
print(f"left: {n} eqs, {t} terms, vars {used}; {time.time()-t0:.1f}s", flush=True)
if "lift" in sys.argv:
    cof, r = singular_lift(E, timeout=int(sys.argv[-1]), modp="modp" in sys.argv)
    print("lift:", r.ok, f"{r.seconds:.1f}s", r.peak_rss_kb)
    if cof is not None:
        print("chk", r.values["chk"][:100])
        print("cofactors:", len(cof), "chars", sum(len(v) for v in cof.values()))
