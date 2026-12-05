"""Fork L: own angular equations on the second normal factor D2 = 4hr + h + r = 0 (finite.md lines 44, 58), K0 = 0.

Engine: fork F's own_fin.Own (eng.py rows, physical E = tD). Rates constant on the curve: r symbolic,
h = -r/(4r+1), U = (1+r)/16, V = (1+h)/16; F = F_b + n, T = w A^2/(F_b + n), w = 4 - o symbolic (unit pair w, iw).
Coefficients: polynomials in (w, iw, eta, chi) over Q(r) (qr.KP). Positions: numeric sample points (c, d).
Graph: W30, H30 solved for (n, z) with clock A (lane's choice on this factor; the pivot determinant must be in Q(r)).
Rows: P_H = D2 H30 - (D2 a_H) W30 - (D2 b_H) W31 (degree-2 coefficient = H2), and for the nonradial rows
P_k = R_k - a_k W30 - b_k W31 (degree-3 coefficient); covectors as verified in cov.py (own = lane, symbolic).
Each equation is a necessary condition: it is a specialization at (c, d) of the position-coefficient system.
Usage: ang.py <order> <P1|P2> <c> <d> [<c> <d> ...]
Output: pickle of the equations (sympy strings) and a printed summary.
"""
import sys
import time
import pickle
from fractions import Fraction as Fr
import sympy as sp
from common import Own, P1, P2, HERE, eta_chi_shift
from qr import QF, KP, Series

NONRAD = ("H41", "H42", "DW30", "DW31", "DH41", "DH42")
SYMS = (("w", "iw", "eta", "chi"), [(0, 1)])


def qf_const(x):
    x = Fr(x)
    return QF.from_sym(sp.Rational(x.numerator, x.denominator))


def build(order, pname):
    prof = P1 if pname == "P1" else P2
    ch = Own(order, prof)
    keys = ("W30", "W31", "H30") + NONRAD
    rows = {k: ch.row(k) for k in keys}
    return ch, rows, prof


def tables(ch, rows, prof, c, d):
    """row -> {(i, j, a, t): KP}, with c, d numeric, U, V on the curve, profile symbols mapped to eta, chi"""
    r = ch.r
    names = r.names
    rr = sp.Symbol("r")
    U = QF.from_sym((1 + rr) / 16)
    hh = -rr / (4 * rr + 1)
    V = QF.from_sym((1 + hh) / 16)
    a0, bs, c0 = eta_chi_shift(prof)
    eta, chi, w, iw = (KP.gen(SYMS, k) for k in ("eta", "chi", "w", "iw"))
    one = KP.const(SYMS, 1)
    val = {"c": KP.const(SYMS, QF.from_sym(sp.Rational(c))), "ic": KP.const(SYMS, QF.from_sym(1 / sp.Rational(c))),
           "d": KP.const(SYMS, QF.from_sym(sp.Rational(d))), "id": KP.const(SYMS, QF.from_sym(1 / sp.Rational(d))),
           "U": KP.const(SYMS, U), "V": KP.const(SYMS, V), "w": w, "iw": iw,
           "lFF": eta + KP.const(SYMS, QF.from_sym(sp.Rational(a0.numerator, a0.denominator))),
           "mGGG": chi * QF.from_sym(sp.Rational(bs.numerator, bs.denominator))
           + KP.const(SYMS, QF.from_sym(sp.Rational(c0.numerator, c0.denominator)))}
    small = ("n", "z", "A", "T")
    idx = {k: names.index(k) for k in small}
    pw = {}

    def power(nm, k):
        if (nm, k) not in pw:
            pw[(nm, k)] = one if k == 0 else power(nm, k - 1) * val[nm]
        return pw[(nm, k)]
    out = {}
    for key, f in rows.items():
        tab = {}
        for e, co in f.terms():
            mon = tuple(e[idx[k]] for k in small)
            m = KP.const(SYMS, QF.from_sym(sp.Rational(int(co.p), int(co.q))))
            for nm, k in zip(names, e):
                if k and nm not in small:
                    assert nm in val, ("unexpected symbol", nm)
                    m = m * power(nm, k)
            tab[mon] = tab[mon] + m if mon in tab else m
        out[key] = {k: v for k, v in tab.items() if v}
    return out, U, V


