"""Convention check of the Lean definitions of lane M175 (QS/Defs/Tube.lean, QS/Defs/Levels.lean) and of the stored
jet rows (lean/QS/Data/JetRows*.lean, read from the Lean files themselves) on exact quasisymmetric vacuum fields.

It reuses the series arithmetic and the example fields of swarm/M171/check/convention_check.py (axisymmetric fields in
exact rational arithmetic, a helical field in mpmath), and computes, as the Lean definitions say and from the Taylor
series of chi at a point p0 of the axis only:
  F, G, H, W and the Taylor coefficients of the profile h, w at (1, 0); the constants (QS.profileConstants)
  the arc sigma' = B(sigma), a parallel frame, K (QS.complexCurvature), Q (QS.quadrupole), g (QS.axisG), and the
    s-derivatives Q_j = Q^(j)(0), j = 0..6
  the valuation QS.axisJets (QS.jetVal: 0 I, 1 K, 2 Kbar, 3 1/K, 4 1/Kbar, 5 g, 6 gbar, 7..19 constants,
    20 + 2j Q_j, 21 + 2j conj(Q_j))
  the fibre coefficients QS.fibreCoeff f sigma e1 e2 0 a b (QS.taylorCoeff, the formula of the Lean file) of
    f = chi, F, G, R = H - h(F, G), S = W - w(F, G)
and checks, at s = 0:
  (a) the profile exists to the orders used, h(1, 0) = 0, and (L2) with 4 Im(Kbar g) = w(1, 0)   (QS.LevelTwo, =>)
  (b) every fibre coefficient of R of degree <= 4 and of S of degree <= 3 is zero                (QS.IsLevel 5)
  (c) the 13 rows C3; W11, H03, H12, H21, H30; W12, W21, H04, H13, H22, H31, H40 vanish at axisJets
                                                                                (QS.Hierarchy, QS.GenuineRows, =>)
      and the stored w0 has the value w(1, 0)
  (d) chi_01 = 0, chi_11 = 0; multipole 2 = Q; Kbar^2 c_3 = sextupole; c_4 = octupole           (QS.Multipoles,
      QS.QuadrupoleIsC2), with c_n = 2 chi_0n (QS.multipole)
  (e) F_01 = K and G_01 = g (used by the tests below)
Tests with a changed profile (the field is kept; a formal profile (h~, w~) is another solution of (D); the levels
below the one tested still hold by the argument written at each test, which is not recomputed here):
  (f) w~ = w + e1 (F - 1) + e2 G: level 2 holds, S~_01 = -(e1 K + e2 g) != 0, and it must be
      -12 i (Kbar^2 c_3 - sextupole at the new constants)                                        (QS.Multipoles)
  (g) w~ = w + quadratic in (F - 1, G): level 3 holds, and S~_02 must be -24 i Kbar^2 (c_4 - octupole at the new
      constants)                                                                                 (QS.Multipoles)
  (h) h~(F, 0) = h(F, 0) + (F - 1)^2: level 2 holds, level 3 fails with S_1 = 0, so C3 at the new constants != 0
  (i) h~(F, 0) = h(F, 0) + (F - 1)^3, and w~ = w + a quadratic whose pure coefficient vanishes: level 3 holds, the
      pure coefficient of S_2 is zero, level 4 fails: (W11, H03) at the new constants must not both vanish
  (j) the same at level 5 with (F - 1)^4 and a cubic: (W12, W21, H22) must not all vanish       (QS.GenuineRows, <=)
Negative controls: the same computation with one convention changed must fail on at least one field.

Run: swarm/sw run M175 swarm/M175/check/convention_check.py
"""
import re
import sys
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

import mpmath as mp

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/M171/check"))
import convention_check as cc  # noqa: E402
from convention_check import C, S1, cross, dot, grad  # noqa: E402

CONSTS = "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
ROWS3 = ["C3"]
ROWS4 = ["W11", "H03", "H12", "H21", "H30"]
ROWS5 = ["W12", "W21", "H04", "H13", "H22", "H31", "H40"]
NQ = 7                                               # Q_0 .. Q_6


