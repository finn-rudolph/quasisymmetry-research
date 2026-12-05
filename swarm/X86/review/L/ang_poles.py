"""Fork L: the exceptional rates of the own angular system on the second factor (after ang_solve.py).

For each factor f of the rank-drop / pole set that is not a guard: the ideal of all own equations (19: H2 and six
nonradial rows at three positions; numerators, w = 4 - o; o, eta, chi free) plus f(r), with the guard
r (r+1) (3r+1) (4r+1) (7r^2+4r+1) (r^2+4r+1) (o-4) and every equation denominator inverted by a new variable,
in Singular over Q (qslib.singular.run, fail closed). Also a direct linear-algebra check mod f.
Usage: ang_poles.py
"""
import pickle
import sympy as sp
from common import HERE
import sys
sys.path.insert(0, str(HERE.parents[3]))
from qslib import singular  # noqa: E402

r, w, eta, chi, o, zi = sp.symbols("r w eta chi o zi")


def main():
    with open(HERE / "ang_4_P1_2-3_3-5_1-4.pkl", "rb") as fh:
        A = {k: sp.sympify(v) for k, v in pickle.load(fh).items()}
    eqs, dens = [], 1
    for k, v in A.items():
        nn, dd = sp.fraction(sp.cancel(sp.together(v.subs(w, 4 - o))))
        eqs.append(sp.expand(nn))
        for f, _ in sp.factor_list(dd)[1]:
            if f.free_symbols:
                dens = sp.lcm(dens, f)
    guard = sp.expand(r * (r + 1) * (3 * r + 1) * (4 * r + 1) * (7 * r ** 2 + 4 * r + 1) * (r ** 2 + 4 * r + 1) * (o - 4))
    print("equation denominators (lcm):", sp.factor(dens), flush=True)
    fs = [39 * r ** 2 + 356 * r + 89, 13 * r ** 4 + 32 * r ** 3 + 24 * r ** 2 + 8 * r + 1]
    osol = (39085 * r ** 8 + 141848 * r ** 7 + 227846 * r ** 6 + 192064 * r ** 5 + 728 * r ** 4 - 65224 * r ** 3
            - 29702 * r ** 2 - 5200 * r - 325) / (16 * (7 * r ** 2 + 4 * r + 1) ** 2 * (13 * r ** 4 + 32 * r ** 3 + 24 * r ** 2 + 8 * r + 1))
    for f in fs:
        print("factor", f, "coprime to the guard and denominators:",
              sp.gcd(sp.Poly(f, r), sp.Poly(sp.expand(guard.subs(o, 0) * dens), r)).degree() == 0, flush=True)
        # Singular: own equations + f + zi * guard * dens - 1
        sat = sp.expand(zi * guard * dens - 1)
        vars_ = ["chi", "eta", "o", "zi", "r"]
        polys = [sp.Poly(e, *sp.symbols(vars_)) for e in eqs + [sp.expand(f), sat]]
        script = singular.ring(0, vars_, "dp", name="R") + "\n" + singular.ideal(polys, vars_) + "\n"
        script += "option(redSB); ideal G = std(I);\n" + singular.emit("size", "size(G)") + singular.emit("G1", "G[1]")
        run = singular.run(script, timeout=600)
        print("   Singular ok:", run.ok, "| std size", run.values.get("size"), "| G[1] =", run.values.get("G1"), flush=True)
        # direct linear algebra mod f (o from H2 where its o-coefficient is a unit mod f)
        F = sp.Poly(f, r)
        ocoef_unit = sp.gcd(F, sp.Poly(sp.denom(sp.cancel(osol)), r)).degree() == 0
        if ocoef_unit:
            rows = []
            for k, v in A.items():
                if k[2] == "H2":
                    continue
                nn, dd = sp.fraction(sp.cancel(sp.together(v.subs(w, 4 - osol))))
                p = sp.Poly(sp.expand(nn), eta, chi)
                rows.append([sp.rem(sp.Poly(p.coeff_monomial(m), r), F).as_expr() for m in (eta, chi, 1)])
            # rank over Q[r]/(f): compute via resultant-free elimination in the field
            K = sp.QQ.algebraic_field(sp.CRootOf(f, 0))
            M = sp.Matrix(rows).subs(r, sp.CRootOf(f, 0))
            Mr = sp.Matrix([[sp.nsimplify(0) for _ in range(3)]])
            # exact rank via sympy over the algebraic field
            from sympy.polys.matrices import DomainMatrix
            dm = DomainMatrix([[K.from_sympy(x) for x in row] for row in M.tolist()], (len(rows), 3), K)
            dm2 = DomainMatrix([[K.from_sympy(x) for x in row[:2]] for row in M.tolist()], (len(rows), 2), K)
            print("   mod f, with o = o(r): rank of (eta, chi) columns", dm2.rank(), "| augmented rank", dm.rank(),
                  "-> inconsistent" if dm.rank() > dm2.rank() else "-> consistent", flush=True)
        else:
            print("   o-coefficient of H2 vanishes mod f; H2 alone decides (ang_solve.txt)", flush=True)
    print("complete")


if __name__ == "__main__":
    main()