def solve(tabs, U, V, N, rates=None):
    """graph of W30, H30 in (n, z), clock A; rates constant. Returns evaluated rows on the graph."""
    zero, one = KP(SYMS), KP.const(SYMS, 1)
    S = Series(N, zero, one)
    w = KP.gen(SYMS, "w")
    Fb = U + V - 16 * U * V
    Aser = [zero, one] + [zero] * (N - 1)

    def evaluate(nser, zser):
        T = S.mul(S.mul(S.mul(Aser, Aser), S.const(w)), S.inv(S.add(S.const(KP.const(SYMS, Fb)), nser)))
        vals = {"n": nser, "z": zser, "A": Aser, "T": T}
        cache = {}

        def pw(nm, k):
            if (nm, k) not in cache:
                cache[(nm, k)] = S.const(one) if k == 0 else S.mul(pw(nm, k - 1), vals[nm])
            return cache[(nm, k)]
        out = {}
        for key, tab in tabs.items():
            acc = [zero] * (N + 1)
            for (i, j, a, t), cf in tab.items():
                if i + j + a + 2 * t > N:
                    continue
                ser = S.const(one)
                for nm, k in (("n", i), ("z", j), ("A", a), ("T", t)):
                    if k:
                        ser = S.mul(ser, pw(nm, k))
                acc = S.add(acc, S.scal(ser, cf))
            out[key] = acc
        return out
    nser, zser = [zero] * (N + 1), [zero] * (N + 1)
    e1 = [zero, one] + [zero] * (N - 1)
    base = evaluate(nser, zser)
    pn = evaluate(e1, zser)
    pz = evaluate(nser, e1)
    piv = ("W30", "H30")
    M = {k: (pn[k][1] - base[k][1], pz[k][1] - base[k][1]) for k in piv}
    for k in piv:
        assert M[k][0].is_const() and M[k][1].is_const(), "static pivot depends on profiles"
    p1, p2 = piv
    det = M[p1][0] * M[p2][1] - M[p1][1] * M[p2][0]
    idet = det.inv()
    for j in range(1, N + 1):
        res = evaluate(nser, zser)
        a, b = res[p1][j], res[p2][j]
        dn = idet * (M[p2][1] * a - M[p1][1] * b)
        dz = idet * (M[p1][0] * b - M[p2][0] * a)
        nser = nser[:j] + [nser[j] - dn] + nser[j + 1:]
        zser = zser[:j] + [zser[j] - dz] + zser[j + 1:]
    res = evaluate(nser, zser)
    assert all(not res[k][j] for k in piv for j in range(N + 1)), "graph not solved"
    return res, det.constval(), nser, zser


