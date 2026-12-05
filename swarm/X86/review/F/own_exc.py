"""Fork F: own transverse rank test on the exceptional fibre g = p(r) = 0 of the first factor (finite.md), K0 = 0.
Own engine rows, top homogeneous part, positions (2, 3), field Q[w]/(q8) from the lane's exact basis
first_exceptional_lex.txt (data only: x, o, eta, chi as functions of w). Chart (lane's coordinates):
g = 3hr - h - r - 1 = dg A, Z = z/A = Z0(w) + dz A, unknowns N = n/A and the full rate r (r0 = x), h = (1+r+g)/(3r-1);
W30/A, W31/A solved for (N, r); rows H30/A^2, DH30/A^3, H41/A^3 (raw rows on the W graph); columns from the shifts."""
import sys
from pathlib import Path
from fractions import Fraction
from itertools import combinations
from flint import fmpq_poly, fmpq
import sympy as sp
from own_fin import Own
from own_transverse_U0 import K

HERE = Path(__file__).resolve().parent


def params():
    txt = (HERE.parents[1] / "first_exceptional_lex.txt").read_text()
    b = [l for l in txt.splitlines() if l.startswith("basis ")][0][6:]
    polys = [sp.sympify(p.replace("^", "**")) for p in b.split(",")]
    w = sp.Symbol("w")
    q8 = next(p for p in polys if p.free_symbols == {w})
    out = {}
    for nm in ("x", "o", "eta", "chi"):
        t = sp.Symbol(nm)
        p = next(p for p in polys if t in p.free_symbols and p.free_symbols <= {t, w})
        assert sp.degree(p, t) == 1
        out[nm] = sp.cancel(-p.subs(t, 0) / p.diff(t))
    return q8, out


