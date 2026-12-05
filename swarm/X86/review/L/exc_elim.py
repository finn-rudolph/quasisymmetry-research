"""Fork L (X86 verdict 12): eliminate the own exceptional-fibre limit equations (exc_lim.py output) with Singular and
compare with the lane's saturated lex basis swarm/X86/first_exceptional_lex.txt (data only).
Ring Q[chi, eta, o, wf, x, zi]; ideal = own equations + p(x) + zi (o - 4) - 1 (the only guard: all pivots were
nonzero constants of Q[x]/(p), no symbol was inverted; the equations contain no 1/(4 - o)).
Usage: exc_elim.py SET1=file[:prefix] ... ; each set is the equations of the named files (EQ names containing the substring).
Also: per-equation K-proportionality of two files' equations with the same name (--prop fileA fileB).
"""
import sys
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from qslib import singular  # noqa: E402

X, WF, O, ETA, CHI, ZI = sp.symbols("x wf o eta chi zi")
PX = 2 * X ** 2 + 11 * X - 3
VARS = ["chi", "eta", "o", "wf", "x", "zi"]


def read_eqs(path, prefix=""):
    out = {}
    for line in Path(path).read_text().splitlines():
        if line.startswith("EQ "):
            _, name, e = line.split(" ", 2)
            if prefix in name:
                out[name] = sp.sympify(e.replace("^", "**"), locals={"x": X, "wf": WF, "o": O, "eta": ETA, "chi": CHI})
    return out


def integral(e):
    num, _ = sp.fraction(sp.together(e))
    return sp.expand(num)


def lane_basis():
    txt = (ROOT / "swarm" / "X86" / "first_exceptional_lex.txt").read_text()
    b = [l for l in txt.splitlines() if l.startswith("basis ")][0][6:]
    w = sp.Symbol("w")
    return [sp.expand(sp.sympify(p.replace("^", "**")).subs(w, WF)) for p in b.split(",")]


def proportional(e1, e2):
    """e1, e2 polynomials in wf, o, eta, chi with coefficients in Q[x]/(p): K-proportional?"""
    p1 = sp.Poly(e1, WF, O, ETA, CHI)
    p2 = sp.Poly(e2, WF, O, ETA, CHI)
    mons = set(p1.monoms()) | set(p2.monoms())
    d1, d2 = dict(zip(p1.monoms(), p1.coeffs())), dict(zip(p2.monoms(), p2.coeffs()))
    m0 = next(m for m in mons if sp.rem(d1.get(m, 0), PX, X) != 0)
    for m in mons:
        cr = sp.rem(sp.expand(d1.get(m, 0) * d2.get(m0, 0) - d2.get(m, 0) * d1.get(m0, 0)), PX, X)
        if cr != 0:
            return False
    return True


def main():
    args = sys.argv[1:]
    if args[0] == "--prop":
        a, b = read_eqs(args[1]), read_eqs(args[2])
        common = sorted(set(a) & set(b))
        for k in common:
            print("proportional", k, proportional(a[k], b[k]), flush=True)
        print("complete")
        return
    sets = {}
    for arg in args:
        name, spec = arg.split("=", 1)
        eqs = {}
        for part in spec.split("+"):
            f, _, pre = part.partition(":")
            eqs.update(read_eqs(f, pre))
        sets[name] = eqs
    lane = lane_basis()
    script = [singular.ring(0, VARS, "dp", name="R")]
    script.append(singular.ideal([integral(p) for p in lane], VARS, name="L"))
    script.append("ideal SL = std(L);")
    script.append(singular.emit("lane_dim", "dim(SL)"))
    script.append(singular.emit("lane_vdim", "vdim(SL)"))
    for nm, eqs in sets.items():
        polys = [integral(e) for e in eqs.values()] + [PX, ZI * (O - 4) - 1]
        script.append(singular.ideal(polys, VARS, name=f"I{nm}"))
        script.append(f"ideal S{nm} = std(I{nm});")
        script.append(singular.emit(f"{nm}_neq", f"size(I{nm})"))
        script.append(singular.emit(f"{nm}_dim", f"dim(S{nm})"))
        script.append(singular.emit(f"{nm}_vdim", f"vdim(S{nm})"))
        # lane basis in own ideal: own zero set inside lane's; own generators in lane ideal: lane zero set inside own
        script.append(singular.emit(f"{nm}_lane_in_own", f"size(reduce(L, S{nm}))"))
        script.append(singular.emit(f"{nm}_own_in_lane", f"size(reduce(I{nm}, SL))"))
    script.append('LIB "primdec.lib";')
    script.append(singular.emit("lane_radical_vdim", "vdim(std(radical(SL)))"))
    res = singular.run("\n".join(script), timeout=1200, max_rss_gb=0.8, cores="14-15")
    if not res.ok:
        print("Singular run failed:", res.reason, res.error_lines[:5], res.killed, res.raw_values, flush=True)
        sys.exit(3)
    for k, v in res.values.items():
        print(k, v, flush=True)
    print("complete")


if __name__ == "__main__":
    main()
