"""Referee's own check of the stationary-affine conic (X84 stationary_split.md). No lane code.

Fixed valuation t = q^N, x = X q^(-M), D = q^(-K) E (m = M/N, p = K/N; p > 1, p - m > 1/2 unforced).
Units c, d, V = q^K Dd, X; small P = q^K Dc (weight wP), z = q^(2K) D^2 c (weight wz), q (weight 1).
C3 gives q^(2K) D^2 d, W11 gives q^(3K) D^3 c (pivots checked). W31 gives z = Z(q, P) (unit pivot);
H30 on that graph gives the transverse rate P: the Newton polygon of R(q, P) = H30(q, P, Z(q, P)) is printed, each
simple root is lifted, and the tangency defects of the graph,
  T_P = E(P(q)) - (K lam P + Z)   and   T_z = E(Z(q, P(q))) - (field of z),
are computed with the precision through which they are determined.
Usage: own_conic.py N M K order wP wz profile   (profile: fixed = lane's hF=-1, b=1, others 0; general; sample)
"""
import sys
import time
from fractions import Fraction
from flint import fmpq
from own_lib import TR, Chart, ROWNAMES, solve_linear, PROFILES


def build(N, M, K, order, wP, wz, profile, reflect=False):
    """reflect: the stationary position is d (the internal c is fed to the rows as d and vice versa)"""
    params = ["Y", "Y3", "w"]
    units = ["c", "d", "V", "X"] + (["w4"] if profile in ("general", "Kzero") else []) + ["S1", "S2"]
    if profile in ("general", "Kzero"):
        params = [p for p in PROFILES if p != "omF"] + ["Y", "Y3", "w"]
    r = TR(units, {"q": 1, "P": wP, "z": wz}, params, order)
    g = r.g
    q, c, d, V, X, P, z = (g[s] for s in ("q", "c", "d", "V", "X", "P", "z"))
    if profile in ("general", "Kzero"):  # omF = 4 + w4, w4 a unit (omega_F != 4)
        prof = {p: g[p] for p in PROFILES if p != "omF"}
        prof["omF"] = r.red(4 + g["w4"])
        if profile == "Kzero":  # K = 2 lFG + omF omG = 0
            prof["lFG"] = r.red(-(4 + g["w4"]) * g["omG"] / 2)
    elif profile == "fixed":
        prof = {p: r.zero for p in PROFILES}
        prof["hF"] = -r.one
        prof["b"] = r.one
    elif profile == "omF4":  # omega_F = 4 (F = 0), other profiles a rational sample
        vals = dict(b=fmpq(3, 7), hF=fmpq(-2), hFF=fmpq(5, 3), hFFF=fmpq(-1, 2), hFFFF=fmpq(2, 5), omF=fmpq(4),
                    omG=fmpq(1, 3), lFF=fmpq(-3, 4), lFG=fmpq(7, 5), lGG=fmpq(2, 9), mFFF=fmpq(1, 6),
                    mFFG=fmpq(-5, 7), mFGG=fmpq(3, 8), mGGG=fmpq(-4, 3))
        prof = {k: r.ctx.constant(v) for k, v in vals.items()}
    else:
        vals = dict(b=fmpq(3, 7), hF=fmpq(-2), hFF=fmpq(5, 3), hFFF=fmpq(-1, 2), hFFFF=fmpq(2, 5), omF=fmpq(1, 2),
                    omG=fmpq(1, 3), lFF=fmpq(-3, 4), lFG=fmpq(7, 5), lGG=fmpq(2, 9), mFFF=fmpq(1, 6),
                    mFFG=fmpq(-5, 7), mFGG=fmpq(3, 8), mGGG=fmpq(-4, 3))
        prof = {k: r.ctx.constant(v) for k, v in vals.items()}
    ch = Chart(r, N, M, K, prof)
    assert K > M
    lam = r.red(fmpq(2, N) * (q**K * (c + d) - q**(K - M) * X))
    b, hF = prof["b"], prof["hF"]
    sgn = -1 if reflect else 1  # actual c - d
    EX = r.red(M * lam * X + q**(M + K) * hF - q**(K - M) * X**2 + 2 * b * q**(M + K + N) * sgn * (c - d)
               - b**2 * q**(M + K + 2 * N))
    ch.put("q", q * lam)
    ch.put("c", P)
    ch.put("d", V)
    ch.put("X", EX)
    ch.put("P", K * lam * P + z)
    ch.put("V", K * lam * V + g["Y"])
    ch.put("z", 2 * K * lam * z + g["Y3"])
    ch.build_jets(*((d, c) if reflect else (c, d)), lam, kmax=3)
    Y0, a0 = solve_linear(r, ch.row("C3"), "Y")
    print("C3 pivot on q^(2K) D^2 d:", a0, flush=True)
    ch.put("V", r.subs(ch.field["V"], {"Y": Y0}))
    ch.build_jets(*((d, c) if reflect else (c, d)), lam, kmax=3)
    Y3, a3 = solve_linear(r, ch.row("W11"), "Y3")
    print("W11 pivot on q^(3K) D^3 c:", a3, flush=True)
    ch.put("z", r.subs(ch.field["z"], {"Y3": Y3}))
    ch.build_jets(*((d, c) if reflect else (c, d)), lam, kmax=6)
    assert ch.row("C3") == 0 and ch.row("W11") == 0
    return r, ch, lam