# ---------------------------------------------------------------------------------------------------------
# the stored rows, from the Lean files
def load_rows():
    rows = {}
    for f in sorted((ROOT / "lean/QS/Data").glob("JetRows*.lean")):
        text = f.read_text()
        chunks = {}
        for m in re.finditer(r"def (\w+)_(\d+) : CPoly :=\s*\[(.*?)\]", text, re.S):
            terms = []
            for kind, c, code in re.findall(r"\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)", m.group(3)):
                terms.append((int(c) if kind == "ofNat" else -int(c) - 1, int(code)))
            chunks[(m.group(1), int(m.group(2)))] = terms
        for m in re.finditer(r"def (\w+) : CPoly := List\.flatten \[(.*?)\]", text):
            terms = []
            for n in m.group(2).split(","):
                base, k = n.strip().rsplit("_", 1)
                terms += chunks[(base, int(k))]
            rows[m.group(1)] = [terms, None]
        for m in re.finditer(r"def (\w+)_den : ℕ := (\d+)", text):
            rows[m.group(1)][1] = int(m.group(2))
    return rows


def row_value(row, x):
    """QS.jetValue: Cert.eval x p / den; digit i (base 256) of a code is the exponent of x i."""
    terms, den = row
    cache = {}

    def power(i, e):
        if (i, e) not in cache:
            r = x[i]
            for _ in range(e - 1):
                r = r * x[i]
            cache[(i, e)] = r
        return cache[(i, e)]
    total = C(0, 0)
    for coef, code in terms:
        prod = C(coef, 0)
        i = 0
        while code:
            e = code & 255
            if e:
                prod = prod * power(i, e)
            code >>= 8
            i += 1
        total = total + prod
    return total * C(Fraction(1, den) if isinstance(x[1].re, Fraction) else mp.mpf(1) / den, 0)


# ---------------------------------------------------------------------------------------------------------
# QS.taylorCoeff, QS.fibreCoeff
def fibre_poly(ser, e1v, e2v, order):
    """The polynomial y -> ser(p0 + y1 e1 + y2 e2) through degree `order`: {(i, j): coefficient of y1^i y2^j}."""
    def pmul(p, q):
        r = {}
        for (a, b), x in p.items():
            for (c_, d_), y in q.items():
                if a + b + c_ + d_ <= order:
                    r[(a + c_, b + d_)] = r.get((a + c_, b + d_), 0) + x * y
        return r
    pows = []
    for i in range(3):
        ps = [{(0, 0): 1}]
        for _ in range(order):
            ps.append(pmul(ps[-1], {(1, 0): e1v[i], (0, 1): e2v[i]}))
        pows.append(ps)
    out = {}
    for k, v in ser.c.items():
        if sum(k) > order:
            continue
        for ij, x in pmul(pmul(pows[0][k[0]], pows[1][k[1]]), pows[2][k[2]]).items():
            out[ij] = out.get(ij, 0) + x * v
    return out


def ipow(sign, k):
    """(sign * i)^k."""
    base = [C(1, 0), C(0, 1), C(-1, 0), C(0, -1)][k % 4]
    return base if sign == 1 or k % 2 == 0 else -base


def taylor_coeff(poly, a, b, conv):
    """QS.taylorCoeff g a b, the formula of the Lean file; the partial derivative of order (m, n) of g at 0 is
    m! n! times the coefficient of y1^m y2^n."""
    total = C(0, 0)
    for p2 in range(a + 1):
        p1 = a - p2
        for q2 in range(b + 1):
            q1 = b - q2
            m, n = p1 + q1, p2 + q2
            d = poly.get((m, n), 0) * (factorial(m) * factorial(n))
            total = total + ipow(-1, p2) * ipow(1, q2) * C(d, 0) * (comb(a, p2) * comb(b, q2))
    return total * C(conv(Fraction(1, 2 ** (a + b) * factorial(a) * factorial(b))), 0)


