"""Referee's own first transverse layer at s = infinity on the two algebraic-centre families (X84 algebraic_centre.md).

Rows from eng.py (own dictionary), in s,y jets (own_spin.to_sy). Chart: sigma = 1/s, U = D s / s^2 = u0(j) + n,
E = sigma D, D^k s = s^(k+1) S_k, D^k y = s^(k+1) Y_k, S_0 = 1, S_1 = U, Y_0 = sigma y = r + sigma g,
S_{k+1} = E S_k + (k+1) U S_k, Y_{k+1} = E Y_k + (k+1) U Y_k,
E j = (1 - sigma x) delta0(j), E sigma = -sigma U, E n from C3 (solved here).
Moving family: r = (j^2+2)/(j^2-2), v = 2(j^2+2j+2)/(j^2-2), u0 = r v, delta0 j = j v, T0 = j+2+2/j, Z0 = j-2/j,
  beta t = bC T0, x = k + bC Z0, g = G/T0 - 2k(T0+2)/(T0 Z0).
Constant family: r = i, u0 = 0, delta0 j = 2 j, t = j, beta = bC, x = k + bC i j, g = G/j + bC j.
Functions of j are Taylor series in e = j - j0; truncation: degree <= 1 in (sigma, n), degree <= NE in e.
Output: zeroth order (must vanish), the n and sigma coefficients, the cross-product matrix with H30 in (k, bC, G)
at e = 0 and its determinant.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx
import own_spin as osp

SY, SN, IS = osp.SY, osp.SN, osp.IS
JM = osp.eng.JM
NE = int(sys.argv[3]) if len(sys.argv) > 3 else 14

VN = ["e", "sg", "n", "En", "kk", "bC", "GG", "I"]
K = fmpq_mpoly_ctx.get(tuple(VN))
V = dict(zip(VN, K.gens()))
IV = {k: i for i, k in enumerate(VN)}
ZERO, ONE = K.constant(0), K.constant(1)
e, sg, n, En, kk, bC, GG, I = (V[k] for k in VN)


def trunc(f):
    out = {}
    for ex, c in f.terms():
        ex = list(ex)
        if ex[IV["e"]] > NE or ex[IV["sg"]] + ex[IV["n"]] > 1:
            continue
        ip = ex[IV["I"]]
        if ip >= 2:
            c = c * (-1)**(ip // 2)
            ex[IV["I"]] = ip % 2
        key = tuple(ex)
        out[key] = out.get(key, 0) + c
    return K.from_dict({k: c for k, c in out.items() if c != 0})


def series(expr, j, j0):
    """Taylor series of a sympy expression in j (with symbols k,bC,G linear allowed) at j0, as a K polynomial in e"""
    es = sp.Symbol("e_")
    ser = sp.series(expr.subs(j, j0 + es), es, 0, NE + 1).removeO()
    ser = sp.expand(ser.subs(sp.I, sp.Symbol("Ii")))
    out = ZERO
    for term in sp.Add.make_args(ser):
        coeff, rest = term.as_coeff_Mul()
        mon = K.constant(fmpq(int(sp.Rational(coeff).p), int(sp.Rational(coeff).q)))
        if coeff == 0:
            continue
        for fac, pw in rest.as_powers_dict().items():
            if fac == 1 or pw == 0:
                continue
            name = {"e_": "e", "k": "kk", "bC": "bC", "G": "GG", "Ii": "I"}.get(str(fac))
            assert name is not None, (fac, term)
            mon *= V[name]**int(pw)
        out += mon
    return trunc(out)


def family(name, j0):
    j, k_, bC_, G_ = sp.symbols("j k bC G")
    if name == "moving":
        r = (j**2 + 2) / (j**2 - 2)
        v = 2 * (j**2 + 2 * j + 2) / (j**2 - 2)
        u0 = r * v
        d0 = j * v
        T0 = j + 2 + 2 / j
        Z0 = j - 2 / j
        bt = bC_ * T0
        x = k_ + bC_ * Z0
        g = G_ / T0 - 2 * k_ * (T0 + 2) / (T0 * Z0)
    else:
        r = sp.I
        u0 = sp.Integer(0)
        d0 = 2 * j
        bt = bC_ * j
        x = k_ + bC_ * sp.I * j
        g = G_ / j + bC_ * j
    return {key: series(sp.sympify(val), j, j0) for key, val in
            dict(r=r, u0=u0, d0=d0, bt=bt, x=x, g=g).items()}


def next_order_check():
    """top forms: only t^i0; next order (h = hmax - 1): only factors b t and x, no profiles"""
    info = {}
    for key in ("C3", "W11", "H30", "W30", "W31"):
        terms = []
        for ex, c in SY[key].terms():
            s = [ex[IS[f"s{k}"]] for k in range(JM)]
            y = [ex[IS[f"y{k}"]] for k in range(JM)]
            h = sum((k + 1) * (s[k] + y[k]) for k in range(JM))
            terms.append((h, ex, c))
        hmax = max(h for h, _, _ in terms)
        i0 = {ex[0] for h, ex, c in terms if h == hmax}
        assert len(i0) == 1
        i0 = i0.pop()
        nxt = set()
        for h, ex, c in terms:
            if h == hmax:
                assert all(ex[IS[v]] == 0 for v in ["x", "b"] + osp.eng.PROF)
            if h == hmax - 1:
                fac = (ex[0] - i0, ex[IS["b"]], ex[IS["x"]], tuple(ex[IS[p]] for p in osp.eng.PROF))
                nxt.add(fac)
        info[key] = (hmax, i0, terms)
        print(key, "hmax", hmax, "t^i0", i0, "next-order factors (t-excess, b, x, profiles):", sorted(nxt))
        for fac in nxt:
            assert fac in ((1, 1, 0, (0,) * len(osp.eng.PROF)), (0, 0, 1, (0,) * len(osp.eng.PROF))), fac
    return info


class Chart:
    def __init__(self, fam):
        self.f = fam
        self.En = None

    def E(self, F):
        f = self.f
        Ej = trunc((1 - sg * f["x"]) * f["d0"])
        out = trunc(F.derivative(IV["e"]) * Ej)
        out += trunc(F.derivative(IV["sg"]) * (-sg * (f["u0"] + n)))
        dn = F.derivative(IV["n"])
        if dn != 0:
            out += trunc(dn * (self.En if self.En is not None else En))
        assert F.derivative(IV["En"]) == 0
        return trunc(out)

    def jets(self, kmax):
        U = trunc(self.f["u0"] + n)
        S, Y = [ONE, U], [trunc(self.f["r"] + sg * self.f["g"])]
        while len(S) <= kmax:
            S.append(trunc(self.E(S[-1]) + len(S) * U * S[-1]))
        while len(Y) <= kmax:
            Y.append(trunc(self.E(Y[-1]) + len(Y) * U * Y[-1]))
        return S, Y

    def row(self, info, key, S, Y):
        hmax, i0, terms = info[key]
        out = ZERO
        for h, ex, c in terms:
            if hmax - h > 1:
                continue
            mon = K.constant(c)
            if h == hmax - 1:
                mon *= sg
                if ex[IS["x"]]:
                    mon *= self.f["x"]
                else:
                    mon *= self.f["bt"]
            for k in range(JM):
                if ex[IS[f"s{k}"]]:
                    mon = trunc(mon * S[k]**ex[IS[f"s{k}"]])
                if ex[IS[f"y{k}"]]:
                    mon = trunc(mon * Y[k]**ex[IS[f"y{k}"]])
            out += mon
        return trunc(out)


def coeff(f, var=None):
    """split f = f0 + fn n + fs sg; return (f0, fn, fs)"""
    d = {"0": {}, "n": {}, "sg": {}}
    for ex, c in f.terms():
        ex = list(ex)
        if ex[IV["n"]]:
            ex[IV["n"]] = 0; d["n"][tuple(ex)] = c
        elif ex[IV["sg"]]:
            ex[IV["sg"]] = 0; d["sg"][tuple(ex)] = c
        else:
            d["0"][tuple(ex)] = c
    return tuple(K.from_dict(d[k]) for k in ("0", "n", "sg"))


def at0(f):
    """value at e = 0"""
    return K.from_dict({ex: c for ex, c in f.terms() if ex[IV["e"]] == 0})


def inv_series(a):
    """1/a for a = a0 + (terms in e, sg, n), a0 a nonzero constant in Q(i)"""
    a0 = at0(K.from_dict({ex: c for ex, c in a.terms() if ex[IV["sg"]] == 0 and ex[IV["n"]] == 0}))
    # a0 = p + q I
    p = q = fmpq(0)
    for ex, c in a0.terms():
        if ex[IV["I"]]:
            q += c
        else:
            p += c
    nrm = p * p + q * q
    a0inv = K.constant(p / nrm) - K.constant(q / nrm) * I
    delta = trunc(1 - a * a0inv)
    out, pw = ONE, ONE
    for _ in range(NE + 2):
        pw = trunc(pw * delta)
        out += pw
    return trunc(out * a0inv)


def run(name, j0):
    info = next_order_check()
    fam = family(name, j0)
    ch = Chart(fam)
    # solve C3 for En
    S, Y = ch.jets(2)
    c3 = ch.row(info, "C3", S, Y)
    a = c3.derivative(IV["En"])
    assert a.derivative(IV["En"]) == 0
    rest = trunc(c3 - a * En)
    a0 = at0(coeff(a)[0])
    print(name, "j0", j0, "C3 pivot of E n at sigma = n = 0, e = 0:", a0)
    ch.En = trunc(-rest * inv_series(a))
    S, Y = ch.jets(5)
    res = {}
    for key in ("C3", "W11", "H30", "W30", "W31"):
        R = ch.row(info, key, S, Y)
        f0, fn, fs = coeff(R)
        # the zeroth order is checked only to the order in e that survives the differentiations (NE - 6)
        low0 = [ex for ex, c in f0.terms() if ex[IV["e"]] <= NE - 7]
        res[key] = (at0(fn), at0(fs))
        print(" ", key, "zeroth order vanishes through e^%d:" % (NE - 7), not low0,
              "| n-coeff at e=0:", at0(fn), "| sigma-coeff at e=0:", at0(fs))
    hn, hs = res["H30"]
    mat = []
    for key in ("W11", "W30", "W31"):
        rn, rs = res[key]
        cross = trunc(rn * hs - rs * hn)
        row = []
        for var in ("kk", "bC", "GG"):
            row.append(cross.derivative(IV[var]))
        # check linear homogeneous
        lin = sum((row[i] * V[v] for i, v in enumerate(("kk", "bC", "GG"))), ZERO)
        assert trunc(cross - lin) == 0, ("not linear homogeneous", key)
        mat.append(row)
    # determinant over Q(i): entries are a + b I
    def toC(p):
        re_ = im_ = sp.Integer(0)
        for ex, c in p.terms():
            val = sp.Rational(int(c.p), int(c.q))
            assert sum(ex) - ex[IV["I"]] == 0, p
            if ex[IV["I"]]:
                im_ += val
            else:
                re_ += val
        return re_ + sp.I * im_
    M = sp.Matrix([[toC(p) for p in row] for row in mat])
    print("  cross-product matrix (rows W11, W30, W31; columns k, bC, G):")
    for row in M.tolist():
        print("   ", row)
    print("  determinant:", sp.nsimplify(sp.expand(M.det())))
    print("complete")


if __name__ == "__main__":
    run(sys.argv[1], sp.Rational(sys.argv[2]))
