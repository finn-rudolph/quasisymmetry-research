"""Referee's own check of X84 maximal.md (m = p = 1 at a generic position prime).

Rows from eng.py (own dictionary), in c,d jets, with omF = 4, lFG = -2 omG substituted first.
Residues: r = t x, E = D/x, D^j c / x^j -> falling factorial (E)_j c. A monomial t^i x^a (jets of total order J)
has t-weight i - a - J; the leading form is the part of minimal weight, written with r^(a+J).
Comparison with the table: jets as C_k = E^k c, D_k = E^k d; bilinear symbols in a (on c), b (on d) with
w = a + b, P = a b; single-position symbols act on R s (R y for W11) with E R = 3 R.
Then the algebra of the proof: the Euler combination, the mode solution, the T coefficients, the trace pieces.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sympy as sp
import eng

rows = eng.rows()
r, w, Pp, a, b, R = sp.symbols("r w P a b R")
NJ = 7
C = sp.symbols(f"C0:{NJ+1}")
Dd = sp.symbols(f"D0:{NJ+1}")
prof = {p: sp.Symbol(p) for p in eng.PROF}
beta = sp.Symbol("beta")


def falling(j, X):
    # (E)_j applied to c: sum_k s(j,k) E^k c, s Stirling of the first kind (signed)
    poly = sp.Poly(sp.ff(sp.Symbol("E"), j), sp.Symbol("E"))
    return sum(int(cf) * X[k] for (k,), cf in poly.terms())


def leading(name):
    p = rows[name][0]
    terms = []
    for ex, c in p.terms():
        d = {v: ex[i] for i, v in enumerate(eng.NAMES) if ex[i]}
        terms.append((d, sp.Rational(int(c.p), int(c.q))))
    # substitute profiles: omF = 4, lFG = -2 omG, collect as sympy expression in t, x, jets
    expr = 0
    syms = {v: sp.Symbol(v) for v in eng.NAMES}
    for d, c in terms:
        m = c
        for v, e in d.items():
            m *= syms[v]**e
        expr += m
    expr = sp.expand(expr.subs({syms["omF"]: 4, syms["lFG"]: -2 * syms["omG"]}))
    poly = sp.Poly(expr, *[syms[v] for v in eng.NAMES])
    best = None
    out = {}
    for mon, c in poly.terms():
        d = dict(zip(eng.NAMES, mon))
        J = sum(k * (d[f"c{k}"] + d[f"d{k}"]) for k in range(eng.JM))
        wt = d["t"] - d["x"] - J
        out.setdefault(wt, []).append((d, c))
    w0 = min(out)
    form = 0
    for d, c in out[w0]:
        m = c * r**(d["x"] + sum(k * (d[f"c{k}"] + d[f"d{k}"]) for k in range(eng.JM))) * beta**d["b"]
        for p in eng.PROF:
            m *= prof[p]**d[p]
        for k in range(eng.JM):
            if d[f"c{k}"]:
                m *= falling(k, C)**d[f"c{k}"]
            if d[f"d{k}"]:
                m *= falling(k, Dd)**d[f"d{k}"]
        form += m
    return w0, sp.expand(form)


def bilinear(sym):
    """symmetric or general polynomial in a,b (or w,P) acting on c (x) d -> sum C_alpha D_beta"""
    e = sp.expand(sym.subs({w: a + b, Pp: a * b}))
    pol = sp.Poly(e, a, b)
    return sum(cf * C[i] * Dd[j] for (i, j), cf in pol.terms())


def single(sym, which):
    """polynomial in w acting on R*z, z = s (which='s') or y; E(R z) = R (E + 3) z; result divided by R"""
    pol = sp.Poly(sp.expand(sym.subs(w, sp.Symbol("E") + 3)), sp.Symbol("E"))
    sgn = 1 if which == "s" else -1
    return sum(cf * (C[k] + sgn * Dd[k]) for (k,), cf in pol.terms())


def table():
    H = prof["hF"] * prof["omG"]
    K = prof["hF"] * (prof["lGG"] + prof["omG"]**2) + prof["lFF"] + 4
    Rr = 1 / r
    T = {}
    T["C3"] = (bilinear(4 * w * (2 * w - 1)) + Rr * single(-w, "s") - 2 * H * Rr, 2)
    T["H30"] = (bilinear(-8 * (w - 3) * (2 * w - 7) * (w**2 - 2 * w - 2 * Pp) / 3)
                + Rr * single(2 * (w - 3) * (w**2 - 10 * w + 22) / 3, "s") - 4 * K * Rr**2, 4)
    T["W31"] = (bilinear(4 * (w - 5) * (2 * w - 13) * (w**3 - 5 * w**2 + 6 * w + (14 - 4 * w) * Pp)), 5)
    T["W31"] = (T["W31"][0] + Rr * single(-(w - 8) * (w - 6) * (w - 5) * (w - 3), "s"), 5)
    T["W11"] = (bilinear(8 * (w - 2) * (2 * w - 7) * (a - b)) + Rr * single(-2 * (w - 5) * (w - 3), "y")
                + 4 * beta * (prof["lGG"] + prof["omG"]**2) * Rr, 3)
    return T


def main():
    T = table()
    for name in ("C3", "H30", "W31", "W11"):
        w0, form = leading(name)
        pred, pw = T[name]
        pred = sp.expand(pred * r**pw)
        # ratio
        ratio = sp.cancel(form / pred) if pred != 0 else None
        print(name, "min t-weight", w0, "| own leading form / table * r^%d:" % pw, ratio)
    # ----- algebra of the proof -----
    E = sp.Symbol("E")
    f = 4 * w**3 - 45 * w**2 + 132 * w - 71
    pC = 2 * (w - 5) * (w - 4) * (w - 3) * (w - 2) * (2 * w - 13)
    pH = 3 * (w - 5) * (2 * w - 13) * (2 * w - 1)
    pW = 2 * (w - 3) * (2 * w - 1)
    BC, BH, BW = 4 * w * (2 * w - 1), -8 * (w - 3) * (2 * w - 7) * (w**2 - 2 * w - 2 * Pp) / 3, \
        4 * (w - 5) * (2 * w - 13) * (w**3 - 5 * w**2 + 6 * w + (14 - 4 * w) * Pp)
    SC, SH, SW = -w, 2 * (w - 3) * (w**2 - 10 * w + 22) / 3, -(w - 8) * (w - 6) * (w - 5) * (w - 3)
    print("bilinear cancels:", sp.expand(pC * BC + pH * BH + pW * BW) == 0)
    print("single part:", sp.factor(pC * SC + pH * SH + pW * SW), " = -4(w-5)(w-3)f:",
          sp.expand(pC * SC + pH * SH + pW * SW + 4 * (w - 5) * (w - 3) * f) == 0)
    print("profile: pC(3) * (-2H) =", pC.subs(w, 3), "; pH(6) * (-4K) =", -4 * pH.subs(w, 6), "K")
    print("f irreducible over Q:", sp.Poly(f, w).is_irreducible, " f(3), f(5), f(6):", f.subs(w, 3), f.subs(w, 5), f.subs(w, 6))
    lam = sp.Symbol("lam")
    tr = 8 * (lam - 2) * (2 * lam - 7) * (lam - 6) - 8 * (2 * lam - 1) * (lam - 5) * (lam - 3)
    print("trace at order RZ:", sp.factor(tr), " gcd with f:", sp.gcd(tr, f.subs(w, lam)))
    # rational modes
    A, B, Dc, F, Cc, G, Ic, Hs, Ks, Tt = sp.symbols("A B Dc F Cc G Ic Hs Ks T")
    s = A + B * Tt**4 + Cc * Tt**6
    q = F + Dc * Tt + (A / 20 + Hs / 30) * Tt**6 + B * Tt**10 / 36 + Cc * Tt**12 / 44
    Rv = Tt**6

    def Eop(expr):  # E T = T/2, constants killed
        return sp.expand(sp.diff(expr, Tt) * Tt / 2)

    def wpoly(poly, expr):  # apply polynomial in E to expr
        pol = sp.Poly(poly, w)
        out, cur, k = 0, expr, 0
        coeffs = dict(pol.terms())
        res = 0
        powk = expr
        for k in range(pol.degree() + 1):
            res += coeffs.get((k,), 0) * powk
            powk = Eop(powk)
        return sp.expand(res)
    # check C3 on s, q: 4w(2w-1) q - w (R s) - 2 H R = 0
    Kval = -35 * Cc / 11
    c3 = wpoly(4 * w * (2 * w - 1), q) + wpoly(-w, Rv * s) - 2 * Hs * Rv
    print("C3 on (s, q):", sp.simplify(c3))
    eq1 = wpoly(-4 * (w - 5) * (w - 3) * f, Rv * s) + 132 * Kval * Rv**2
    print("(1) on s with K = -35C/11:", sp.simplify(eq1))
    # H30 bilinear part: -8(w-3)(2w-7)(w^2-2w)q/3 + 16(w-3)(2w-7) M/3 + single + profile
    M = -3 * Dc * Tt / 8 + G * Tt**6 + Ic * Tt**7 + B * Tt**10 / 3 + 9 * Cc * Tt**12 / 55
    h30 = (wpoly(-8 * (w - 3) * (2 * w - 7) * (w**2 - 2 * w) / 3, q) + wpoly(16 * (w - 3) * (2 * w - 7) / 3, M)
           + wpoly(2 * (w - 3) * (w**2 - 10 * w + 22) / 3, Rv * s) - 4 * Kval * Rv**2)
    print("H30 with the stated M:", sp.simplify(h30))
    ident = sp.expand(M * (s**2 - 4 * q) - (s * Eop(s) * Eop(q) - q * Eop(s)**2 - Eop(q)**2))
    pol = sp.Poly(ident, Tt)
    for k in (2, 24, 20):
        print("  T^%d coefficient:" % k, sp.factor(pol.coeff_monomial(Tt**k)))
    # after D = B = 0: remaining coefficients
    ident0 = sp.Poly(sp.expand(ident.subs({Dc: 0, B: 0})), Tt)
    print("  with D = B = 0, coefficients:", {m[0]: sp.factor(c) for m, c in ident0.terms()})
    # Delta and trace pieces
    for Cv in (0, sp.Rational(1, 11)):
        Delta = sp.expand((s**2 - 4 * q).subs({Dc: 0, B: 0, Cc: Cv}))
        print("C =", Cv, ": Delta =", sp.collect(Delta, Tt))
    # trace weight-9/2 coefficient with Ey = 3y/2: J = 3Ay/4 - 3CRy/4
    for Cv in (0, sp.Rational(1, 11)):
        lamJ = sp.Rational(9, 2)
        coef = 8 * (lamJ - 2) * (2 * lamJ - 7) * (-sp.Rational(3, 4) * Cv) - 2 * (lamJ - 5) * (lamJ - 3)
        print("  trace coefficient of R y at weight 9/2, C =", Cv, ":", coef)
    print("complete")


if __name__ == "__main__":
    main()
