"""Fork L: solve the own angular equations on the second factor (from ang.py pickles); compare with the lane.

1. order 4 = order 5 at (2, 3) (stability); profile set P1 = P2 up to a constant factor per equation
   (the equations depend on the profiles only through o, eta, chi).
2. H2 (position-free up to a position factor): solve for o; compare with the lane's o(r) (second_params.txt);
   the "r is a complex scalar" step.
3. Substitute o(r); the other equations are affine in (eta, chi): rank over Q(r), unique solution, compare with the
   lane's eta(r), chi(r); every equation vanishes identically.
4. Exceptional r: own list (denominators, zeros of the o-coefficient, common rank drop), each factor named.
Usage: ang_solve.py
"""
import pickle
import itertools
import sympy as sp
from common import HERE

r, w, eta, chi, o = sp.symbols("r w eta chi o")


def load(tag):
    with open(HERE / f"ang_{tag}.pkl", "rb") as fh:
        d = pickle.load(fh)
    return {k: sp.sympify(v) for k, v in d.items()}


def lane_params():
    out = {}
    for line in (HERE.parents[1] / "second_params.txt").read_text().splitlines():
        k = line.split(" ", 1)[0]
        if k in ("omega", "eta", "chi"):
            out["o" if k == "omega" else k] = sp.sympify(line.split(" ", 1)[1])
    return out


def main():
    A = load("4_P1_2-3_3-5_1-4")
    B = load("4_P2_2-3_3-5_1-4")
    C = load("5_P1_2-3")
    for k, v in C.items():
        assert sp.cancel(v - A[k]) == 0, ("order 4 != order 5", k)
    print("1. order 5 equals order 4 at (2, 3): all", len(C), "equations", flush=True)
    for k in A:
        ratio = sp.cancel(B[k] / A[k])
        assert ratio.free_symbols == set(), ("P1/P2 ratio not constant", k, ratio)
    print("   P2 equals P1 up to a constant per equation: all", len(A), "equations (ratios",
          sorted({str(sp.cancel(B[k] / A[k])) for k in A}), ")", flush=True)
    L = lane_params()
    # 2. H2
    H2s = {k: v for k, v in A.items() if k[2] == "H2"}
    osol = None
    for k, v in H2s.items():
        num = sp.factor(sp.numer(sp.together(v.subs(w, 4 - o))))
        p = sp.Poly(sp.expand(num), o)
        assert p.degree() == 1
        sol = sp.cancel(-p.coeff_monomial(1) / p.coeff_monomial(o))
        osol = sol if osol is None else osol
        assert sp.cancel(sol - osol) == 0
        print("2. H2 at", k[:2], "=", sp.factor(num), flush=True)
    print("   own o(r) =", sp.factor(osol), flush=True)
    print("   equals lane o(r):", sp.cancel(osol - L["o"]) == 0, flush=True)
    num = sp.factor(sp.numer(sp.together(list(H2s.values())[0].subs(w, 4 - o))))
    pr = sp.Poly(sp.expand(num / r ** 2), r)
    lead, const = sp.factor(pr.LC()), sp.factor(pr.coeff_monomial(1))
    print("   H2/r^2 as a polynomial in r: degree", pr.degree(), "leading coefficient", lead, "constant term", const,
          "-> nonzero for every o (no common root):", sp.resultant(sp.Poly(lead, o), sp.Poly(const, o)) != 0
          if sp.Poly(lead, o).degree() > 0 and sp.Poly(const, o).degree() > 0 else "check", flush=True)
    ocoef = sp.factor(sp.Poly(sp.expand(num), o).coeff_monomial(o))
    onum = sp.factor(-sp.Poly(sp.expand(num), o).coeff_monomial(1))
    print("   o-coefficient of H2:", ocoef, "| o-free part:", onum, flush=True)
    for f, _ in sp.factor_list(ocoef)[1]:
        if f.free_symbols:
            rem = sp.rem(sp.Poly(onum, r), sp.Poly(f, r))
            print("   at", f, "= 0 the o-free part reduces to", rem.as_expr() if rem.degree() < 1 else "nonzero poly",
                  "-> H2 has no solution" if not rem.is_zero else "-> H2 is void", flush=True)
    # 3. linear system in eta, chi
    lin = []
    dens = set()
    for k, v in A.items():
        if k[2] == "H2":
            continue
        e = sp.together(v.subs(w, 4 - osol))
        nn, dd = sp.fraction(sp.cancel(e))
        for f, _ in sp.factor_list(dd)[1]:
            if f.free_symbols:
                dens.add((sp.expand(f), k[:2]))
        p = sp.Poly(sp.expand(nn), eta, chi)
        assert p.total_degree() <= 1, k
        lin.append((k, p.coeff_monomial(eta), p.coeff_monomial(chi), p.coeff_monomial(1)))
    print("3. denominators of the nonradial equations after o(r) (factor, position):",
          sorted({(str(f), pos) for f, pos in dens}), flush=True)
    # solve from the first independent pair
    sol = None
    g = None
    for (k1, a1, b1, c1), (k2, a2, b2, c2) in itertools.combinations(lin, 2):
        det = sp.expand(a1 * b2 - a2 * b1)
        if det == 0:
            continue
        g = det if g is None else sp.gcd(g, det)
        if sol is None:
            sol = (sp.cancel((-c1 * b2 + c2 * b1) / det), sp.cancel((-a1 * c2 + a2 * c1) / det))
    print("   own eta(r) equals lane:", sp.cancel(sol[0] - L["eta"]) == 0, "| own chi(r) equals lane:",
          sp.cancel(sol[1] - L["chi"]) == 0, flush=True)
    allzero = all(sp.expand(a * sol[0] + b * sol[1] + c) == 0 or sp.cancel(a * sol[0] + b * sol[1] + c) == 0
                  for (_, a, b, c) in lin)
    print("   every nonradial equation vanishes at the solution:", allzero, flush=True)
    print("   gcd of all 2x2 (eta, chi) minors (rank drop):", sp.factor(g), flush=True)
    # the lane parametrization in every own equation
    lane_ok = all(sp.cancel(v.subs(w, 4 - L["o"]).subs({eta: L["eta"], chi: L["chi"]})) == 0 for v in A.values())
    print("   lane (o, eta, chi)(r) annihilates all own equations identically in r:", lane_ok, flush=True)
    with open(HERE / "ang_solve.pkl", "wb") as fh:
        pickle.dump({"lin": [(k, str(a), str(b), str(c)) for k, a, b, c in lin], "o": str(osol),
                     "rank_gcd": str(g)}, fh)
    print("complete")


if __name__ == "__main__":
    main()