# ---------------------------------------------------------------------------------------------------------
def constants(h, w, conv):
    """QS.profileConstants (without dl): derivatives of h and of L = log(w / w0) at (1, 0), from the derivatives
    h[(a, b)], w[(a, b)] through order 3 of w."""
    w0 = w[(0, 0)]

    def mul2(p, q, order=3):
        r = {}
        for (a, b), x in p.items():
            for (c_, d_), y in q.items():
                if a + b + c_ + d_ <= order:
                    r[(a + c_, b + d_)] = r.get((a + c_, b + d_), 0) + x * y
        return r
    v = {ab: val / w0 / (factorial(ab[0]) * factorial(ab[1])) for ab, val in w.items() if ab != (0, 0)}
    v2 = mul2(v, v)
    v3 = mul2(v2, v)
    Lc = {}
    for ab in [(a, b) for a in range(4) for b in range(4 - a)]:
        Lc[ab] = (v.get(ab, 0) - v2.get(ab, 0) * conv(Fraction(1, 2)) + v3.get(ab, 0) * conv(Fraction(1, 3))) \
            * factorial(ab[0]) * factorial(ab[1])
    return dict(hF=h[(1, 0)], hFF=h[(2, 0)], hFFF=h[(3, 0)], hFFFF=h[(4, 0)],
                omF=Lc[(1, 0)], omG=Lc[(0, 1)], lFF=Lc[(2, 0)], lFG=Lc[(1, 1)], lGG=Lc[(0, 2)],
                mFFF=Lc[(3, 0)], mFFG=Lc[(2, 1)], mFGG=Lc[(1, 2)], mGGG=Lc[(0, 3)])


def field_data(chi, conv, is_zero):
    """What depends on the field only."""
    B = grad(chi)
    F = dot(B, B)                                    # QS.fieldF
    dF = grad(F)
    G = dot(B, dF)                                   # QS.fieldG
    dG = grad(G)
    H = dot(B, dG)                                   # QS.fieldH
    W = dot(cross(dF, dG), B)                        # QS.fieldW
    along = lambda f: dot(B, grad(f))                # d/ds along sigma' = B(sigma)
    fm4, G4 = (F - 1).trunc(4), G.trunc(4)
    basis = {(a, b): (fm4.pw(a) * G4.pw(b)).trunc(4) for a in range(5) for b in range(5 - a)}

    def profile(target, order):
        idx = [(a, b) for a in range(order + 1) for b in range(order + 1 - a)]
        from itertools import product
        monos = [k for k in product(range(order + 1), repeat=3) if sum(k) <= order]
        rws = [[basis[ab].c.get(k, 0) for ab in idx] for k in monos]
        rhs = [target.c.get(k, 0) for k in monos]
        x, resid = cc.solve_exact_or_ls(rws, rhs, len(idx), is_zero)
        return {ab: v * factorial(ab[0]) * factorial(ab[1]) for ab, v in zip(idx, x)}, resid
    h, rh = profile(H.trunc(4), 4)
    w, rw = profile(W.trunc(3), 3)
    Tj = [B]
    for _ in range(NQ - 1):
        Tj.append([along(c) for c in Tj[-1]])
    T = [S1([Tj[j][i].at0() * conv(Fraction(1, factorial(j))) for j in range(NQ)]) for i in range(3)]
    DB = [[B[b].d(a) for b in range(3)] for a in range(3)]      # DB[a][b] = d_a B_b
    Mj = [DB]
    for _ in range(NQ - 1):
        Mj.append([[along(c) for c in row] for row in Mj[-1]])
    M = [[S1([Mj[j][a][b].at0() * conv(Fraction(1, factorial(j))) for j in range(NQ)]) for b in range(3)]
         for a in range(3)]
    return dict(chi=chi, F=F, G=G, H=H, W=W, h=h, w=w, rh=rh, rw=rw, T=T, M=M, basis=basis)


