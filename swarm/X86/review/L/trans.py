"""Fork L: own transverse rank test on the second factor over Q(r) (finite.md line 58, 'Spatial degree' paragraph).

Generalizes fork F's own_transverse_U0.py (mode second, single rates) to the field Q(r): r is the generator, the
residue h0 = -r/(4r+1); o, eta, chi = the parametrization (lane's second_params.txt, equal to the own solution of
ang_solve.py). Own rows (own_fin.Own, physical E), top homogeneous part under (c, d, A, T, z) -> (s c, s d, A/s,
T/s^2, z/s); positions numeric. Graph: W30, H30 in (n, z), clock A; rates r + dr A, h0 + dh A; columns = shifts
(1, 0), (0, 1) minus base, and base. Rows P_H (column at A^3), P_k (column at A^4), covectors at the full rates.
For each triple: the 3 x 3 determinant (a rational function of r), its numerator times the position pivot
d(4r+1) - c, with the guard factors removed; then the gcd over the tests.
Usage: trans.py
"""
import sys
import time
from itertools import combinations
import sympy as sp
from common import Own, P1, HERE
from qr import QF, Series
from ang import covec

ORDER = 5


def lane_params():
    out = {}
    for line in (HERE.parents[1] / "second_params.txt").read_text().splitlines():
        k = line.split(" ", 1)[0]
        if k in ("omega", "eta", "chi"):
            out["o" if k == "omega" else k] = sp.sympify(line.split(" ", 1)[1])
    return out


