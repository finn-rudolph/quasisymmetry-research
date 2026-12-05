"""Fork F (X86 referee): own physical chart for the finite-forcing half-wall at p = 1. No X86 lane code imported.

Rows: X84 referee engine review/eng.py (raw X64/X73 rows, referee's Frenet dictionary).
Truncated ring: X84 referee library review/c2/own_lib.TR. Everything else is written here.

Physical scaled variables (no frozen speed): T = t, A = t x, U = t Dc, V = t Dd, z = t^2 D^2 c,
J^c_k = t^k D^k c, J^d_k = t^k D^k d, E = t D (exact):
  E c = U, E d = V, E U = z + 2 s U, E V = J^d_2 + 2 s V, E z = J^c_3 + 4 s z, E J_k = J_{k+1} + 2 k s J_k,
  s = T (c + d) - A,  E T = 2 T s,  E A = -3 A^2 + 2 T (c + d) A + T^2 hh,  hh = hF + 2 b T (c - d) - b^2 T^2.
F = (4 - o) A^2 / T = U + V - 16 U V + n  (n the forcing normal), E F = -4 A F + 2 T (c + d) F + 2 w A T hh, w = 4 - o.
A raw monomial t^i x^a prod c_k prod d_k becomes T^(i - a - j) A^a prod J; T^-1 A^a (a >= 2) becomes F A^(a-2) / w.
C3 = 0 solves J^d_2, W11 = 0 solves J^c_3; higher jets by E. Weights n, z, A: 1, T: 2.
"""
import sys
from fractions import Fraction
from pathlib import Path
from flint import fmpq

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "X84" / "review" / "c2"))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "X84" / "review"))
import eng  # noqa: E402
from own_lib import TR  # noqa: E402

PROF = ["b"] + eng.PROF  # b hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG
LAURENT = ("C3", "H30", "H32", "H40")


def q(x):
    x = Fraction(x)
    return fmpq(x.numerator, x.denominator)