def analyse(name, fd, e1_0, conv, is_zero, rows, control=None, verbose=True):
    out = []
    say = out.append
    ok = True
    big = (lambda v: v != 0) if conv(Fraction(1, 2)) == Fraction(1, 2) else (lambda v: v > mp.mpf(10) ** (-10))

    def size(value):
        return value.size() if isinstance(value, C) else abs(value)

    def shown(value):
        s = size(value)
        return "0" if s == 0 else mp.nstr(mp.mpf(s.numerator) / s.denominator if isinstance(s, Fraction) else s, 5)

    def check(label, value):
        nonlocal ok
        good = is_zero(value)
        ok = ok and good
        say(f"    {'ok  ' if good else 'FAIL'} {label}: |value| = {shown(value)}")

    def check_nonzero(label, value):
        nonlocal ok
        good = big(size(value))
        ok = ok and good
        say(f"    {'ok  ' if good else 'FAIL'} {label}: |value| = {shown(value)} (must not be zero)")

    F, G, H, W, chi = fd["F"], fd["G"], fd["H"], fd["W"], fd["chi"]
    h, w = dict(fd["h"]), dict(fd["w"])
    if control == "W sign":
        W = -W
        w = {k: -v for k, v in w.items()}
    T, M = fd["T"], fd["M"]
    check("|B(p0)|^2 = 1", F.at0() - 1)
    check("H = h(F, G) through degree 4 (residual of the linear system)", fd["rh"])
    check("W = w(F, G) through degree 3 (residual of the linear system)", fd["rw"])
    check("h(1, 0) = 0", h[(0, 0)])
    w0 = w[(0, 0)]
    consts = constants(h, w, conv)
    if control == "omF, omG swapped":
        consts["omF"], consts["omG"] = consts["omG"], consts["omF"]

    # ---- the arc, the frame, K, Q, g (as swarm/M171/check/convention_check.py, to higher order in s)
    Tp = [c.der() for c in T]

    def vdot(a, b):
        return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

    def vcross(a, b):
        return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    e1 = [S1([e1_0[i]] + [0] * (NQ - 1)) for i in range(3)]
    for _ in range(NQ):                              # Picard iteration for e1' = -<T', e1> T
        k1 = vdot(Tp, e1)
        e1 = [S1((-(k1 * T[i])).integ(e1_0[i], conv).a[:NQ]) for i in range(3)]
    e2 = vcross(T, e1)                               # e2 = T x e1
    if control == "frame orientation":
        e2 = [-c for c in e2]
    check("<T, e1> = 0 and |e1| = 1 at p0", abs(vdot(T, e1).a[0]) + abs(vdot(e1, e1).a[0] - 1))
    k1, k2 = vdot(Tp, e1), vdot(Tp, e2)
    K = S1([C(k1.a[j], k2.a[j]) for j in range(len(k1))])       # QS.complexCurvature

    def Mq(a, b):                                    # <DB(sigma) a, b>
        t = None
        for i in range(3):
            for j in range(3):
                term = a[i] * M[i][j] * b[j]
                t = term if t is None else t + term
        return t
    q_re = (Mq(e1, e1) - Mq(e2, e2)) * conv(Fraction(1, 4))
    q_im = (Mq(e1, e2) + Mq(e2, e1)) * conv(Fraction(1, 4))
    if control == "Q conjugate":
        q_im = -q_im
    Q = S1([C(q_re.a[j], q_im.a[j]) for j in range(NQ)])        # QS.quadrupole
    g = K.der() + (K.conj() * Q) * 2                            # QS.axisG
    if control == "g = K'":
        g = K.der()
    K0, g0 = K.a[0], g.a[0]
    Qs = [Q.a[j] * (1 if control == "Q_j Taylor coefficients" else factorial(j)) for j in range(NQ)]
    say(f"  K(0) = {K0}, g(0) = {g0}, Q(0) = {Qs[0]}, Q'(0) = {Qs[1]}, w(1,0) = {shown(w0)}")

    # ---- (a) (L2)
    lhs, rhs = g.der(), K * C(consts["hF"]) - (g.conj() * Q) * 2
    for j in range(2):
        check(f"(L2) g' = h_F K - 2 conj(g) Q, coefficient of s^{j}", lhs.a[j] - rhs.a[j])
    check("(L2) 4 Im(conj(K) g) = w(1, 0)", 4 * (K0.conj() * g0).im - w0)

    # ---- QS.axisJets
    def jets(cs):
        x = [C(0, 1), K0, K0.conj(), K0.inv(), K0.conj().inv(), g0, g0.conj()] + [C(cs[k]) for k in CONSTS]
        if control == "K, Kbar exchanged":
            x[1], x[2], x[3], x[4] = x[2], x[1], x[4], x[3]
        for q in Qs:
            x += [q, q.conj()]
        return x
    x = jets(consts)
    val = lambda r, xx=None: row_value(rows[r], x if xx is None else xx)

    # ---- fibre coefficients
    e1v, e2v = [c.a[0] for c in e1], [c.a[0] for c in e2]
    swap = control == "zeta, zetabar exchanged"

    def fc(ser, order):
        poly = fibre_poly(ser, e1v, e2v, order)
        return lambda a, b: taylor_coeff(poly, b, a, conv) if swap else taylor_coeff(poly, a, b, conv)

    def residual(target, prof, order):
        r = target.trunc(order)
        for (a, b), v in prof.items():
            if a + b <= order:
                r = r - fd["basis"][(a, b)].trunc(order) * (v * conv(Fraction(1, factorial(a) * factorial(b))))
        return r
    chi_c = fc(chi, 4)
    two = 1 if control == "c_n = chi_0n" else 2
    c2, c3, c4 = chi_c(0, 2) * two, chi_c(0, 3) * two, chi_c(0, 4) * two     # QS.multipole
    F01, G01 = fc(F, 1)(0, 1), fc(G, 1)(0, 1)
    R_c, S_c = fc(residual(H, h, 4), 4), fc(residual(W, w, 3), 3)

    # ---- (b) level 5
    check("level 5: every fibre coefficient of R of degree <= 4",
          max(R_c(a, b).size() for a in range(5) for b in range(5 - a)))
    check("level 5: every fibre coefficient of S of degree <= 3",
          max(S_c(a, b).size() for a in range(4) for b in range(4 - a)))
    # ---- (c) the rows
    check("stored w0 at axisJets = w(1, 0)", val("w0") - w0)
    for r in ROWS3 + ROWS4 + ROWS5:
        check(f"row {r} at axisJets", val(r))
    # ---- (d) the multipoles
    check("chi_01 = 0", chi_c(0, 1))
    check("chi_11 = 0", chi_c(1, 1))
    check("multipole 2 = Q (QuadrupoleIsC2)", c2 - Qs[0])
    Kb2 = K0.conj() * K0.conj()
    check("Kbar^2 c_3 = sextupole at axisJets", Kb2 * c3 - val("sextupole"))
    check("c_4 = octupole at axisJets", c4 - val("octupole"))
    # ---- (e)
    check("F_01 = K", F01 - K0)
    check("G_01 = g", G01 - g0)

    # ---- tests with a changed profile
    def changed(dh=None, dw=None):
        """The constants and the residual S~ for h~(F, 0) = h(F, 0) + sum dh[n] (F - 1)^n and
        w~ = w + sum dw[(a, b)] (F - 1)^a G^b."""
        h2, w2 = dict(h), dict(w)
        for n, e in (dh or {}).items():
            h2[(n, 0)] = h2[(n, 0)] + e * factorial(n)
        for (a, b), e in (dw or {}).items():
            w2[(a, b)] = w2[(a, b)] + e * factorial(a) * factorial(b)
        cs = constants(h2, w2, conv)
        if control == "omF, omG swapped":
            cs["omF"], cs["omG"] = cs["omG"], cs["omF"]
        return jets(cs), fc(residual(W, w2, 3), 3)

    def null_real(zs):
        """Real e (not zero) with sum e_k z_k = 0, for three complex numbers: the cross product of Re and Im."""
        re, im = [z.re for z in zs], [z.im for z in zs]
        return [re[1] * im[2] - re[2] * im[1], re[2] * im[0] - re[0] * im[2], re[0] * im[1] - re[1] * im[0]]
    I12, I24 = C(0, -12), C(0, -24)
    q = lambda a, b: conv(Fraction(a, b))
    # (f) level 2 holds: w~ - w has fibre order 1 and vanishes on the axis; h~ - h = O((F-1) G, G^2), fibre order 2
    for e1_, e2_ in ((q(1, 1), q(0, 1)), (q(0, 1), q(1, 1)), (q(2, 3), q(-5, 7))):
        xx, S2 = changed(dw={(1, 0): e1_, (0, 1): e2_})
        check_nonzero(f"(f) w~ = w + {e1_} (F-1) + {e2_} G: S~_01", S2(0, 1))
        check("    S~_01 = -12 i (Kbar^2 c_3 - sextupole)", S2(0, 1) - I12 * (Kb2 * c3 - val("sextupole", xx)))
    # (g) level 3 holds: w~ - w has fibre order 2; h~ - h = O(3) by (D)
    for es in ((q(1, 1), q(0, 1), q(0, 1)), (q(0, 1), q(1, 1), q(0, 1)), (q(0, 1), q(0, 1), q(1, 1)),
               (q(3, 4), q(-2, 5), q(7, 3))):
        xx, S2 = changed(dw={(2, 0): es[0], (1, 1): es[1], (0, 2): es[2]})
        check_nonzero(f"(g) w~ = w + {es[0]} (F-1)^2 + {es[1]} (F-1) G + {es[2]} G^2: S~_02", S2(0, 2))
        check("    S~_02 = -24 i Kbar^2 (c_4 - octupole)", S2(0, 2) - I24 * Kb2 * (c4 - val("octupole", xx)))
        check("    S~_01 = 0 (level 3 kept)", S2(0, 1))
    # (h) h~ = h + (F-1)^2 exp(L(F, G) - L(F, 0)): R~ has fibre order 2, R~_02 = -K^2: level 3 fails, S unchanged
    xx, _ = changed(dh={2: q(1, 1)})
    check_nonzero("(h) h~(F,0) = h(F,0) + (F-1)^2: C3 at the new constants", val("C3", xx))
    say(f"        C3 = {val('C3', xx)};  R~_02 = -K^2 = {-(K0 * K0)},  R~_11 = -2 K Kbar = {-(K0 * K0.conj()) * 2}")
    # (i) level 4 from level 3
    xx, _ = changed(dh={3: q(1, 1)})
    v11, v03 = val("W11", xx), val("H03", xx)
    check_nonzero("(i) h~(F,0) = h(F,0) + (F-1)^3: max(|W11|, |H03|) at the new constants", max(v11.size(), v03.size()))
    say(f"        W11 = {v11}, H03 = {v03};  R~_03 = -K^3 = {-(K0 * K0 * K0)}")
    es = null_real([K0 * K0, K0 * g0, g0 * g0])
    xx, S2 = changed(dw={(2, 0): es[0], (1, 1): es[1], (0, 2): es[2]})
    check("(i) w~ = w + a quadratic with zero pure coefficient: S~_02", S2(0, 2))
    check("    c_4 = octupole at the new constants", c4 - val("octupole", xx))
    check_nonzero("    S~_11", S2(1, 1))
    v11, v03 = val("W11", xx), val("H03", xx)
    check_nonzero("    max(|W11|, |H03|) at the new constants", max(v11.size(), v03.size()))
    say(f"        W11 = {v11}, H03 = {v03};  S~_11 = {S2(1, 1)}")
    # (j) level 5 from level 4
    xx, _ = changed(dh={4: q(1, 1)})
    vs = [val(r, xx) for r in ("W12", "W21", "H22")]
    check_nonzero("(j) h~(F,0) = h(F,0) + (F-1)^4: max(|W12|, |W21|, |H22|) at the new constants",
                  max(v.size() for v in vs))
    say(f"        W12 = {vs[0]}, W21 = {vs[1]}, H22 = {vs[2]};  R~_22 = -6 (K Kbar)^2 = "
        f"{-(K0 * K0.conj()) * (K0 * K0.conj()) * 6}")
    for lead in (0, 1):                              # two cubics with zero pure coefficient
        zs = [K0 * K0 * K0, K0 * K0 * g0, K0 * g0 * g0, g0 * g0 * g0][lead:lead + 3]
        es = [0] * lead + null_real(zs) + [0] * (1 - lead)
        xx, S2 = changed(dw={(3, 0): es[0], (2, 1): es[1], (1, 2): es[2], (0, 3): es[3]})
        check(f"(j) w~ = w + cubic {lead} with zero pure coefficient: S~_03", S2(0, 3))
        check_nonzero("    S~_12", S2(1, 2))
        vs = [val(r, xx) for r in ("W12", "W21", "H22")]
        check_nonzero("    max(|W12|, |W21|, |H22|) at the new constants", max(v.size() for v in vs))
        say(f"        W12 = {vs[0]}, W21 = {vs[1]}, H22 = {vs[2]};  S~_12 = {S2(1, 2)}")
    if verbose:
        print(f"== {name}" + (f"   [negative control: {control}]" if control else ""))
        print("\n".join(out))
    return ok


