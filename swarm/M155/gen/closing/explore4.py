import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from elim import Elim
from qslib.singular import run, emit
R = sys.argv[1]
E = Elim(str(Path(__file__).resolve().parents[2] / "brief" / f"fin_R{R}w_N3.txt"))
E.unit_pivots(allow_units=True, verbose=False)
E.drop_zero()
names = [n for n in E.eqs if n.endswith("[1]")]
gens = [E.eqs[n] for n in names]
used = sorted({v for f in gens for v, d in zip(E.vars, f.degrees()) if d}, key=E.vars.index)
order = sys.argv[2] if len(sys.argv) > 2 else "dp"
body = f"ring r = 0, ({','.join(used)},idl), {order};\nideal I = " + ",\n".join(str(f) for f in gens) + ", dl*idl-1;\n"
body += "option(redSB); ideal S = eliminate(I, idl); S = std(S);\n" + emit("size", "size(S)") + emit("dim", "dim(S)")
body += "int i; for (i=1; i<=size(S); i++) { print(\"G\" + string(i) + \": \" + string(size(S[i])) + \" :: \" + string(S[i])); }\n"
r = run(body, timeout=120, max_rss_gb=1.8)
print(used, r.ok, r.reason, f"{r.seconds:.1f}s", r.values.get("size"), r.values.get("dim"))
for line in r.output.splitlines():
    if line.startswith("G"):
        print(line[:400])