class Own:
    def __init__(self, order, prof, extra_params=()):
        """prof: name -> rational number or a parameter name (string) of the ring, for every PROF entry except omF
        (omF = 4 - w always). w is a unit symbol."""
        params = ["U", "V", "y2", "y3"] + sorted({v for v in prof.values() if isinstance(v, str) and v != "K0zero"}) + list(extra_params)
        self.r = r = TR(["c", "d", "w"], {"n": 1, "z": 1, "A": 1, "T": 2}, params, order)
        g = r.g
        self.pv = {}
        for k in PROF:
            if k == "omF":
                self.pv[k] = r.red(4 - g["w"])
            elif prof[k] == "K0zero":
                continue
            else:
                v = prof[k]
                self.pv[k] = g[v] if isinstance(v, str) else r.ctx.constant(q(v))
        if prof.get("lFG") == "K0zero":  # K0 = 2 lFG + omF omG = 0
            self.pv["lFG"] = r.red(-(4 - g["w"]) * self.pv["omG"] / 2)
        c, d, U, V, n, z, A, T, w = (g[k] for k in ("c", "d", "U", "V", "n", "z", "A", "T", "w"))
        self.F = F = U + V - 16 * U * V + n
        s = T * (c + d) - A
        hh = self.pv["hF"] + 2 * self.pv["b"] * T * (c - d) - self.pv["b"] ** 2 * T ** 2
        self.field = {}
        self.put("c", U)
        self.put("d", V)
        self.put("U", z + 2 * s * U)
        self.put("T", 2 * T * s)
        self.put("A", -3 * A ** 2 + 2 * T * (c + d) * A + T ** 2 * hh)
        self.s = r.red(s)
        self.EF = r.red(-4 * A * F + 2 * T * (c + d) * F + 2 * w * A * T * hh)
        self.jc = {0: c, 1: U, 2: z}
        self.jd = {0: d, 1: V}
        # step 1: C3 gives J^d_2 (placeholder y2), with E z = y3 placeholder
        self.jd[2] = g["y2"]
        self.put("z", g["y3"] + 4 * s * z)
        self.set_V(g["y2"])
        C3 = self.convert("C3")
        a = r.coeff(C3, "y2", 1)
        b0 = r.coeff(C3, "y2", 0)
        assert r.coeff(C3, "y2", 2) == 0
        a0 = r.part(a, 0)
        assert r.red(a - a0) == 0, "C3 coefficient of J^d_2 not a constant monomial"
        self.Sd2 = r.red(-b0 * r.inv_monomial(a0))
        assert r.part(self.Sd2, 0) == 0, "J^d_2 has a static term"
        self.pivots = {"C3": a0}
        self.jd[2] = self.Sd2
        self.set_V(self.Sd2)
        # step 2: W11 gives J^c_3 (placeholder y3 inside E z and J^c_3)
        self.jc[3] = g["y3"]
        self.jd[3] = r.red(self.E(self.Sd2) - 4 * s * self.Sd2)
        W11 = self.convert("W11")
        assert r.coeff(W11, "y3", 2) == 0
        a = r.coeff(W11, "y3", 1)
        b0 = r.coeff(W11, "y3", 0)
        a0 = r.part(a, 0)
        ia0 = r.inv_monomial(a0)
        eps = r.red((a - a0) * ia0)
        geo, term = r.one, r.one
        for _ in range(order + 2):
            term = r.red(-term * eps)
            if term == 0:
                break
            geo += term
        self.Sc3 = r.red(-b0 * ia0 * geo)
        assert r.part(self.Sc3, 0) == 0, "J^c_3 has a static term"
        self.pivots["W11"] = a0
        self.jc[3] = self.Sc3
        self.put("z", self.Sc3 + 4 * s * z)
        self.jd[3] = r.red(self.E(self.Sd2) - 4 * s * self.Sd2)
        for k in range(3, 6):
            self.jc[k + 1] = r.red(self.E(self.jc[k]) - 2 * k * s * self.jc[k])
        for k in range(3, 6):
            self.jd[k + 1] = r.red(self.E(self.jd[k]) - 2 * k * s * self.jd[k])
        assert self.convert("C3") == 0 and self.convert("W11") == 0
        self.cache = {}

    def set_V(self, Jd2):
        r, g = self.r, self.r.g
        U, V, z = g["U"], g["V"], g["z"]
        self.put("V", Jd2 + 2 * self.s_expr() * V)
        EU, EV = self.field["U"], self.field["V"]
        self.put("n", self.EF - (1 - 16 * V) * EU - (1 - 16 * U) * EV)

    def s_expr(self):
        g = self.r.g
        return g["T"] * (g["c"] + g["d"]) - g["A"]

    def put(self, name, val):
        r = self.r
        self.field[name] = r.red(val)
        if name in r.units:
            self.field["i" + name] = r.red(-self.field[name] * r.g["i" + name] ** 2)

    def E(self, f):
        r = self.r
        out = r.zero
        for v, val in self.field.items():
            if val == 0:
                continue
            df = f.derivative(v)
            if df != 0:
                out += r.red(df * val)
        return r.red(out)

    def convert(self, name):
        r, g = self.r, self.r.g
        p, top = rows()[name]
        IX = eng.IX
        terms = list(p.terms())
        exps = []
        for e, co in terms:
            j = sum(k * (e[IX[f"c{k}"]] + e[IX[f"d{k}"]]) for k in range(eng.JM))
            exps.append(e[IX["t"]] - e[IX["x"]] - j)
        shift = min(exps) + (1 if name in LAURENT else 0)
        out = r.zero
        F, iw = self.F, g["iw"]
        for (e, co), p0 in zip(terms, exps):
            pw = p0 - shift
            a = e[IX["x"]]
            val = r.ctx.constant(co)
            for k in PROF:
                if e[IX[k]]:
                    val = r.red(val * self.pv[k] ** e[IX[k]])
            if val == 0:
                continue
            if pw >= 0:
                if 2 * pw + a > r.order:
                    continue
                val = r.red(val * g["T"] ** pw * g["A"] ** a)
            else:
                assert pw == -1 and a >= 2, (name, pw, a)
                if a - 2 > r.order:
                    continue
                val = r.red(val * F * iw * g["A"] ** (a - 2))
            for k in range(eng.JM):
                for nm, tab in ((f"c{k}", self.jc), (f"d{k}", self.jd)):
                    m = e[IX[nm]]
                    for _ in range(m):
                        val = r.red(val * tab[k])
            out += val
        return r.red(out)

    def row(self, key):
        if key in self.cache:
            return self.cache[key]
        if key.startswith("D"):
            f = self.E(self.row(key[1:]))
        else:
            f = self.convert(key)
        self.cache[key] = f
        return f


_ROWS = {}


def rows():
    if not _ROWS:
        _ROWS.update(eng.rows())
    return _ROWS


def to_sympy(ch, f, U, V, w=None):
    """substitute numeric rates U, V (and w if given), T = w A^2/(F_b + n) as a truncated series; return a sympy
    expression in n, z, A, c, d and the remaining parameters (ic, id, iw replaced by inverses)"""
    import sympy as sp
    r = ch.r
    U, V = Fraction(U), Fraction(V)
    Fb = U + V - 16 * U * V
    assert Fb != 0
    sub = {"U": r.ctx.constant(q(U)), "V": r.ctx.constant(q(V))}
    if w is not None:
        sub.update({"w": r.ctx.constant(q(w)), "iw": r.ctx.constant(q(1 / Fraction(w)))})
    n, A = r.g["n"], r.g["A"]
    iFb = q(1 / Fb)
    geo, term = r.zero, r.one
    for _ in range(r.order + 1):
        geo += term
        term = r.red(-term * n * iFb)
    wv = r.ctx.constant(q(w)) if w is not None else r.g["w"]
    Tser = r.red(wv * A ** 2 * iFb * geo)
    f = r.subs(f, sub)
    f = r.subs(f, {"T": Tser})
    syms = {nm: sp.Symbol(nm) for nm in r.names}
    out = 0
    for e, co in f.terms():
        t = sp.Rational(int(co.p), int(co.q))
        for nm, k in zip(r.names, e):
            if k:
                t *= syms[nm] ** k
        out += t
    rep = {sp.Symbol("ic"): 1 / sp.Symbol("c"), sp.Symbol("id"): 1 / sp.Symbol("d"), sp.Symbol("iw"): 1 / sp.Symbol("w")}
    return sp.expand(out.xreplace(rep))
