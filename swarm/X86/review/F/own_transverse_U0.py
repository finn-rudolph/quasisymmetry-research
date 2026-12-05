"""Fork F: own transverse rank test at U = 0 (finite.md, 'Spatial degree' paragraph 2), K0 = 0.

Own engine rows (own_fin.py); top homogeneous part under (c, d, A, T, z) -> (s c, s d, A/s, T/s^2, z/s) taken on the
converted rows (before the graph); positions (c, d) = (2, 3); arithmetic in Q[h]/(q) with q the degree-10 rate
polynomial and o, eta, chi from the lane's exact basis zero_lex.txt (data only). Chart: pivots H30, J = (3 E H30 + W31)/A
(physical E), clock A, rates r = -1 + dr A, h = h0 + dh A. Rows P_H = D2 (H30 - a W30 - b W31)/A^2 and
P_i = (H_i - a_i W30 - b_i W31)/A^3 (i = 41, 42), covectors as rational functions of the full rates (lane formulas,
verified in own_origin.txt at a generic rate). Columns: shifts (1,0), (0,1) minus base, and base.
Also prints the constant terms (angular equations) reduced mod q, which must vanish.
"""
import re
import sys
from fractions import Fraction
from pathlib import Path
from flint import fmpq_poly, fmpq
import sympy as sp
from own_fin import Own, PROF, q as Qf

HERE = Path(__file__).resolve().parent
ORDER = 5


def lex_params(mode):
    if mode.startswith("second"):
        r0 = sp.Rational(mode.split(":")[1])
        txt = (HERE.parents[1] / "second_params.txt").read_text().splitlines()
        rr = sp.Symbol("r")
        val = {}
        for l in txt:
            k = l.split(" ", 1)[0]
            if k in ("omega", "eta", "chi"):
                val["o" if k == "omega" else k] = sp.sympify(l.split(" ", 1)[1]).subs(rr, r0)
        return sp.Symbol("h") - r0, val
    # negative control: "V0swap" uses the U0 profile values on the V0 chart (the lane reports this fails)
    txt = (HERE.parents[1] / ("zero_lex.txt" if mode in ("U0", "V0swap") else "reflected_lex.txt")).read_text()
    b = [l for l in txt.splitlines() if l.startswith("basis ")][0][6:]
    polys = [sp.sympify(p.replace("^", "**")) for p in b.split(",")]
    if mode == "V0":
        polys = [p.subs(sp.Symbol("r"), sp.Symbol("h")) for p in polys]
    h = sp.Symbol("h")
    qh = next(p for p in polys if p.free_symbols == {h})
    out = {}
    for nm in ("o", "eta", "chi"):
        t = sp.Symbol(nm)
        p = next(p for p in polys if t in p.free_symbols and p.free_symbols <= {t, h})
        assert sp.degree(p, t) == 1
        out[nm] = sp.cancel(-p.subs(t, 0) / p.diff(t))
    return qh, out


