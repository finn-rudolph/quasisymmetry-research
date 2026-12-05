"""Referee's own check of X84 algebraic_centre.md, the limit s = infinity over generic finite t.

Rows from eng.py (own dictionary), converted to s,y jets (own_spin.to_sy).
(a) C3's s-degree structure when D s ~ A s^dd with dd > 2 (the speed bound).
(b) Top forms in s: residues S_k = D^k s / s^(k+1), Y_k = D^k y / s^(k+1); a top form must be t^i0 P(S, Y).
(c) Limit field over Q(r,u,v,z) (sympy rational function field): delta r = v - r u, delta v = z - 2 u v,
    S_{k+1} = (delta + (k+1) u) S_k, Y_{k+1} = (delta + (k+1) u) Y_k, S_0 = 1, S_1 = u, Y_0 = r, Y_1 = v, Y_2 = z;
    delta u from C3 (via S_2), delta z from W11 (via Y_3).
(d) Constant ratio (v = r u, Y_k = r S_k).  (e) The conic (1) in all other rows.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sympy as sp
from sympy import QQ
from sympy.polys.fields import field
import own_spin as osp

SY, SN, IS = osp.SY, osp.SN, osp.IS
JM = osp.eng.JM


def jets_of(e):
    return [e[IS[f"s{k}"]] for k in range(JM)], [e[IS[f"y{k}"]] for k in range(JM)]


def part_a():
    dd = sp.Symbol("dd", positive=True)
    f, A = sp.symbols("f A")
    # degrees: c0,d0 -> 1, c1,d1 -> dd, c2,d2 -> 2 dd - 1 (C3 has jets <= 2); coefficients of the leading terms
    lead = {0: (1, lambda sgn: (1 + sgn * f) / 2), 1: (dd, lambda sgn: (1 + sgn * f) * A / 2),
            2: (2 * dd - 1, lambda sgn: (1 + sgn * f) * dd * A**2 / 2)}
    C3 = osp.eng.rows()["C3"][0]
    eng = osp.eng
    top = []
    others = []
    for e, c in C3.terms():
        deg = 0
        coef = sp.Rational(int(c.p), int(c.q))
        for k in range(3):
            for name, sgn in (("c", 1), ("d", -1)):
                m = e[eng.IX[f"{name}{k}"]]
                deg += m * lead[k][0]
                coef *= lead[k][1](sgn)**m
        for k in range(3, JM):
            assert e[eng.IX[f"c{k}"]] == 0 and e[eng.IX[f"d{k}"]] == 0
        mon = sp.Integer(1)
        for v in ("t", "x", "b") + tuple(eng.PROF):
            mon *= sp.Symbol(v)**e[eng.IX[v]]
        if sp.expand(deg - 2 * dd) == 0:
            top.append(coef * mon)
        else:
            others.append(sp.expand(deg))
    lead2 = sp.factor(sum(top))
    print("(a) C3 terms of s-degree 2*dd, leading coefficient:", lead2)
    # every other degree is < 2 dd for dd > 2
    bad = [d for d in set(others) if not all((2 * dd - d).subs(dd, val) > 0 for val in (sp.Rational(201, 100), 3, 10, 1000))]
    slopes = sorted(set(others), key=str)
    print("    other degrees:", slopes, " all < 2dd for dd>2:", not bad and all(sp.Poly(d, dd).degree() <= 1 and sp.Poly(d, dd).coeff_monomial(dd) <= 1 for d in slopes))


def top_forms():
    out = {}
    for key in SY:
        best = None
        terms = []
        for e, c in SY[key].terms():
            s, y = jets_of(e)
            h = sum((k + 1) * (s[k] + y[k]) for k in range(JM))
            terms.append((h, e, c))
        hmax = max(h for h, e, c in terms)
        tops = [(e, c) for h, e, c in terms if h == hmax]
        coeffs = set()
        for e, c in tops:
            rest = tuple(v for i, v in enumerate(e) if SN[i][0] not in "sy" or not SN[i][1:].isdigit())
            coeffs.add(rest)
        out[key] = (hmax, tops, coeffs)
    return out


def main():
    part_a()
    tf = top_forms()
    for key, (hmax, tops, coeffs) in tf.items():
        print("(b)", key, "h_max", hmax, "distinct non-jet factors in the top form:",
              [{SN[i]: v for i, v in enumerate(cf) if v} for cf in coeffs])
    F, r, u, v, z, du, dz = field("r,u,v,z,du,dz", QQ)
    # placeholders du, dz for delta u, delta z, eliminated below
    gens = {"r": r, "u": u, "v": v, "z": z}

    def delta(fn, dut, dzt):
        # derivative of a rational function in r,u,v,z
        num = fn.numer
        return None

    # work with sympy expressions for differentiation, then convert
    R_, U_, V_, Z_ = sp.symbols("r u v z")

    def make_delta(du_e, dz_e):
        def d(expr):
            return sp.together(sp.diff(expr, R_) * (V_ - R_ * U_) + sp.diff(expr, U_) * du_e
                               + sp.diff(expr, V_) * (Z_ - 2 * U_ * V_) + sp.diff(expr, Z_) * dz_e)
        return d

    def topform(key, S, Y):
        hmax, tops, coeffs = tf[key]
        tot = 0
        for e, c in tops:
            s, y = jets_of(e)
            term = sp.Rational(int(c.p), int(c.q))
            for k in range(JM):
                if s[k]:
                    term *= S[k]**s[k]
                if y[k]:
                    term *= Y[k]**y[k]
            tot += term
        return tot

    DU, DZ, S2s, S3s, Y3s = sp.symbols("DU DZ S2s S3s Y3s")
    # C3: S_2 symbolic
    c3 = sp.expand(topform("C3", [1, U_, S2s], [R_, V_, Z_]))
    a2 = sp.diff(c3, S2s)
    S2 = sp.factor(sp.solve(c3, S2s)[0])
    print("(c) C3 top form:", sp.factor(c3), " -> S_2 =", S2)
    du_e = sp.factor(S2 - 2 * U_**2)
    print("    delta u =", du_e)
    d1 = make_delta(du_e, DZ)
    S3 = sp.together(d1(S2) + 3 * U_ * S2)
    Y3 = DZ + 3 * U_ * Z_
    w11 = sp.together(topform("W11", [1, U_, S2, S3], [R_, V_, Z_, Y3]))
    num = sp.numer(w11)
    cz = sp.factor(sp.diff(sp.expand(num), DZ))
    print("    W11 numerator coefficient of delta z:", cz, " (denominator", sp.factor(sp.denom(w11)), ")")
    dz_e = sp.factor(sp.solve(sp.expand(num), DZ)[0])
    print("    delta z =", dz_e)
    d = make_delta(du_e, dz_e)
    S = [sp.Integer(1), U_, S2]
    Y = [R_, V_, Z_]
    for k in range(2, 6):
        S.append(sp.together(d(S[k]) + (k + 1) * U_ * S[k]))
    for k in range(2, 6):
        Y.append(sp.together(d(Y[k]) + (k + 1) * U_ * Y[k]))
    # check the field: C3 and W11 vanish
    print("    C3, W11 vanish in the field:", sp.simplify(topform("C3", S, Y)) == 0, sp.simplify(topform("W11", S, Y)) == 0)
    rest = [k for k in SY if k not in ("C3", "W11", "trace")]
    lim = {k: sp.factor(sp.together(topform(k, S, Y))) for k in rest}
    # (d) constant ratio: r constant => v = r u; then Y_k = r S_k
    sub = {V_: R_ * U_}
    Zc = sp.together((S2 * R_).subs(sub))
    # consistency: z = Y_2 = r S_2 must solve itself (S2 depends on z)
    zc = sp.solve(sp.Eq(Z_, (R_ * S2).subs(sub)), Z_)
    print("(d) constant ratio: z =", zc)
    zc = zc[0]
    duc = sp.factor(du_e.subs(sub).subs(Z_, zc))
    print("    delta u =", duc)
    for k in ("W31", "H30", "W30", "H40"):
        val = sp.factor(lim[k].subs(sub).subs(Z_, zc))
        print("   ", k, "at constant ratio:", val)
    for uu in (0, sp.Rational(-2, 3)):
        print("    at u =", uu, ":", {k: sp.factor(lim[k].subs(sub).subs(Z_, zc).subs(U_, uu)) for k in ("W31", "H30")})
    # (e) the conic
    conic_sub = {U_: R_ * V_, Z_: (4 * R_**2 + 2) * V_ - 2 * R_ * (R_**2 + 1)}
    conic = V_**2 - 4 * R_ * V_ + 2 * (R_**2 + 1)
    for k in rest:
        val = sp.together(lim[k].subs(conic_sub))
        rem = sp.rem(sp.expand(sp.numer(val)), conic, V_)
        print("(e)", k, "vanishes on the conic:", sp.expand(rem) == 0)
    import pickle
    (Path(__file__).resolve().parent / "scratch" / "limits.pkl").write_bytes(pickle.dumps({k: str(v) for k, v in lim.items()}))
    print("complete")


if __name__ == "__main__":
    main()