def main():
    t0 = time.time()
    rr = sp.Symbol("r")
    pars = lane_params()
    ch = Own(ORDER, P1)
    R = ch.r
    keys = ("W30", "W31", "H30", "H41", "H42", "DH41")
    rows = {k: ch.row(k) for k in keys}
    names = R.names
    deg = {"c": 1, "d": 1, "ic": -1, "id": -1, "z": -1, "A": -1, "T": -2}
    dvec = [deg.get(nm, 0) for nm in names]
    top = {}
    for k, f in rows.items():
        terms = list(f.terms())
        ds = [sum(a * b for a, b in zip(e, dvec)) for e, _ in terms]
        m = max(ds)
        top[k] = [(e, c) for (e, c), dd in zip(terms, ds) if dd == m]
        ps = sorted({nm for (e, c) in top[k] for nm, x in zip(names, e) if x and nm not in
                     ("c", "d", "ic", "id", "n", "z", "A", "T", "U", "V")})
        print("row", k, "top degree", m, "profile symbols", ps, flush=True)
    o = QF.from_sym(pars["o"])
    w = 4 - o
    eta, chi = QF.from_sym(pars["eta"]), QF.from_sym(pars["chi"])
    rq = QF.from_sym(rr)
    h0 = QF.from_sym(-rr / (4 * rr + 1))
    N = ORDER
    S = Series(N, QF(0), QF(1))
    Aser = [QF(0), QF(1)] + [QF(0)] * (N - 1)
    guard = sp.Poly(rr * (rr + 1) * (3 * rr + 1) * (4 * rr + 1) * (7 * rr ** 2 + 4 * rr + 1) * (rr ** 2 + 4 * rr + 1)
                    * sp.denom(sp.cancel(pars["o"])) * sp.denom(sp.cancel(pars["eta"])) * sp.denom(sp.cancel(pars["chi"]))
                    * sp.numer(sp.cancel(pars["o"] - 4)), rr)
    results = {}
    for (cv, dv) in ((2, 3), (3, 5)):
        const = {"c": QF(cv), "ic": QF.from_sym(sp.Rational(1, cv)), "d": QF(dv), "id": QF.from_sym(sp.Rational(1, dv)),
                 "w": w, "iw": w.inv(), "lFF": eta, "mGGG": chi}

        cpw = {}

        def evaluate(dr, dh, nser, zser):
            rs = S.add(S.const(rq), S.scal(Aser, QF(dr)))
            hs = S.add(S.const(h0), S.scal(Aser, QF(dh)))
            U = S.scal(S.add(S.const(QF(1)), rs), QF.from_sym(sp.Rational(1, 16)))
            V = S.scal(S.add(S.const(QF(1)), hs), QF.from_sym(sp.Rational(1, 16)))
            Fb = S.add(S.add(U, V), S.scal(S.mul(U, V), QF(-16)))
            T = S.mul(S.mul(S.mul(Aser, Aser), S.const(w)), S.inv(S.add(Fb, nser)))
            vals = {"U": U, "V": V, "n": nser, "z": zser, "A": Aser, "T": T}
            cache = {}

            def pw(nm, k):
                if (nm, k) not in cache:
                    cache[(nm, k)] = S.const(QF(1)) if k == 0 else S.mul(pw(nm, k - 1), vals[nm])
                return cache[(nm, k)]
            out = {}
            for k, terms in top.items():
                acc = [QF(0)] * (N + 1)
                for e, c in terms:
                    cf = QF.from_sym(sp.Rational(int(c.p), int(c.q)))
                    ser = S.const(QF(1))
                    for nm, x in zip(names, e):
                        if not x:
                            continue
                        if nm in vals:
                            ser = S.mul(ser, pw(nm, x))
                        else:
                            key = (nm, x)
                            if key not in cpw:
                                cpw[key] = _pow(const[nm], x)
                            cf = cf * cpw[key]
                    acc = S.add(acc, S.scal(ser, cf))
                out[k] = acc
            return out, rs, hs

        def solve(dr, dh):
            nser, zser = [QF(0)] * (N + 1), [QF(0)] * (N + 1)
            e1 = [QF(0), QF(1)] + [QF(0)] * (N - 1)
            base, _, _ = evaluate(dr, dh, nser, zser)
            pn, _, _ = evaluate(dr, dh, e1, zser)
            pz, _, _ = evaluate(dr, dh, nser, e1)
            M = {k: (pn[k][1] - base[k][1], pz[k][1] - base[k][1]) for k in ("W30", "H30")}
            det = M["W30"][0] * M["H30"][1] - M["W30"][1] * M["H30"][0]
            idet = det.inv()
            for j in range(1, N):
                res, _, _ = evaluate(dr, dh, nser, zser)
                a, b = res["W30"][j], res["H30"][j]
                dn = idet * (M["H30"][1] * a - M["W30"][1] * b)
                dz = idet * (M["W30"][0] * b - M["H30"][0] * a)
                nser[j] = nser[j] - dn
                zser[j] = zser[j] - dz
            res, rs, hs = evaluate(dr, dh, nser, zser)
            assert all(not res[k][j] for k in ("W30", "H30") for j in range(N)), "graph not solved"
            return res, rs, hs, det

        cols = {}
        for dr, dh in ((0, 0), (1, 0), (0, 1)):
            res, rs, hs, det = solve(dr, dh)
            if (dr, dh) == (0, 0):
                print("positions", (cv, dv), "top-field pivot det =", sp.factor(det.sym()), f"{time.time()-t0:.0f}s",
                      flush=True)
            cq, dq = QF(cv), QF(dv)
            W, B = res["W30"], res["W31"]
            D2 = S.add(S.scal(S.mul(rs, hs), QF(4)), S.add(rs, hs))
            corr = S.add(S.mul(D2, res["H30"]),
                         S.add(S.scal(S.mul(S.add(S.scal(hs, -cq), S.scal(rs, dq)), W), QF.from_sym(sp.Rational(16, 3))),
                               S.scal(S.mul(S.add(S.scal(hs, cq), S.scal(rs, dq)), B), QF.from_sym(sp.Rational(-8, 3)))))
            P = {"PH": (2, corr)}
            for k in ("H41", "H42", "DH41"):
                # covectors at the full rates (series): evaluate the lane formula coefficientwise via sympy
                a_s, b_s = cov_series(k, rs, hs, cv, dv, S)
                P["P" + k[1:] if k != "DH41" else "PDH41"] = (3, S.add(res[k], S.neg(S.add(S.mul(a_s, W), S.mul(b_s, B)))))
            for k, (lo, ser) in P.items():
                bad = [j for j in range(lo + 1) if ser[j]]
                assert not bad, (k, (dr, dh), "lower coefficients nonzero", bad)
                cols.setdefault(k, {})[(dr, dh)] = ser[lo + 1]
        print("  angular constant terms vanish at all shifts (identically in r)", f"{time.time()-t0:.0f}s", flush=True)
        m = {k: (v[(1, 0)] - v[(0, 0)], v[(0, 1)] - v[(0, 0)], v[(0, 0)]) for k, v in cols.items()}
        pivot = sp.Poly(dv * (4 * rr + 1) - cv, rr)
        for trip in (("PH", "P41", "P42"), ("PH", "P41", "PDH41")):
            (a1, a2, a3), (b1, b2, b3), (c1, c2, c3) = (m[k] for k in trip)
            det3 = a1 * (b2 * c3 - b3 * c2) - a2 * (b1 * c3 - b3 * c1) + a3 * (b1 * c2 - b2 * c1)
            num = sp.Poly(det3.sym().as_numer_denom()[0], rr) if det3 else sp.Poly(0, rr)
            dd = num * pivot
            while dd.degree() > 0 and sp.gcd(dd, guard).degree() > 0:
                dd = sp.quo(dd, sp.gcd(dd, guard))
            results[((cv, dv), trip)] = dd
            print("  ", (cv, dv), trip, "det nonzero:", bool(det3), "| numerator degree", num.degree(),
                  "| after pivot factor and guard removal: degree", dd.degree(), flush=True)
    g1 = results[((2, 3), ("PH", "P41", "P42"))]
    g2 = sp.gcd(g1, results[((2, 3), ("PH", "P41", "PDH41"))])
    print("gcd at (2,3) of both triples:", sp.factor(g2.as_expr()), "degree", g2.degree(), flush=True)
    g3 = sp.gcd(g2, results[((3, 5), ("PH", "P41", "P42"))])
    print("gcd with (3,5) (PH, P41, P42): degree", g3.degree(), flush=True)
    print("complete", f"{time.time()-t0:.0f}s")