class K:
    """Q[h]/(mod)"""
    def __init__(self, mod):
        self.mod = mod
    def red(self, a):
        return a % self.mod
    def inv(self, a):
        g, u, _ = a.xgcd(self.mod)
        assert g.degree() == 0, "not invertible mod q"
        return self.red(u / g[0])
    def from_sym(self, e):
        h = sp.Symbol("h")
        num, den = sp.fraction(sp.cancel(e))
        def P(x):
            pp = sp.Poly(x, h, domain="QQ")
            return fmpq_poly([fmpq(int(c.p), int(c.q)) for c in reversed(pp.all_coeffs())])
        return self.red(P(num) * self.inv(P(den)))


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "U0"
    qh, pars = lex_params(mode)
    print("mode", mode, "params", {k: str(v)[:80] for k, v in pars.items()}, flush=True)
    h = sp.Symbol("h")
    print("rate polynomial", sp.factor(qh), flush=True)
    Kf = K(fmpq_poly([fmpq(int(c.p), int(c.q)) for c in reversed(sp.Poly(qh, h).all_coeffs())]))
    one, zero = fmpq_poly([1]), fmpq_poly([])
    # profiles: b = 1, omG = lGG = 0 so eta = lFF, chi = mGGG; others random; K0 = 0
    prof = {"b": 1, "hF": Fraction(3, 7), "hFF": Fraction(-2, 5), "hFFF": 2, "hFFFF": Fraction(1, 3), "omG": 0,
            "lFF": "lFF", "lFG": "K0zero", "lGG": 0, "mFFF": Fraction(5, 2), "mFFG": -1, "mFGG": Fraction(7, 4),
            "mGGG": "mGGG"}
    ch = Own(ORDER, prof)
    r = ch.r
    keys = ("W30", "W31", "H30", "H41", "H42")
    rows = {k: ch.row(k) for k in keys}
    rows["Jn"] = r.red(3 * ch.row("DH30") + ch.row("W31"))
    print("rows built", {k: len(v) for k, v in rows.items()}, flush=True)
    names = r.names
    deg = {"c": 1, "d": 1, "ic": -1, "id": -1, "z": -1, "A": -1, "T": -2}
    dvec = [deg.get(nm, 0) for nm in names]
    top = {}
    for k, f in rows.items():
        terms = list(f.terms())
        ds = [sum(a * b for a, b in zip(e, dvec)) for e, _ in terms]
        m = max(ds)
        top[k] = [(e, c) for (e, c), dd in zip(terms, ds) if dd == m]
        prof_syms = sorted({nm for (e, c) in top[k] for nm, x in zip(names, e) if x and nm in ("lFF", "mGGG", "w", "iw",
                                                                                         "hF", "hFF")})
        print("row", k, "top degree", m, "terms", len(top[k]), "of", len(terms), "profile symbols in top", prof_syms, flush=True)
    # field elements
    o = Kf.from_sym(pars["o"]); eta = Kf.from_sym(pars["eta"]); chi = Kf.from_sym(pars["chi"])
    w = Kf.red(4 - o)
    iw = Kf.inv(w)
    hv = fmpq_poly([0, 1])  # the field generator (h for U0, r for V0, r0 for second)
    if mode == "U0":
        R0, H0, piv = fmpq_poly([-1]), hv, ("H30", "J")
    elif mode in ("V0", "V0swap"):
        R0, H0, piv = hv, fmpq_poly([-1]), ("H30", "J")
    else:
        R0 = hv
        H0 = Kf.red(-hv * Kf.inv(4 * hv + 1))
        piv = ("W30", "H30")
    cval, dval = 2, 3
    const = {"c": fmpq_poly([cval]), "ic": fmpq_poly([fmpq(1, cval)]), "d": fmpq_poly([dval]),
             "id": fmpq_poly([fmpq(1, dval)]), "w": w, "iw": iw, "lFF": eta, "mGGG": chi}
    N = 5  # series in A through A^4 (index 0..4) plus one for J

    def smul(a, b):
        return [Kf.red(sum((a[i] * b[j - i] for i in range(j + 1)), zero)) for j in range(N + 1)]

    def sadd(a, b):
        return [x + y for x, y in zip(a, b)]

    def scal(a, k):
        return [Kf.red(x * k) for x in a]

    def sconst(x):
        return [x] + [zero] * N

    Aser = [zero, one] + [zero] * (N - 1)

    def sinv(a):
        i0 = Kf.inv(a[0]); out = [i0]
        for j in range(1, N + 1):
            out.append(Kf.red(-i0 * sum((a[i] * out[j - i] for i in range(1, j + 1)), zero)))
        return out

    def evaluate(dr, dh, nser, zser):
        rr = sadd(sconst(R0), scal(Aser, fmpq_poly([dr])))
        hh = sadd(sconst(H0), scal(Aser, fmpq_poly([dh])))
        U = scal(sadd(sconst(one), rr), fmpq_poly([fmpq(1, 16)]))
        V = scal(sadd(sconst(one), hh), fmpq_poly([fmpq(1, 16)]))
        Fb = sadd(sadd(U, V), scal(smul(U, V), fmpq_poly([-16])))
        T = smul(smul(smul(Aser, Aser), sconst(w)), sinv(sadd(Fb, nser)))
        vals = {"U": U, "V": V, "n": nser, "z": zser, "A": Aser, "T": T}
        pw = {}

        def power(nm, k):
            if (nm, k) not in pw:
                pw[(nm, k)] = sconst(one) if k == 0 else smul(power(nm, k - 1), vals[nm])
            return pw[(nm, k)]
        out = {}
        for k, terms in top.items():
            acc = [zero] * (N + 1)
            for e, c in terms:
                cf = fmpq_poly([c])
                ser = sconst(one)
                for nm, x in zip(names, e):
                    if not x:
                        continue
                    if nm in vals:
                        ser = smul(ser, power(nm, x))
                    else:
                        cf = Kf.red(cf * const[nm] ** x)
                acc = sadd(acc, scal(ser, cf))
            out[k] = acc
        jn = out.pop("Jn")
        assert not jn[0], "J numerator has a static term"
        out["J"] = jn[1:] + [zero]
        return out, rr, hh

    def solve(dr, dh):
        nser = [zero] * (N + 1); zser = [zero] * (N + 1)
        e1 = [zero, one] + [zero] * (N - 1)
        base, _, _ = evaluate(dr, dh, nser, zser)
        pn, _, _ = evaluate(dr, dh, e1, zser)
        pz, _, _ = evaluate(dr, dh, nser, e1)
        p1, p2 = piv
        M = {k: (Kf.red(pn[k][1] - base[k][1]), Kf.red(pz[k][1] - base[k][1])) for k in piv}
        det = Kf.red(M[p1][0] * M[p2][1] - M[p1][1] * M[p2][0])
        idet = Kf.inv(det)
        for j in range(1, N):
            res, _, _ = evaluate(dr, dh, nser, zser)
            a, b = res[p1][j], res[p2][j]
            dn = Kf.red(idet * (M[p2][1] * a - M[p1][1] * b))
            dz = Kf.red(idet * (M[p1][0] * b - M[p2][0] * a))
            nser[j] = Kf.red(nser[j] - dn); zser[j] = Kf.red(zser[j] - dz)
        res, rr, hh = evaluate(dr, dh, nser, zser)
        assert all(not res[k][j] for k in piv for j in range(N)), "graph not solved"
        return res, rr, hh, det, nser, zser

    def P_rows(res, rr, hh):
        c, d = fmpq_poly([cval]), fmpq_poly([dval])
        D2 = sadd(scal(smul(rr, hh), fmpq_poly([4])), sadd(rr, hh))
        W, B = res["W30"], res["W31"]
        corr = sadd(smul(D2, res["H30"]),
                    sadd(scal(smul(sadd(scal(hh, -c), scal(rr, d)), W), fmpq_poly([fmpq(16, 3)])),
                         scal(smul(sadd(scal(hh, c), scal(rr, d)), B), fmpq_poly([fmpq(-8, 3)]))))
        icd = fmpq_poly([fmpq(1, cval * dval)])
        a41 = scal(sadd(sadd(scal(hh, 3 * c), sconst(c)), sadd(scal(rr, 3 * d), sconst(d))), -icd / 64)
        b41 = scal(sadd(sadd(scal(hh, -5 * c), sconst(-3 * c)), sadd(scal(rr, 5 * d), sconst(3 * d))), -icd / 128)
        a42 = scal(sadd(sadd(scal(hh, -3 * c), sconst(-c)), sadd(scal(rr, 3 * d), sconst(d))), -icd / 64)
        b42 = scal(sadd(sadd(scal(hh, 5 * c), sconst(3 * c)), sadd(scal(rr, 5 * d), sconst(3 * d))), -icd / 128)
        P41 = sadd(res["H41"], scal(sadd(smul(a41, W), smul(b41, B)), fmpq_poly([-1])))
        P42 = sadd(res["H42"], scal(sadd(smul(a42, W), smul(b42, B)), fmpq_poly([-1])))
        return {"PH": (2, corr), "P41": (3, P41), "P42": (3, P42)}

    cols = {}
    for dr, dh in ((0, 0), (1, 0), (0, 1)):
        res, rr, hh, det, nser, zser = solve(dr, dh)
        if (dr, dh) == (0, 0):
            Rs, Hs = sp.Symbol("R"), sp.Symbol("H")
            z1 = -(Hs * Rs**2 - 16 * Hs * Rs + 7 * Hs - 3 * Rs**2 - 8 * Rs + 19) / (32 * (3 * Hs * Rs - Hs - Rs - 1))
            z1n, z1d = [sp.Poly(x, Rs, Hs) for x in sp.fraction(sp.together(z1))]
            def ev(P):
                out = zero
                for (i, j), cc in P.terms():
                    out += fmpq_poly([fmpq(int(cc.p), int(cc.q))]) * R0**i * H0**j
                return Kf.red(out)
            z1v = Kf.red(ev(z1n) * Kf.inv(ev(z1d)))
            print("pivots", piv, "det mod q nonzero:", bool(det), "| z_1 equals the lane's ordinary z_1:",
                  Kf.red(zser[1] - z1v) == 0, flush=True)
        P = P_rows(res, rr, hh)
        for k, (lo, ser) in P.items():
            assert all(not ser[j] for j in range(lo + 1)), (k, "lower coefficient nonzero mod q", dr, dh,
                                                            [j for j in range(lo + 1) if ser[j]])
            cols.setdefault(k, {})[(dr, dh)] = ser[lo + 1]
    print("constant terms (angular equations) vanish mod q for PH, P41, P42 at all three shifts", flush=True)
    m = {k: (Kf.red(v[(1, 0)] - v[(0, 0)]), Kf.red(v[(0, 1)] - v[(0, 0)]), v[(0, 0)]) for k, v in cols.items()}
    (a1, a2, a3), (b1, b2, b3), (c1, c2, c3) = m["PH"], m["P41"], m["P42"]
    det3 = Kf.red(a1 * (b2 * c3 - b3 * c2) - a2 * (b1 * c3 - b3 * c1) + a3 * (b1 * c2 - b2 * c1))
    g = det3.gcd(Kf.mod)
    print("3x3 determinant (PH, P41, P42) at (2,3) mod q: nonzero", bool(det3), "| gcd with q has degree", g.degree(),
          flush=True)
    print("complete")


if __name__ == "__main__":
    main()
