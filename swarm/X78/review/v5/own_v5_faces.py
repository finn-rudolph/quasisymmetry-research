"""Verdict-5 reading referee: own recomputation of the exact faces behind bounded_speed_divisor.md (speed_corner.py)
and logarithmic_unbounded.md (logarithmic_faces.py), from the raw rows only (loader of review/cont/wall/own_engine.py;
Laurent arithmetic and Frenet dictionary of review/v5/own_logjets.py, re-derived from X64 polys/README, level 2).

Parts (argument):
  bounded : bounded-spin rows (z bounded, D x = h - x^2 + b T^2 z): the normalized T^0 faces of C3, W11, W30, W31;
            C, N spin-free; W, P affine in spin; the linearization table at x = 1, l = R (R = 1, 2); the R = 2 trace;
            the C row's l-jets (only l0, l1); the sub-square-root spin part of P - 35W/4 at general (x, l);
            the trace's spin part on the varying baseline l = 2x (all jets).
  sqrt    : rows in Z = T z (D x = h - x^2 + b T Z): first nonzero layers (the Laurent bounds -4, -3, -4, -3);
            the square-root-spin faces at x = h = 1 as differential polynomials in L(v), B(v) with D = -(L/2) d/dv;
            profile and beta independence at hFF = 9 - omF - 2 omG; parity in B; the linearizations; the cubic.
  xpole   : z eliminated by level two (beta = 1): the (T-exponent, x-jet degree) support of C3.
  parity  : the raw rows are T-parity homogeneous (bounded-spin rows are polynomials in T^2 after normalization).
  wfaces  : unbounded spin, all layers (T-exponent i, spin-jet degree j) of C3, W11, W30, W31 (no truncation, beta = 1);
            the faces for 1 < w < 2, w = 2, 0 < w < 1; then the residue eliminations of logarithmic_unbounded.md
            lines 13-37, redone on these faces.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sympy as sp  # noqa: E402
from flint import fmpq, fmpq_mpoly_ctx  # noqa: E402
from own_logjets import Lau, frenet, row_info, evaluate, load_raw, polarized, PROF  # noqa: E402

RAW = load_raw()
POL = polarized(RAW)
FOUR = ("C3", "L4_W11", "W30", "W31")
NJ = 9


def jet_ring(extra, stems):
    names = ["b", "h"] + extra + [f"{s}{k}" for s in stems for k in range(NJ)] + PROF
    Rg = fmpq_mpoly_ctx.get(tuple(names))
    return Rg, dict(zip(names, Rg.gens())), names


def make_D(L, G, names, shift_stems, slope):
    """D on Laurent dicts: D(c T^e) = (Dc) T^e - e c l0/2 T^e; D shifts the jets of shift_stems;
    slope = (offset, poly) adds (dc/dx0) * (h - x0^2) at T^e and (dc/dx0) * poly at T^(e+offset)."""
    idx = {nm: i for i, nm in enumerate(names)}
    zero = G["b"] * 0

    def D(s):
        res = {}
        for e, c in s.items():
            d0 = -e * c * G["l0"] / 2
            for st in shift_stems:
                for k in range(NJ - 1):
                    dc = c.derivative(idx[f"{st}{k}"])
                    if dc:
                        d0 += dc * G[f"{st}{k+1}"]
            if slope is not None:
                cx = c.derivative(idx["x0"])
                if cx:
                    d0 += cx * (G["h"] - G["x0"] ** 2)
                    res = L.add(res, {e + slope[0]: cx * slope[1]})
            if d0:
                res = L.add(res, {e: d0})
        return res
    return D


def rows_on(L, x, l, z, G, D, one, top, keys=FOUR, hF=None):
    val = frenet(L, x, l, z, G["b"], D, one)
    prof = {p: G[p] for p in PROF}
    prof["hF"] = G["h"] if hF is None else hF
    out = {}
    for key in keys:
        groups, mrow, mneg = row_info(RAW, POL[key])
        out[key] = (mrow, evaluate(L, val, prof, groups, one, top if top is not None else 10 ** 6))
    return out


def to_sym(p, names, syms):
    out = 0
    for ex, c in p.to_dict().items():
        t = sp.Rational(int(c.p), int(c.q))
        for n, e in zip(names, ex):
            if e:
                t *= syms[n] ** e
        out += t
    return out


def part_bounded():
    Rg, G, names = jet_ring([], "xlz")
    one = Rg.constant(1)
    syms = {n: sp.Symbol(n) for n in names}
    faces = {}
    for key in FOUR:
        groups, mrow, mneg = row_info(RAW, POL[key])
        L = Lau(mrow + 3 + mneg, Rg.constant(0))
        D = make_D(L, G, names, "lz", (2, G["b"] * G["z0"]))
        r = rows_on(L, {0: G["x0"]}, {0: G["l0"]}, {0: G["z0"]}, G, D, one, mrow + 3, (key,))[key][1]
        e0 = min(r)
        faces[key] = to_sym(r[e0], names, syms)
        print(key, "bounded-spin normalized face at T^%d" % e0, flush=True)
    x0, h, b = syms["x0"], syms["h"], syms["b"]
    zj = [syms[f"z{k}"] for k in range(NJ)]
    lj = [syms[f"l{k}"] for k in range(NJ)]
    C, W, P, N = (faces[k] for k in FOUR)
    for nm, f in (("C", C), ("N", N)):
        assert not (f.free_symbols & set(zj)), nm
    for nm, f in (("W", W), ("P", P)):
        assert sp.Poly(f, *zj).total_degree() <= 1, nm
    print("T^0 faces: C, N free of spin jets; W, P affine in spin jets", flush=True)
    print("l-jets in C:", sorted(map(str, C.free_symbols & set(lj))), " coefficient of l1:",
          sp.factor(sp.diff(C, lj[1])), flush=True)
    r, eps = sp.symbols("r eps")
    for R in (1, 2):
        base = {x0: 1, h: 1}
        lin_l = {lj[0]: R + eps, **{lj[k]: eps * (-sp.Rational(R, 2) * r) ** k for k in range(1, NJ)}}
        cz = {lj[0]: R, **{lj[k]: 0 for k in range(1, NJ)}}
        zs = {zj[k]: (-sp.Rational(R, 2) * r) ** k * eps for k in range(NJ)}
        out = []
        for nm, f in (("C", C), ("N", N)):
            g = sp.expand(f.subs(base).subs(lin_l, simultaneous=True))
            out.append((nm + "_l", sp.factor(g.coeff(eps, 1))))
        for nm, f in (("W", W), ("P", P)):
            g = sp.expand(f.subs(base).subs(cz, simultaneous=True).subs(zs, simultaneous=True))
            out.append((nm + "_z", sp.factor(g.coeff(eps, 1))))
        print("R=%d linearizations (r = d/dv, D = -(R/2) d/dv):" % R, out, flush=True)
    W2 = sp.expand(W.subs({x0: 1, h: 1, lj[0]: 2, **{lj[k]: 0 for k in range(1, NJ)}}))
    spin = sum(W2.coeff(zj[k]) * zj[k] for k in range(NJ))
    print("R=2 trace at x=1, l=2: spin part", sp.factor(spin), "(z1 - z2 is -z'' - z'), constant part",
          sp.factor(sp.expand(W2 - spin)), flush=True)
    # sub-square-root: spin part of P - 35 W/4 at general jets; trace spin part on l = 2x (all jets)
    comb = sp.expand(P - sp.Rational(35, 4) * W)
    cspin = sum(sp.expand(comb).coeff(zj[k]) * zj[k] for k in range(NJ))
    print("spin part of P - 35W/4 (general x0, l-jets):", sp.factor(cspin), flush=True)
    # x-jets on the slope: x1 = h - x0^2, x_{k+1} = d/dx0(x_k) * (h - x0^2); here D x0 is already substituted.
    xs = [x0]
    for k in range(1, NJ):
        xs.append(sp.expand(sp.diff(xs[-1], x0) * (h - x0 ** 2)))
    on2x = {lj[k]: 2 * xs[k] for k in range(NJ)}
    wspin = sum(sp.expand(W).coeff(zj[k]) * zj[k] for k in range(NJ))
    print("trace spin part on l = 2x (all l-jets = 2 D^k x):", sp.factor(sp.expand(wspin.subs(on2x, simultaneous=True))),
          flush=True)
    print("P - 35W/4 spin part on l = 2x:", sp.factor(sp.expand(cspin.subs(on2x, simultaneous=True))), flush=True)
    print("C on l = 2x:", sp.factor(sp.expand(C.subs(on2x, simultaneous=True))), flush=True)


def part_sqrt():
    Rg, G, names = jet_ring(["x0"], "lZ")
    one = Rg.constant(1)
    syms = {n: sp.Symbol(n) for n in names}
    faces = {}
    for key in FOUR:
        groups, mrow, mneg = row_info(RAW, POL[key])
        # Q_j has exponents down to -(j+1) here, so no truncation (the prefix caps of evaluate assume Q's >= 0).
        L = Lau(10 ** 6, Rg.constant(0))
        D = make_D(L, G, names, "lZ", (1, G["b"] * G["Z0"]))
        r = rows_on(L, {0: G["x0"]}, {0: G["l0"]}, {-1: G["Z0"]}, G, D, one, None, (key,))[key][1]
        e0 = min(r)
        faces[key] = to_sym(r[e0], names, syms)
        print(key, "Z-variables: first nonzero layer T^%d (nominal %d)" % (e0, mrow), flush=True)
    # q^0 face: x = h = 1, D = -(L/2) d/dv on functions L(v), B(v) (B = [q^0] Z, amplitude)
    v = sp.Symbol("v")
    Lf, Bf = sp.Function("L")(v), sp.Function("B")(v)
    lj = [Lf]
    zj = [Bf]
    for k in range(1, NJ):
        lj.append(sp.expand(-Lf / 2 * sp.diff(lj[-1], v)))
        zj.append(sp.expand(-Lf / 2 * sp.diff(zj[-1], v)))
    sub = {syms["x0"]: 1, syms["h"]: 1, syms["hFF"]: 9 - syms["omF"] - 2 * syms["omG"]}
    sub.update({syms[f"l{k}"]: lj[k] for k in range(NJ)})
    sub.update({syms[f"Z{k}"]: zj[k] for k in range(NJ)})
    F = {}
    for key in FOUR:
        F[key] = sp.expand(faces[key].subs(sub, simultaneous=True))
        free = sorted(map(str, F[key].free_symbols - {v}))
        print(key, "square-root face: free symbols besides v:", free, flush=True)
    C, W, P, N = (F[k] for k in FOUR)
    # parity in B: B -> -B
    for nm, f in (("C", C), ("W", W), ("P", P), ("N", N)):
        g = sp.expand(f.subs(Bf, -Bf).doit())
        par = "even" if sp.expand(g - f) == 0 else ("odd" if sp.expand(g + f) == 0 else "mixed")
        print(nm, "parity in the B-jets:", par, flush=True)
    eps, r, beta0, lam = sp.symbols("eps r b0 lam")
    E = sp.exp(r * v)

    def lin(f, which):
        if which == "L":
            g = f.subs({Lf: 2 + eps * E, Bf: 0}).doit()
        else:
            g = f.subs({Lf: 2, Bf: eps * E}).doit()
        return sp.factor(sp.simplify(sp.diff(g, eps).subs(eps, 0) / E))
    cl = lin(C, "L")
    wb, pb = lin(W, "B"), lin(P, "B")
    print("C linearization in dL (at L=2, B=0):", cl, flush=True)
    print("W, P linearizations in dB:", wb, pb, " ratio P/W:", sp.simplify(pb / wb), flush=True)
    print("C linear part in B (should be 0):", lin(C, "B"), "; W linear part in L (should be 0):", lin(W, "L"),
          flush=True)
    c_const = sp.expand(C.subs({Lf: 2, Bf: beta0}).doit())
    print("C on constant L=2, B=b0:", sp.factor(c_const), flush=True)
    cl0 = cl.subs(r, 0)
    dL = sp.factor(-c_const.coeff(beta0, 2) / cl0)
    print("so [p^2d](L-2) = %s * b0^2" % dL, flush=True)
    sub3 = {Lf: 2 + dL * lam ** 2 * beta0 ** 2, Bf: lam * beta0}
    w3 = sp.expand(W.subs(sub3).doit())
    m3 = sp.expand((P - sp.simplify(pb / wb) * W).subs(sub3).doit())
    wn = wb / (r * (1 - r))
    print("normalized (W linear part = r(1-r)): W cubic", sp.factor(w3.coeff(lam, 3) / wn),
          " (P - ratio*W) cubic", sp.factor(m3.coeff(lam, 3) / wn), flush=True)


def part_xpole():
    Rg, G, names = jet_ring([], "xl")
    one = Rg.constant(1)
    out = []
    groups, mrow, mneg = row_info(RAW, POL["C3"])
    L = Lau(10 ** 6, Rg.constant(0))
    D = make_D(L, G, names, "xl", None)
    G1 = dict(G)
    G1["b"] = one
    z = {-2: G["x1"] - G["h"] + G["x0"] ** 2}
    val = frenet(L, {0: G["x0"]}, {0: G["l0"]}, z, one, D, one)
    prof = {p: G[p] for p in PROF}
    prof["hF"] = G["h"]
    s = evaluate(L, val, prof, groups, one, 10 ** 6)
    xi = [names.index(f"x{k}") for k in range(NJ)]
    sup = {}
    for e, c in s.items():
        for ex, q in c.to_dict().items():
            dx = sum(ex[i] for i in xi)
            sup.setdefault((e, dx), {})[ex] = q
    emin = min(e for e, _ in sup)
    dmax = max(d for _, d in sup)
    print("C3 with z = k (Dx - h + x^2), beta = 1: min T-exponent", emin, " max x-jet degree", dmax, flush=True)
    top = Rg.from_dict(sup.get((emin, dmax), {}))
    print("joint (T^%d, x-degree %d) part:" % (emin, dmax), top, flush=True)
    print("monomials at T^%d:" % emin, sorted(d for e, d in sup if e == emin), "; at x-degree %d:" % dmax,
          sorted(e for e, d in sup if d == dmax), flush=True)


def part_wfaces():
    Rg, G, names = jet_ring([], "xlz")
    one = Rg.constant(1)
    syms = {n: sp.Symbol(n) for n in names}
    zi = [names.index(f"z{k}") for k in range(NJ)]
    layers = {}
    for key in FOUR:
        groups, mrow, mneg = row_info(RAW, POL[key])
        L = Lau(10 ** 6, Rg.constant(0))
        D = make_D(L, G, names, "xlz", None)
        val = frenet(L, {0: G["x0"]}, {0: G["l0"]}, {0: G["z0"]}, one, D, one)
        prof = {p: G[p] for p in PROF}
        prof["hF"] = G["h"]
        s = evaluate(L, val, prof, groups, one, 10 ** 6)
        lay = {}
        for e, c in s.items():
            for ex, q in c.to_dict().items():
                j = sum(ex[i] for i in zi)
                lay.setdefault((e, j), {})[ex] = q
        layers[key] = {k: Rg.from_dict(t) for k, t in lay.items()}
        print(key, "layers (T-exp, spin degree):", len(lay), flush=True)

    def face(key, w):
        lw = layers[key]
        low = min(i - w * j for i, j in lw)
        return sorted(k for k in lw if k[0] - w * k[1] == low)
    F, slow = {}, {}
    for key in FOUR:
        mid = face(key, sp.Rational(3, 2))
        assert len(mid) == 1 and set(mid) == set(face(key, 1)) & set(face(key, 2)), key
        crit = face(key, 2)
        sub_ = face(key, sp.Rational(1, 2))
        assert len(sub_) == 1 and set(sub_) == set(face(key, 0)) & set(face(key, 1)), key
        print(key, "1<w<2 face", mid, " w=2 face", crit, " 0<w<1 face", sub_, flush=True)
        F[key] = (mid[0], crit)
        slow[key] = to_sym(layers[key][sub_[0]], names, syms)
    X, h, Bs, Ls, p = sp.symbols("X h B L p")
    xj = [syms[f"x{k}"] for k in range(NJ)]
    lj = [syms[f"l{k}"] for k in range(NJ)]
    zj = [syms[f"z{k}"] for k in range(NJ)]
    # sub-square-root: spin-linear face; P - 35W/4 at general jets, trace on l = 2x
    comb = sp.factor(sp.expand(slow["W30"] - sp.Rational(35, 4) * slow["L4_W11"]))
    print("0<w<1: P - 35W/4 spin-linear face:", comb, flush=True)
    # residue fields on the w = 2 face (B = res(t z), beta = 1), x-jets by dX = h - X^2 + B
    P_, dP, ddP = sp.symbols("P dP ddP")
    fields = {}
    for key in FOUR:
        (i0, j0), crit = F[key]
        f = 0
        for (i, j) in crit:
            f += Bs ** (j - j0) * to_sym(layers[key][(i, j)], names, syms)
        fields[key] = sp.expand(f.subs(zj[0], 1))
    # Find the combination of C and W giving 13XP - 5X^2 + h + 5B (lane line 20-22)
    a1, a2 = sp.symbols("a1 a2")
    s0 = {xj[0]: X, syms["h"]: h, zj[1]: P_}
    cand = sp.expand(a1 * fields["C3"].subs(s0) + a2 * fields["L4_W11"].subs(s0))
    target = 13 * X * P_ - 5 * X ** 2 + h + 5 * Bs
    sol = sp.solve(sp.Poly(sp.expand(cand - target), *sorted(cand.free_symbols - {a1, a2}, key=str)).coeffs(),
                   [a1, a2], dict=True)
    print("C, W combination giving 13XP - 5X^2 + h + 5B:", sol, flush=True)
    assert sol
    pp = (5 * X ** 2 - h - 5 * Bs) / (13 * X)

    # C face with P, dP via the fields; the speed L unknown (x-jets, l-jets as residue values)
    D0 = lambda y: sp.together(sp.diff(y, X) * (h - X ** 2 + Bs) + sp.diff(y, Bs) * Bs * (pp - Ls))  # noqa: E731
    Cf = fields["C3"]
    print("C face jets:", sorted(map(str, Cf.free_symbols & set(xj + lj + zj))), flush=True)
    assert not (Cf.free_symbols & set(lj[1:]))
    xv = [X]
    for k in range(1, 4):
        xv.append(D0(xv[-1]))
    zv = [1, pp]
    for k in range(2, 4):
        zv.append(sp.together(D0(zv[-1]) + pp * zv[-1]))
    c = sp.together(Cf.subs({**{xj[k]: xv[k] for k in range(4)}, lj[0]: Ls, syms["h"]: h,
                             **{zj[k]: zv[k] for k in range(1, 4)}}, simultaneous=True))
    c = sp.together(c * sol[0][a1])  # the lane's scaling: C := a1 * C3-face with a1 C + a2 W = 13XP - 5X^2 + h + 5B
    cL = sp.factor(sp.diff(c, Ls))
    print("C face (scaled as the lane's -4 C): coefficient of L =", cL, flush=True)
    special = sp.factor(c.subs(Bs, (7 * X ** 2 - 4 * h) / 40))
    print("on 40B - 7X^2 + 4h = 0 the C face is", special, flush=True)
    print("  at h = 11X^2/12:", sp.factor(special.subs(h, sp.Rational(11, 12) * X ** 2)), flush=True)
    speed = sp.factor(sp.solve(c, Ls)[0])
    Dv = lambda y: sp.factor(sp.diff(y, X) * (h - X ** 2 + Bs) + sp.diff(y, Bs) * Bs * (pp - speed))  # noqa: E731
    need = (fields["W30"].free_symbols | fields["W31"].free_symbols)
    kmax = max([k for k in range(NJ) if xj[k] in need or lj[k] in need or zj[k] in need] + [1])
    print("P3, N3 faces use jets up to order", kmax, flush=True)
    val = {xj[0]: X, lj[0]: speed, zj[1]: pp, syms["h"]: h}
    for k in range(1, kmax + 1):
        val[xj[k]] = Dv(val[xj[k - 1]])
        val[lj[k]] = Dv(val[lj[k - 1]])
    for k in range(2, kmax + 1):
        val[zj[k]] = sp.factor(Dv(val[zj[k - 1]]) + pp * val[zj[k - 1]])
    a = sp.factor(fields["W30"].subs(val, simultaneous=True))
    bq = sp.factor(fields["W31"].subs(val, simultaneous=True))
    print("free symbols of the P3, N3 faces after substitution:", a.free_symbols | bq.free_symbols, flush=True)
    interior = sp.factor(a.subs(Bs, 0))
    print("1<w<2: P3 face", interior, flush=True)
    print("  at h = X^2:", sp.factor(interior.subs(h, X ** 2)), "; at h = 0:", sp.factor(interior.subs(h, 0)), flush=True)
    fa, fb = sp.fraction(a)[0], sp.fraction(bq)[0]
    for H in (1, 0):
        f = sp.expand(fa.subs(h, H))
        g0 = sp.expand(fb.subs(h, H))
        res = sp.resultant(f, g0, Bs)
        dfa = sp.fraction(sp.factor(Dv(fa).subs(h, H)))[0]
        res1 = sp.resultant(f, dfa, Bs)
        gcd = sp.Poly(sp.gcd(res, res1), X).monic().as_expr()
        print("w=2, h=%d: gcd of Res_B(F,G), Res_B(F,dF):" % H, gcd, flush=True)


def part_parity():
    """Each raw row has one parity of the number of factors K0, Kb0, u0, ub0, g0, gb0 (each T^(+-1) times an even
    series in bounded spin; the Q_j are even in T there): the normalized bounded-spin rows are polynomials in T^2."""
    odd = {"K0", "Kb0", "u0", "ub0", "g0", "gb0"}
    for key in ("C3", "L4_W11", "W30", "W31", "H30", "H31", "H40", "H41"):
        par = {sum(e for v, e in mon if v in odd) % 2 for rn, w in POL[key] for c, mon in RAW[rn]}
        assert len(par) == 1, key
        print(key, "parity of the number of T^(+-1) factors:", par, flush=True)


if __name__ == "__main__":
    t0 = time.time()
    which = sys.argv[1]
    {"bounded": part_bounded, "sqrt": part_sqrt, "xpole": part_xpole, "wfaces": part_wfaces,
     "parity": part_parity}[which]()
    print("time %.1f s" % (time.time() - t0))
    print("EXIT 0")