def covec(k, rq, hq, c, d):
    """lane covectors (verified equal to own in cov.py) at rates rq, hq (QF), numeric positions"""
    c, d = QF.from_sym(sp.Rational(c)), QF.from_sym(sp.Rational(d))
    r, h = rq, hq
    icd = (c * d).inv()
    if k == "H41" or k == "DW30":
        a = -(3 * c * h + c + 3 * d * r + d) * icd * QF.from_sym(sp.Rational(1, 64))
        b = -(-5 * c * h - 3 * c + 5 * d * r + 3 * d) * icd * QF.from_sym(sp.Rational(1, 128))
        if k == "DW30":
            a, b = a * 2, b * 2
        return a, b
    if k == "H42" or k == "DW31":
        a = -(-3 * c * h - c + 3 * d * r + d) * icd * QF.from_sym(sp.Rational(1, 64))
        b = -(5 * c * h + 3 * c + 5 * d * r + 3 * d) * icd * QF.from_sym(sp.Rational(1, 128))
        if k == "DW31":
            a, b = a * 4, b * 4
        return a, b
    i2 = (c * c * d * d).inv()
    if k == "DH41":
        a = (15 * c * c * h * h + 14 * c * c * h + 3 * c * c - 6 * c * d * h * r - 4 * c * d * h - 4 * c * d * r - 2 * c * d
             + 15 * d * d * r * r + 14 * d * d * r + 3 * d * d) * i2 * QF.from_sym(sp.Rational(1, 1024))
        b = (-25 * c * c * h * h - 30 * c * c * h - 9 * c * c + 2 * c * d * h - 2 * c * d * r + 25 * d * d * r * r
             + 30 * d * d * r + 9 * d * d) * i2 * QF.from_sym(sp.Rational(1, 2048))
        return a, b
    if k == "DH42":
        a = (-15 * c * c * h * h - 14 * c * c * h - 3 * c * c - 2 * c * d * h + 2 * c * d * r + 15 * d * d * r * r
             + 14 * d * d * r + 3 * d * d) * i2 * QF.from_sym(sp.Rational(1, 1024))
        b = (25 * c * c * h * h + 30 * c * c * h + 9 * c * c + 10 * c * d * h * r + 8 * c * d * h + 8 * c * d * r + 6 * c * d
             + 25 * d * d * r * r + 30 * d * d * r + 9 * d * d) * i2 * QF.from_sym(sp.Rational(1, 2048))
        return a, b
    raise KeyError(k)


def main():
    order = int(sys.argv[1])
    pname = sys.argv[2]
    pts = [(int(sys.argv[i]), int(sys.argv[i + 1])) for i in range(3, len(sys.argv), 2)]
    t0 = time.time()
    ch, rows, prof = build(order, pname)
    print("rows built", {k: len(v) for k, v in rows.items()}, f"{time.time() - t0:.1f}s", flush=True)
    rr = sp.Symbol("r")
    rq = QF.from_sym(rr)
    hq = QF.from_sym(-rr / (4 * rr + 1))
    eqs = {}
    for (c, d) in pts:
        tabs, U, V = tables(ch, rows, prof, c, d)
        res, det, nser, zser = solve(tabs, U, V, order)
        print("positions", (c, d), "pivot det (W30, H30) =", sp.factor(det.sym()), f"{time.time() - t0:.1f}s",
              flush=True)
        cq, dq = QF.from_sym(sp.Rational(c)), QF.from_sym(sp.Rational(d))
        W, B = res["W30"], res["W31"]
        PH = [W[j] * (QF(16) * (-cq * hq + dq * rq) / 3) + B[j] * (-(QF(8) * (cq * hq + dq * rq) / 3))
              for j in range(order + 1)]
        # corr = D2 H30 + (16/3)(-c h + d r) W30 - (8/3)(c h + d r) W31, with D2 = 0 on the curve
        assert all(not PH[j] for j in range(2)), "P_H lower coefficients"
        eqs[(c, d, "H2")] = PH[2]
        for k in NONRAD:
            a, b = covec(k, rq, hq, c, d)
            Pk = [res[k][j] - W[j] * a - B[j] * b for j in range(order + 1)]
            low = [j for j in range(3) if Pk[j]]
            assert not low, (k, "lower coefficients nonzero", low)
            eqs[(c, d, k)] = Pk[3]
        print("  equations at", (c, d), "done", f"{time.time() - t0:.1f}s", flush=True)
    out = {k: str(v.sym()) for k, v in eqs.items()}
    tag = f"{order}_{pname}_" + "_".join(f"{c}-{d}" for c, d in pts)
    with open(HERE / f"ang_{tag}.pkl", "wb") as fh:
        pickle.dump(out, fh)
    for k, v in eqs.items():
        s_ = v.sym()
        fs = sorted(str(x) for x in s_.free_symbols)
        print(k, "symbols", fs, "terms", len(v.t), flush=True)
    print("complete", f"{time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
