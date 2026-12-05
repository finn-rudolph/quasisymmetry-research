"""Fork F: is the transport row D_H2 needed for the U = 0 / V = 0 candidate sets? Singular lex of the angular
equations of zero_angular.txt (or reflected_angular.txt) without D_H2, guard h(h+1)(o-4) (r for V0)."""
import sys
from pathlib import Path
import sympy as s
from qslib import singular as sg

HERE = Path(__file__).resolve().parent


def main(src, var):
    eq = []
    for line in (HERE.parents[1] / src).read_text().splitlines():
        if " position coefficients " in line and not line.startswith("D_H2"):
            eq.extend(s.sympify(line.split(" position coefficients ", 1)[1]))
    x = s.Symbol(var)
    z = s.Symbol("zi")
    eq.append(z * x * (x + 1) * (s.Symbol("o") - 4) - 1)
    names = sorted(set().union(*(v.free_symbols for v in eq)), key=lambda p: (p.name == var, p.name))
    ns = list(map(str, names))
    code = [sg.ring(0, ns, order="lp", name="R"), sg.ideal(eq, ns), "option(redSB); ideal G=std(I);",
            sg.emit("dimension", "dim(G)"), sg.emit("vdim", "vdim(G)"), sg.emit("basis", "G")]
    ret = sg.run("\n".join(code), timeout=600, max_rss_gb=1)
    if not ret.ok:
        print("unfinished", ret.reason); return 3
    print("equations", len(eq), "variables", ns)
    print("dimension", ret.values["dimension"], "vdim", ret.values["vdim"])
    basis = [s.sympify(p.replace("^", "**")) for p in ret.values["basis"].split(",")]
    uni = [p for p in basis if p.free_symbols == {x}]
    for p in uni:
        print("univariate in", var, s.factor(p))
    print("complete")
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