def newton_polygon(r, R):
    """points (deg_P, deg_q) of R(q, P) with their coefficient polynomials in the units"""
    pts = {}
    iq, iP = r.names.index("q"), r.names.index("P")
    for e, cf in R.terms():
        key = (int(e[iP]), int(e[iq]))
        m = tuple(0 if k in (iq, iP) else x for k, x in enumerate(e))
        pts.setdefault(key, {})[m] = cf
    return {k: r.ctx.from_dict(v) for k, v in pts.items()}


def lower_hull(points):
    pts = sorted(points)
    hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1) <= 0:
                hull.pop()
            else:
                break
        hull.append(p)
    # keep the part with decreasing then... we need the lower-left boundary relevant for small P: all of it
    return hull


def main():
    N, M, K, order, wP, wz = (int(a) for a in sys.argv[1:7])
    profile = sys.argv[7] if len(sys.argv) > 7 else "fixed"
    reflect = len(sys.argv) > 8 and sys.argv[8] == "reflect"
    REFLECT[0] = reflect
    t0 = time.time()
    r, ch, lam = build(N, M, K, order, wP, wz, profile, reflect)
    print("orientation:", "stationary d (reflected; internal c is the actual d)" if reflect else "stationary c",
          flush=True)
    g = r.g
    q, P, z, w = g["q"], g["P"], g["z"], g["w"]
    print(f"chart N={N} M={M} K={K}: m={Fraction(M, N)}, p={Fraction(K, N)}, p-m={Fraction(K - M, N)}, order {order},"
          f" weights P {wP} z {wz}, profile {profile}", flush=True)
    vals = {"F": Fraction(2 * (K - M) - N, N), "A": Fraction(K - M, N), "L": Fraction(K - N, N)}
    print("valuations (v(t)=1): F", vals["F"], " A", vals["A"], " L", vals["L"], " q", Fraction(1, N), flush=True)
    # the pure conic at q = 0 (identity for arbitrary P): every row at q = 0 with z = P^2/c
    rows = {k: ch.row(k) for k in ROWNAMES if k not in ("C3", "W11")}
    at0 = {"q": r.zero, "z": r.red(P**2 * g["ic"])}
    print("rows at q = 0, z = P^2/c (pure conic):", {k: r.subs(f, at0) == 0 for k, f in rows.items()}, flush=True)
    # W31 normal graph z = Z(q, P)
    f = rows["W31"]
    piv = r.part(r.subs(f.derivative("z"), {"q": r.zero, "P": r.zero, "z": r.zero}), 0)
    print("W31 pivot on z:", piv, flush=True)
    ipiv = r.inv_monomial(piv)
    Z = r.zero
    for _ in range(order + 2):
        res = r.subs(f, {"z": Z})
        if res == 0:
            break
        wlow, lo = r.low(res)
        Z = r.red(Z - lo * ipiv)
    assert r.subs(f, {"z": Z}) == 0
    print("Z(0, P) - P^2/c:", r.red(r.subs(Z, {"q": r.zero}) - P**2 * g["ic"]), flush=True)
    R = r.subs(rows["H30"], {"z": Z})
    pts = newton_polygon(r, R)
    hull = lower_hull(list(pts))
    print("Newton polygon of R(q, P) (deg P, deg q), lower hull:", hull, flush=True)
    for k in hull:
        print("   ", k, pts[k].factor() if len(pts[k]) < 20 else f"{len(pts[k])} terms", flush=True)
    # edges: for each edge with slope s = -dq/dP, edge polynomial in rho for P = rho q^s
    results = []
    for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
        if x2 == x1:
            continue
        s = Fraction(y1 - y2, x2 - x1)
        if s <= 0:
            continue
        print(f"edge {(x1, y1)}-{(x2, y2)}: P ~ rho q^{s}", flush=True)
        if s.denominator != 1:
            print("   fractional slope: rerun with a finer q", flush=True)
            continue
        s = int(s)
        edge = r.zero
        for (a, bq), cf in pts.items():
            if Fraction(bq) + s * a == y1 + s * x1:
                edge += cf * w**a
        edge = r.red(edge)
        print("   edge polynomial in w = rho:", edge.factor(), flush=True)
        results.append((s, edge, x1, y1))
    print("time", round(time.time() - t0, 1), "s", flush=True)
    return r, ch, lam, R, Z, results