def main():
    rows = load_rows()
    print("stored rows:", {k: (len(v[0]), v[1]) for k, v in rows.items()})
    F_ = Fraction
    ex = dict(conv=lambda q: q, is_zero=lambda v: (v.size() if isinstance(v, C) else v) == 0, rows=rows)
    tol = mp.mpf(10) ** (-30)
    nm = dict(conv=lambda q: mp.mpf(q.numerator) / q.denominator,
              is_zero=lambda v: (v.size() if isinstance(v, C) else abs(v)) < tol, rows=rows)
    cases = [("A0 axisymmetric, chi = phi + z log R, the field of the Lean witnesses; e1(0) = (-1,0,0)",
              (F_(0), F_(1), 0, 0), [F_(-1), F_(0), F_(0)]),
             ("A2 axisymmetric, al=1/3, nu=1/2, be=1/5, ep=-1/7; e1(0) = (3/5,0,4/5)",
              (F_(1, 3), F_(1, 2), F_(1, 5), F_(-1, 7)), [F_(3, 5), F_(0), F_(4, 5)]),
             ("A3 axisymmetric, al=-2, nu=-3/4, be=1/2, ep=1/9; e1(0) = (5/13,0,-12/13)",
              (F_(-2), F_(-3, 4), F_(1, 2), F_(1, 9)), [F_(5, 13), F_(0), F_(-12, 13)])]
    results, data = [], {}
    for name, par, e1 in cases:
        data[name] = field_data(cc.axisymmetric_chi(*par, N=8), ex["conv"], ex["is_zero"])
        results.append(analyse(name, data[name], e1, **ex))
        sys.stdout.flush()
    hel = []
    for eps, k in (("0.6", "1"), ("0.35", "1.7")):
        chi, r0, b, Tax = cc.helical_chi(eps, k, N=8)
        rad = [mp.mpf(1), mp.mpf(0), mp.mpf(0)]
        oth = [Tax[1] * rad[2] - Tax[2] * rad[1], Tax[2] * rad[0] - Tax[0] * rad[2], Tax[0] * rad[1] - Tax[1] * rad[0]]
        ca, sa = mp.cos(mp.mpf("0.7")), mp.sin(mp.mpf("0.7"))
        e1 = [ca * rad[i] + sa * oth[i] for i in range(3)]
        fd = field_data(chi, nm["conv"], nm["is_zero"])
        hel.append((fd, e1))
        results.append(analyse(f"B helical, eps={eps}, k={k}: r0 = {mp.nstr(r0, 15)}, b = {mp.nstr(b, 15)}; "
                               f"mpmath {mp.mp.dps} digits, zero means < 1e-30, nonzero means > 1e-10", fd, e1, **nm))
        sys.stdout.flush()
    print()
    print("negative controls (each must FAIL on at least one field):")
    neg = []
    for control in ("frame orientation", "Q conjugate", "W sign", "omF, omG swapped", "g = K'",
                    "Q_j Taylor coefficients", "K, Kbar exchanged", "zeta, zetabar exchanged", "c_n = chi_0n"):
        a = analyse("A2", data[cases[1][0]], cases[1][2], control=control, verbose=False, **ex)
        bneg = analyse("B", hel[0][0], hel[0][1], control=control, verbose=False, **nm)
        print(f"  control '{control}': axisymmetric A2 {'passes (!)' if a else 'fails'}, "
              f"helical B {'passes (!)' if bneg else 'fails'}")
        neg.append(a and bneg)
    print()
    if all(results) and not any(neg):
        print("ALL CHECKS PASS; every negative control fails on at least one field")
        return 0
    print("CHECK FAILED" if not all(results) else "A NEGATIVE CONTROL PASSES ON BOTH FIELDS")
    return 1


if __name__ == "__main__":
    sys.exit(main())
