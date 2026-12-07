import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from elim import Elim
from qslib.singular import run, emit
R = sys.argv[1]
E = Elim(str(Path(__file__).resolve().parents[2] / "brief" / f"fin_R{R}w_N3.txt"))
if R == "2":
    E.divide("Da[1]", "dl"); E.pivot("Da[1]", "w0")
E.unit_pivots(allow_units=True, verbose=False)
E.drop_zero()
levels = sys.argv[2].split(",")
for lev in levels:
    names = [n for n in E.eqs if int(n.split("[")[1][:-1]) <= int(lev)]
    gens = [E.eqs[n] for n in names] + [E.G["dl"] * E.G["idl"] - 1]
    used = sorted({v for f in gens for v, d in zip(E.vars, f.degrees()) if d}, key=E.vars.index)
    body = f"ring r = 0, ({','.join(used)}), dp;\nideal I = " + ",\n".join(str(f) for f in gens) + ";\n"
    body += "option(redSB); ideal S = std(I);\n" + emit("size", "size(S)") + emit("dim", "dim(S)") + emit("S", "S")
    r = run(body, timeout=int(sys.argv[3]), max_rss_gb=1.8)
    print(f"level <= {lev}: {len(names)} eqs {names}; ok {r.ok} {r.reason} {r.seconds:.1f}s", flush=True)
    if r.ok:
        print("  size", r.values["size"], "dim", r.values["dim"], "S:", r.values["S"][:1500], flush=True)