def lift_and_test(r, ch, lam, R, Z, s, root, order):
    """lift the simple root P = root q^s + ... of R and test tangency"""
    g = r.g
    q, P = g["q"], g["P"]
    K = ch.K
    pp = r.red(root * q**s)
    # derivative of R along the branch: leading part
    RP = r.subs(R.derivative("P"), {"P": pp})
    e, lead = r.low(RP)
    lead = r.coeff(lead, "q", e)
    if len(lead) == 1:
        ilead = r.inv_monomial(lead)
    else:  # S2 stands for the non-monomial unit `lead`
        ch.put("S2", ch.E(lead))
        ilead = g["iS2"]
        out_S2 = lead
    h0 = e + s  # q-order of R on the edge
    for j in range(h0 + 1, order + 1):
        res = r.subs(R, {"P": pp})
        pp = r.red(pp - r.coeff(res, "q", j) * q**(j - e) * ilead)
    # precision: R known through weight `order`; P_k fixed by R at q^(k+e): P known modulo q^(order - e + 1)
    known = order - e + 1
    zz = r.subs(Z, {"P": pp})
    field = {k: r.subs(v, {"P": pp, "z": zz}) for k, v in ch.field.items() if k not in ("P", "z")}

    def Er(f):
        out = r.zero
        for k, v in field.items():
            if v != 0:
                df = f.derivative(k)
                if df != 0:
                    out += r.red(df * v)
        return r.red(out)
    TP = r.red(Er(pp) - (K * r.subs(lam, {}) * pp + zz))
    if ROWCHECK and len(lead) == 1 and "S1" not in str(pp):
        # all rows with the jets of the restricted field (P, z replaced by the graph; c1 = P(q), c2 from E P(q))
        saved = dict(ch.field)
        ch.field = dict(field)
        ch.build_jets(*((g["d"], g["c"]) if REFLECT[0] else (g["c"], g["d"])), lam, kmax=6)
        first = {}
        for k in ROWNAMES:
            f = ch.row(k)
            first[k] = next((j for j in range(order + 1) if r.coeff(f, "q", j) != 0), None)
        print("   rows on the graph, first nonzero q-order (symbolic):", first, flush=True)
        ch.field = saved
    Tz = r.red(Er(zz) - r.subs(ch.field["z"], {"P": pp, "z": zz}))
    out = {"P": [r.coeff(pp, "q", k) for k in range(known)], "known": known, "e": e, "lead": lead}
    pt = point(r)
    if len(lead) != 1:
        pt["S2"] = numeric(r, lead, pt)
        pt["iS2"] = 1 / pt["S2"]
    resid = r.subs(R, {"P": pp})
    out["R_check"] = [k for k in range(order + 1) if numeric(r, r.coeff(resid, "q", k), pt) != 0]
    for name, T in (("T_P", TP), ("T_z", Tz)):
        first = None
        for k in range(order + 1):
            cf = r.coeff(T, "q", k)
            if cf != 0 and numeric(r, cf, pt) != 0:
                first = (k, cf)
                break
        out[name] = first
    return out