def main():
    q8, pars = params()
    w = sp.Symbol("w")
    print("degree", sp.degree(q8, w), flush=True)
    def tok(e):
        num, den = sp.fraction(sp.cancel(e))
        P = lambda x: fmpq_poly([fmpq(int(c.p), int(c.q)) for c in reversed(sp.Poly(x, w, domain="QQ").all_coeffs())])
        return Kf.red(P(num) * Kf.inv(P(den)))
    Kf = K(fmpq_poly([fmpq(int(c.p), int(c.q)) for c in reversed(sp.Poly(q8, w).all_coeffs())]))
    one, zero = fmpq_poly([1]), fmpq_poly([])
    x = tok(pars["x"]); o = tok(pars["o"]); eta = tok(pars["eta"]); chi = tok(pars["chi"])
    assert Kf.red(2 * x * x + 11 * x - 3) == 0
    wv = fmpq_poly([0, 1])
    Z0 = Kf.red((4 * (x - 1) * (4 * x + 11) * wv - x * x + 16 * x - 7) * Kf.inv(32 * (3 * x - 1)))
    prof = {"b": 1, "hF": Fraction(3, 7), "hFF": Fraction(-2, 5), "hFFF": 2, "hFFFF": Fraction(1, 3), "omG": 0,
            "lFF": "lFF", "lFG": "K0zero", "lGG": 0, "mFFF": Fraction(5, 2), "mFFG": -1, "mFGG": Fraction(7, 4),
            "mGGG": "mGGG"}
    ch = Own(5, prof)
    r = ch.r
    rows = {k: ch.row(k) for k in ("W30", "W31", "H30", "DH30", "H41", "H42")}
    names = r.names
    deg = {"c": 1, "d": 1, "ic": -1, "id": -1, "z": -1, "A": -1, "T": -2}
    dvec = [deg.get(nm, 0) for nm in names]
    top = {}
    for k, f in rows.items():
        terms = list(f.terms())
        ds = [sum(a * b for a, b in zip(e, dvec)) for e, _ in terms]
        m = max(ds)
        top[k] = [(e, c) for (e, c), dd in zip(terms, ds) if dd == m]
        print("row", k, "top degree", m, flush=True)
    wo = Kf.red(4 - o)
    const = {"c": fmpq_poly([2]), "ic": fmpq_poly([fmpq(1, 2)]), "d": fmpq_poly([3]), "id": fmpq_poly([fmpq(1, 3)]),
             "w": wo, "iw": Kf.inv(wo), "lFF": eta, "mGGG": chi}
    N = 5
    smul = lambda a, b: [Kf.red(sum((a[i] * b[j - i] for i in range(j + 1)), zero)) for j in range(N + 1)]
    sadd = lambda a, b: [u + v for u, v in zip(a, b)]
    scal = lambda a, k: [Kf.red(u * k) for u in a]
    sconst = lambda u: [u] + [zero] * N
    Aser = [zero, one] + [zero] * (N - 1)
    def sinv(a):
        i0 = Kf.inv(a[0]); out = [i0]
        for j in range(1, N + 1):
            out.append(Kf.red(-i0 * sum((a[i] * out[j - i] for i in range(1, j + 1)), zero)))
        return out

    def evaluate(dg, dz, Nser, rser):
        g = scal(Aser, fmpq_poly([dg]))
        Z = sadd(sconst(Z0), scal(Aser, fmpq_poly([dz])))
        z = smul(Aser, Z)
        n = smul(Aser, Nser)
        h = smul(sadd(sadd(sconst(one), rser), g), sinv(sadd(scal(rser, fmpq_poly([3])), sconst(-one))))
        U = scal(sadd(sconst(one), rser), fmpq_poly([fmpq(1, 16)]))
        V = scal(sadd(sconst(one), h), fmpq_poly([fmpq(1, 16)]))
        Fb = sadd(sadd(U, V), scal(smul(U, V), fmpq_poly([-16])))
        T = smul(smul(smul(Aser, Aser), sconst(wo)), sinv(sadd(Fb, n)))
        vals = {"U": U, "V": V, "n": n, "z": z, "A": Aser, "T": T}
        pw = {}
        def power(nm, k):
            if (nm, k) not in pw:
                pw[(nm, k)] = sconst(one) if k == 0 else smul(power(nm, k - 1), vals[nm])
            return pw[(nm, k)]
        out = {}
        for k, terms in top.items():
            acc = [zero] * (N + 1)
            for e, c in terms:
                cf = fmpq_poly([c]); ser = sconst(one)
                for nm, xx in zip(names, e):
                    if not xx:
                        continue
                    if nm in vals:
                        ser = smul(ser, power(nm, xx))
                    else:
                        cf = Kf.red(cf * const[nm] ** xx)
                acc = sadd(acc, scal(ser, cf))
            out[k] = acc
        return out

    def solve(dg, dz):
        Nser = [zero] * (N + 1); rser = sconst(x)
        base = evaluate(dg, dz, Nser, rser)
        assert not base["W30"][0] and not base["W31"][0]
        test = evaluate(dg, dz, sconst(one), rser)
        Nser = sconst(Kf.red(-base["W30"][1] * Kf.inv(test["W30"][1] - base["W30"][1])))
        base = evaluate(dg, dz, Nser, rser)
        assert not base["W30"][1] and not base["W31"][1], "first-displacement equation fails at r = x"
        e1 = [zero, one] + [zero] * (N - 1)
        qN = evaluate(dg, dz, sadd(Nser, e1), rser); qr = evaluate(dg, dz, Nser, sadd(rser, e1))
        m = {k: (Kf.red(qN[k][2] - base[k][2]), Kf.red(qr[k][2] - base[k][2])) for k in ("W30", "W31")}
        idet = Kf.inv(Kf.red(m["W30"][0] * m["W31"][1] - m["W30"][1] * m["W31"][0]))
        for j in range(1, 4):
            b = evaluate(dg, dz, Nser, rser)
            u, v = b["W30"][j + 1], b["W31"][j + 1]
            dn = Kf.red(idet * (m["W31"][1] * u - m["W30"][1] * v))
            dr = Kf.red(idet * (m["W30"][0] * v - m["W31"][0] * u))
            Nser = Nser[:j] + [Kf.red(Nser[j] - dn)] + Nser[j + 1:]
            rser = rser[:j] + [Kf.red(rser[j] - dr)] + rser[j + 1:]
        vals = evaluate(dg, dz, Nser, rser)
        assert all(not vals[k][j] for k in ("W30", "W31") for j in range(5)), "graph not solved"
        out = {}
        for k, y in vals.items():
            if k in ("W30", "W31"):
                continue
            lo = 2 if k == "H30" else 3
            assert all(not y[j] for j in range(lo + 1)), (k, "constant term nonzero", [j for j in range(lo + 1) if y[j]])
            out[k] = y[lo + 1]
        return out

    a, b, c = (solve(*s) for s in ((0, 0), (1, 0), (0, 1)))
    print("angular constant terms vanish mod q8 for H30, DH30, H41, H42", flush=True)
    m = {k: (Kf.red(b[k] - a[k]), Kf.red(c[k] - a[k]), a[k]) for k in a}
    for i, j, k in combinations(m, 3):
        (p, qq, s), (f, gg, hh), (l, v, t) = m[i], m[j], m[k]
        det = Kf.red(p * (gg * t - hh * v) - qq * (f * t - hh * l) + s * (f * v - gg * l))
        print("rows", (i, j, k), "det nonzero", bool(det), "gcd degree with q8", det.gcd(Kf.mod).degree(), flush=True)
    print("complete")


if __name__ == "__main__":
    main()