def _pow(x, k):
    out = QF(1)
    for _ in range(k):
        out = out * x
    return out


def cov_series(k, rs, hs, c, d, S):
    """covector (a, b) at series rates rs, hs: the lane formulas are polynomial in r, h after the position factor"""
    a_sym, b_sym = (sp.expand(x) for x in _cov_sym(k, c, d))
    r_, h_ = sp.symbols("r_ h_")

    def ser(expr):
        p = sp.Poly(expr, r_, h_)
        acc = [QF(0)] * (S.N + 1)
        for (i, j), co in p.terms():
            t = S.const(QF.from_sym(co))
            for _ in range(i):
                t = S.mul(t, rs)
            for _ in range(j):
                t = S.mul(t, hs)
            acc = S.add(acc, t)
        return acc
    return ser(a_sym), ser(b_sym)


def _cov_sym(k, c, d):
    r_, h_ = sp.symbols("r_ h_")
    c, d = sp.Rational(c), sp.Rational(d)
    r, h = r_, h_
    if k == "H41":
        return -(3*c*h + c + 3*d*r + d)/(64*c*d), -(-5*c*h - 3*c + 5*d*r + 3*d)/(128*c*d)
    if k == "H42":
        return -(-3*c*h - c + 3*d*r + d)/(64*c*d), -(5*c*h + 3*c + 5*d*r + 3*d)/(128*c*d)
    if k == "DH41":
        return ((15*c**2*h**2 + 14*c**2*h + 3*c**2 - 6*c*d*h*r - 4*c*d*h - 4*c*d*r - 2*c*d + 15*d**2*r**2 + 14*d**2*r
                 + 3*d**2)/(1024*c**2*d**2),
                (-25*c**2*h**2 - 30*c**2*h - 9*c**2 + 2*c*d*h - 2*c*d*r + 25*d**2*r**2 + 30*d**2*r + 9*d**2)
                / (2048*c**2*d**2))
    raise KeyError(k)


if __name__ == "__main__":
    main()