POINT = {}
ROWCHECK = True
REFLECT = [False]


def point(r):
    """a fixed random rational point for the units and profiles; S1, iS1 follow from a1 when set"""
    import random
    rnd = random.Random(20261205)
    pt = {}
    for n in r.names:
        if n in ("q", "P", "z", "w", "Y", "Y3", "S1", "iS1", "S2", "iS2") or n.startswith("i") and n[1:] in r.units:
            continue
        pt[n] = fmpq(rnd.randint(1, 97), rnd.randint(1, 97)) * (1 if rnd.random() < 0.5 else -1)
    for u in r.units:
        if u in pt:
            pt["i" + u] = 1 / pt[u]
    if "a1" in POINT:
        pt["S1"] = numeric(r, POINT["a1"], pt)
        pt["iS1"] = 1 / pt["S1"]
    return pt


def numeric(r, f, pt):
    if f == 0:
        return fmpq(0)
    g = f.subs({n: v for n, v in pt.items() if n in r.names})
    terms = list(g.terms())
    assert all(sum(e) == 0 for e, c in terms), ("unevaluated variables", g)
    return terms[0][1] if terms else fmpq(0)


if __name__ == "__main__":
    r, ch, lam, R, Z, results = main()
    order = r.order
    g = r.g
    for s, edge, x1, y1 in results:
        # simple roots that are monomials or zero: try w = 0 and the roots of linear factors in w
        fac = edge.factor()
        roots = []
        for fct, mult in fac[1]:
            dw = fct.degree("w") if hasattr(fct, "degree") else None
            iw = r.names.index("w")
            degs = [int(e[iw]) for e, c in fct.terms()]
            if max(degs) == 1:
                a1 = r.coeff(fct, "w", 1)
                a0 = r.coeff(fct, "w", 0)
                if len(a1) == 1:
                    roots.append((r.red(-a0 * r.inv_monomial(a1)), mult, None))
                else:  # S1 stands for the non-monomial unit a1
                    roots.append((r.red(-a0 * g["iS1"]), mult, a1))
            elif max(degs) > 1 and any(int(e[r.names.index("w")]) == 0 for e, c in fct.terms()):
                print(f"slope {s}: edge factor of degree {max(degs)} in w (roots algebraic, not lifted):",
                      fct if len(fct) < 30 else f"{len(fct)} terms", flush=True)
        for root, mult, a1 in roots:
            if a1 is not None:
                ch.put("S1", ch.E(a1))
                POINT["a1"] = a1
                print(f"   S1 := {a1}", flush=True)
            print(f"slope {s}, root w = {root}, multiplicity {mult}", flush=True)
            if root == 0:
                continue  # the zero root is the next edge
            if mult != 1:
                print("   multiple root: not lifted", flush=True)
                continue
            out = lift_and_test(r, ch, lam, R, Z, s, root, order)
            print("   P known modulo q^%d; R_P leading order q^%d, coefficient %s" % (out["known"], out["e"], out["lead"]),
                  flush=True)
            print("   R on the lifted branch: numerically nonzero q-orders", out["R_check"], flush=True)
            print("   P coefficients:", [str(x) for x in out["P"]], flush=True)
            for name in ("T_P", "T_z"):
                v = out[name]
                if v is None:
                    print(f"   {name}: zero through q^{order}", flush=True)
                else:
                    tag = "DETERMINED" if v[0] < out["known"] else "not determined (needs P beyond the precision)"
                    print(f"   {name}: first q-order {v[0]} (numerically nonzero) [{tag}]:",
                          v[1].factor() if len(v[1]) < 30 else f"{len(v[1])} terms", flush=True)
    print("complete", flush=True)
