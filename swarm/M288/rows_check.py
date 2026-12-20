"""M288: the rows R.1-R.6 of B4.5 as exact identities, checked step by step.

Run from the repository root:   swarm/sw run M288 swarm/M288/rows_check.py
Transcript: swarm/M288/rows_check.txt.   Mathematics: swarm/M288/rows_identities.md.

Layers.
  A  abstract coefficients (the names of `QS.Meridian.High.Data` in lean-pressure): the four rows
     (4) with forcing terms ph1..ph4, phh; every later row is derived by hand in rows_identities.md
     and checked here as a polynomial identity in free atoms (what `ring`/`linear_combination` see).
  K  concrete coefficients in (rho, b, A, t, z, k, q) with free derivatives: the values of the
     abstract coefficients, the four identities they must satisfy, the value of hat S.
  F  (4) itself, twice: from the chart metric diag(a^2, rho^2, ell^2), and from the orthonormal
     frame (T, N, R/rho) with connection coefficients k, q, t, z (no coordinates).
  C  cross-check: the specialized rows of layer A against the objects computed by the referee's
     script swarm/X186/review/rows.py (run unchanged).
All checks are exact (sympy expansion of Laurent polynomials to 0); the main identities are also
evaluated at random rational points without any polynomial algebra.
"""
import contextlib
import io
import random
import runpy
import sys
import time

import sympy as sp

T0 = time.time()
NCHECK = [0]
OPS = "TXP"


def zero(ex, what):
    v = sp.expand(ex)
    if v != 0:
        v = sp.cancel(v)
    if v != 0:
        print("FAILED:", what, "::", str(v)[:600])
        sys.exit(3)
    NCHECK[0] += 1


def section(title):
    print()
    print("=" * 100)
    print(title)
    print("=" * 100)


class Alg:
    """Free differential setting. Atoms are symbols. T and X are derivations; P acts on mode
    atoms by its rule and on every other atom as T, so P(c x) = (T c) x + c (P x). An atom
    without a rule gets a new free atom named op+name."""

    def __init__(self, trules, xrules, modes):
        self.r = {"T": dict(trules), "X": dict(xrules), "P": {}}
        self.modes = set(modes)

    def img(self, op, sym):
        if op == "P" and sym not in self.modes:
            op = "T"
        tab = self.r[op]
        if sym in tab:
            return tab[sym]
        new = sp.Symbol(op + sym.name)
        if sym in self.modes:
            self.modes.add(new)
        return new

    def app(self, op, ex):
        ex = sp.expand(ex)
        if op == "P":  # P needs an expression that is linear in the mode atoms
            ms = [s for s in ex.free_symbols if s in self.modes]
            lin = sum(ex.coeff(s) * s for s in ms)
            assert sp.expand(ex - lin) == 0, "P applied to a non-linear expression"
            assert all(sp.expand(ex.coeff(s)).free_symbols.isdisjoint(self.modes) for s in ms)
        return sp.expand(sum(sp.diff(ex, s) * self.img(op, s) for s in ex.free_symbols))

    def T(self, ex):
        return self.app("T", ex)

    def X(self, ex):
        return self.app("X", ex)

    def P(self, ex):
        return self.app("P", ex)


def lean(ex, inv=None):
    """Lean-pasteable string. Atom 'TXfoo' prints as T (X foo); x**-n as xi^n."""
    inv = inv or {}

    def atom(sym):
        name = sym.name
        i = 0
        while i < len(name) and name[i] in OPS and name[i:] not in BASE_NAMES:
            i += 1
        word, base = name[:i], name[i:]
        out = base
        for op in reversed(word):
            out = "%s %s" % (op, out if " " not in out else "(" + out + ")")
        return out if not word else "(" + out + ")"

    def go(x, top=False):
        if x.is_Symbol:
            return atom(x)
        if x.is_Integer:
            return str(x) if x >= 0 or top else "(%s)" % x
        if x.is_Rational:
            return "(%s/%s)" % (x.p, x.q)
        if x.is_Pow:
            b_, e_ = x.args
            if e_.is_Integer and e_ < 0:
                bs = go(b_) + "i" if b_.is_Symbol else "(" + go(b_, True) + ")⁻¹"
                return bs if e_ == -1 else "%s^%s" % (bs, -e_)
            return "%s^%s" % (go(b_), e_)
        if x.is_Mul:
            cf, rest = x.as_coeff_Mul()
            fs = sorted(sp.Mul.make_args(rest), key=lambda v: (not v.is_Pow and not v.is_Symbol, str(v)))
            body = "*".join(go(v) for v in fs)
            if cf == 1:
                return body
            if cf == -1:
                return "-" + body
            return "%s*%s" % (go(cf, True) if cf > 0 else "-" + go(-cf, True), body)
        if x.is_Add:
            parts = [go(v, True) for v in sp.Add.make_args(x)]
            out = parts[0]
            for p_ in parts[1:]:
                out += " - " + p_[1:] if p_.startswith("-") else " + " + p_
            return out if top else "(" + out + ")"
        raise ValueError(x)

    return go(sp.expand(ex) if not ex.is_Mul else ex, True)


BASE_NAMES = set()


def show(name, ex, factor=True):
    ex = sp.expand(ex)
    if factor and ex != 0:
        try:
            fx = sp.factor(ex)
            if len(str(fx)) < len(str(ex)):
                print("  %-12s = %s" % (name, lean_factored(fx)))
                return
        except Exception:
            pass
    print("  %-12s = %s" % (name, lean(ex)))


def lean_factored(fx):
    """a product of factors; monomial denominators print as inverses (rhoi = rho^-1)"""
    fx = sp.sympify(fx)
    if fx == 0:
        return "0"
    num, den = sp.fraction(sp.together(fx))
    cf, facs = sp.factor_list(sp.expand(num))
    parts = []
    for base, exp in facs:
        s_ = lean(base)
        if base.is_Add:
            s_ = "(" + s_ + ")"
        parts.append(s_ if exp == 1 else "%s^%s" % (s_, exp))
    cd, dfacs = sp.factor_list(sp.expand(den))
    cf = sp.Rational(cf) / sp.Rational(cd)
    for base, exp in dfacs:
        s_ = base.name + "i" if base.is_Symbol else "(" + lean(base) + ")⁻¹"
        parts.append(s_ if exp == 1 else "%s^%s" % (s_, exp))
    body = "*".join(parts) if parts else "1"
    if cf == 1:
        return body
    if cf == -1:
        return "-" + body
    return "%s*%s" % (lean(cf), body)


def dpoly(ex, var):
    """coefficients of a polynomial in var, lowest first"""
    ex = sp.expand(ex)
    p = sp.Poly(ex, var, domain="EX") if ex != 0 else None
    if p is None:
        return [sp.Integer(0)]
    return [sp.expand(p.coeff_monomial(var**i)) for i in range(p.degree() + 1)]


def rand_eval(pairs, trials=3):
    """exact evaluation of lhs-rhs at random rational points; no polynomial algebra."""
    rng = random.Random(288)
    for lhs, rhs, what in pairs:
        syms = sorted((lhs - rhs).free_symbols | lhs.free_symbols | rhs.free_symbols, key=str)
        for _ in range(trials):
            pt = {s_: sp.Rational(rng.randint(2, 97), rng.randint(2, 89)) * rng.choice((1, -1)) for s_ in syms}
            lv, rv = lhs.xreplace(pt), rhs.xreplace(pt)
            assert lv.is_Rational and rv.is_Rational, what
            if lv != rv:
                print("FAILED (random point):", what)
                sys.exit(3)
        NCHECK[0] += 1


# =====================================================================================
# Layer A: abstract coefficients
# =====================================================================================
section("LAYER A. Abstract rows with forcing (names of QS.Meridian.High.Data)")
c, de, B, A, H, kap, m, al, be, f = sp.symbols("c de B A H kap m al be f")
py, pd, pu, bar, jy, jd, ju, ly, ld, lu, D = sp.symbols("py pd pu bar jy jd ju ly ld lu D")
y, d, u, e, s, h, w, r = sp.symbols("y d u e s h w r")
ph1, ph2, ph3, ph4, phh = sp.symbols("ph1 ph2 ph3 ph4 phh")
COEF = [c, de, B, A, H, kap, m, al, be, f, py, pd, pu, bar, jy, jd, ju, ly, ld, lu]
STATE = [y, d, u, e, s, h, w, r]
FORC = [ph1, ph2, ph3, ph4, phh]
BASE_NAMES |= {v.name for v in COEF + STATE + FORC + [D]}

# Identities imposed as rules: jd (T c = -jd), defect (T de = al de - c H), ta (T A = 0);
# inv is c*ci = 1 (ci is written c**-1); bar (pu = A bar) is used once, in Pw.
AA = Alg({c: -jd, de: al * de - c * H, A: 0, D: 0}, {D: 0}, STATE + FORC)
T, X, P = AA.T, AA.X, AA.P
ga = A * H * c
J = be * f / c
M = -(m + ju * B) / c
I = de * B
U1 = f * pd + m
U2 = T(f) + f * pu
V1 = B * ju + pd * f - m
Cd = B * jd - T(c * B) + pu * c * B
CY = -T(f * B) - U2 * B
CE = M * c - U1 - m
Delta = be * J - ga**2 * B

Py = al * y + be * d + ga * u + ph1
Pu = B * D * y + py * y + pd * d + pu * u + ph2
Xy = c * e + de * h + jy * y + jd * d + ju * u + ph3
Xd = f * D * u + ly * y + ld * d + lu * u + ph4
Xu = s + c * B * D * d
AA.r["P"].update({y: Py, d: e, u: Pu, h: phh})
AA.r["X"].update({y: Xy, d: Xd, u: Xu})
Xh, Xs = sp.Symbol("Xh"), sp.Symbol("Xs")
print("hypotheses: (4a) P y = al y + be d + ga u + ph1      (4b) P u = B D y + py y + pd d + pu u + ph2")
print("            (4c) X y = c e + de h + jy y + jd d + ju u + ph3   (4d) X d = f D u + ly y + ld d + lu u + ph4")
print("            e := P d,  s := X u - c B D d,  P h = phh,  w := X h + A X s,  r := A X h")
print("            bracket X P x = P X x + kap P x + m D x;  T c = -jd;  T de = al de - c H;  T A = 0;  ga = A H c")


def FORCING(ex):
    """atoms of ex that are forcing atoms (ph* with any word)"""
    return [v for v in ex.free_symbols if "ph" in v.name]


def hom(ex):
    return sp.sympify(sp.expand(ex).xreplace({v: sp.Integer(0) for v in FORCING(sp.expand(ex))}))


def bracket(x, Px, Xx):
    return sp.expand(X(Px) - P(Xx) - kap * Px - m * D * x)


# ---- A1. P e ------------------------------------------------------------------------
PeAtom = sp.Symbol("Pe")
br = bracket(y, Py, Xy)  # contains -c*Pe
assert sp.expand(br.coeff(PeAtom) + c) == 0
cPe_calc = sp.expand(br + c * PeAtom)
eps_y = X(al) + be * ly - T(jy) - ju * py - kap * al
eps_d = X(be) + al * jd + be * ld - jy * be - T(jd) - ju * pd - kap * be
eps_u = X(ga) + al * ju + be * lu - jy * ga - T(ju) - ju * pu - kap * ga
S_e = X(ph1) - (jy + kap) * ph1 - ju * ph2 + al * ph3 - P(ph3) + be * ph4 - de * phh
cPe = (be * f * D * u + ga * (s + c * B * D * d) - (m + ju * B) * D * y + al * c * e + c * H * h
       + eps_y * y + eps_d * d + eps_u * u + S_e)
zero(cPe_calc - cPe, "A1 c*Pe")
a_ = {y: M * D + eps_y / c, d: ga * B * D + eps_d / c, u: J * D + eps_u / c, e: al, s: A * H, h: H}
Pe = sp.expand(sum(a_[v] * v for v in a_) + S_e / c)
zero(Pe - cPe / c, "A1 Pe")
AA.r["P"][e] = Pe
print("A1  c*P e = be f D u + ga (s + c B D d) - (m + ju B) D y + al c e + c H h + eps_y y + eps_d d + eps_u u + S_e")
show("eps_y", eps_y, False)
show("eps_d", eps_d, False)
show("eps_u", eps_u, False)
show("S_e", S_e, False)

# ---- A2. X e ------------------------------------------------------------------------
Xe_calc = sp.expand(P(Xd) + kap * e + m * D * d)
nu_y = T(ly) + ly * al + lu * py
nu_d = T(ld) + ly * be + lu * pd
nu_u = T(lu) + ly * ga + lu * pu
S_x = f * D * ph2 + ly * ph1 + lu * ph2 + P(ph4)
b_ = {y: f * B * D**2 + (f * py + lu * B) * D + nu_y, d: U1 * D + nu_d, u: U2 * D + nu_u, e: ld + kap}
Xe = sp.expand(sum(b_[v] * v for v in b_) + S_x)
zero(Xe_calc - Xe, "A2 Xe")
AA.r["X"][e] = Xe
print("A2  X e = f B D^2 y + D ((f py + lu B) y + U1 d + U2 u) + nu_y y + nu_d d + nu_u u + (ld + kap) e + S_x")
show("nu_y", nu_y, False)
show("nu_d", nu_d, False)
show("nu_u", nu_u, False)
show("S_x", S_x, False)

# ---- A3. P s ------------------------------------------------------------------------
Ps_calc = sp.expand(X(Pu) - P(c * B * D * d) - kap * Pu - m * D * u)
Ys = B * jy + X(B) - kap * B
sg_y = X(py) + py * jy + pd * ly - kap * py
sg_d = X(pd) + py * jd + pd * ld - kap * pd
sg_u = X(pu) + py * ju + pd * lu - kap * pu
S_s = (B * D + py) * ph3 + pd * ph4 + X(ph2) - kap * ph2
as_ = {y: Ys * D + sg_y, d: Cd * D + sg_d, u: V1 * D + sg_u, e: py * c, s: pu, h: I * D + py * de}
Ps = sp.expand(sum(as_[v] * v for v in as_) + S_s)
zero(Ps_calc - Ps, "A3 Ps")
AA.r["P"][s] = Ps
print("A3  P s = D (Ys y + Cd d + V1 u + I h) + sg_y y + sg_d d + sg_u u + py c e + pu s + py de h + S_s")
show("Ys", Ys, False)
show("sg_y", sg_y, False)
show("sg_d", sg_d, False)
show("sg_u", sg_u, False)
show("S_s", S_s, False)
print("    (the D e terms cancel: B D c e from X(P u) against c B D e from P(c B D d))")

# ---- A4. the constraint (6) -----------------------------------------------------------
R0_calc = bracket(e, Pe, Xe)  # X(Pe) - P(Xe) - kap Pe - m D e, must vanish; P(Xe) uses rule P e
zero(R0_calc.coeff(Xh) - H, "A4 coefficient of Xh")
zero(R0_calc.coeff(Xs) - A * H, "A4 coefficient of Xs")
be_k = ld + kap
kk = {
    y: X(a_[y]) - T(b_[y]) + a_[y] * jy + a_[d] * ly - b_[u] * (B * D + py) - (be_k + kap) * a_[y],
    d: (X(a_[d]) - T(b_[d]) + a_[y] * jd + a_[d] * ld + a_[u] * c * B * D + a_[e] * b_[d]
        - b_[y] * be - b_[u] * pd - (be_k + kap) * a_[d]),
    u: (X(a_[u]) - T(b_[u]) + a_[y] * ju + a_[d] * (f * D + lu) + a_[e] * b_[u]
        - b_[y] * ga - b_[u] * pu - (be_k + kap) * a_[u]),
    e: X(al) - T(be_k) + a_[y] * c - b_[d] - kap * al - m * D,
    s: X(a_[s]) + a_[u] - (be_k + kap) * a_[s],
    h: X(a_[h]) + a_[y] * de - (be_k + kap) * a_[h],
}
S_0 = X(S_e / c) - P(S_x) + a_[y] * ph3 + a_[d] * ph4 + a_[e] * S_x - b_[y] * ph1 - b_[u] * ph2 - (be_k + kap) * S_e / c
R0 = sp.expand(H * w + sum(kk[v] * v for v in kk) + S_0)
zero(R0_calc - R0.xreplace({w: Xh + A * Xs}), "A4 constraint")
assert R0.free_symbols.isdisjoint({r, Xh, Xs})
print("A4  constraint (6):  0 = X(P e) - P(X e) - kap P e - m D e = H w + sum_x k_x x + S_0   (no r, no A^-1)")
print("    with a_x, b_x the coefficients of P e, X e (A1, A2), a_e = al, b_e = ld + kap:")
print("    k_y = X a_y - T b_y + a_y jy + a_d ly - b_u (B D + py) - (b_e + kap) a_y")
print("    k_d = X a_d - T b_d + a_y jd + a_d ld + a_u c B D + al b_d - b_y be - b_u pd - (b_e + kap) a_d")
print("    k_u = X a_u - T b_u + a_y ju + a_d (f D + lu) + al b_u - b_y ga - b_u pu - (b_e + kap) a_u")
print("    k_e = X al - T b_e + a_y c - b_d - kap al - m D")
print("    k_s = X a_s + a_u - (b_e + kap) a_s          k_h = X a_h + a_y de - (b_e + kap) a_h")
print("    S_0 = X(S_e/c) - P S_x + a_y ph3 + a_d ph4 + al S_x - b_y ph1 - b_u ph2 - (b_e + kap) S_e/c")
print("    coefficients of the powers of D (D-free; lowest power first):")
for v in (y, d, u, e, s, h):
    for i, cf in enumerate(dpoly(kk[v], D)):
        print("      k_%s[D^%d] = %s" % (v, i, lean(cf)))

# ---- A5. P r, P w ----------------------------------------------------------------------
Pr = sp.expand(-A * m * D * h + A * (X(phh) - kap * phh))
Pr_calc = sp.expand(A * (X(phh) - kap * phh - m * D * h))  # P(A Xh) = A P(X h) = A (X P h - kap P h - m D h)
zero(Pr - Pr_calc, "A5 Pr")
Pw_calc = sp.expand((X(phh) - kap * phh - m * D * h) + A * (X(Ps) - kap * Ps - m * D * s))
ww = {
    y: X(as_[y]) + as_[y] * jy + as_[d] * ly + as_[e] * b_[y] - kap * as_[y],
    d: X(as_[d]) + as_[y] * jd + as_[d] * ld + as_[u] * c * B * D + as_[e] * b_[d] - kap * as_[d],
    u: X(as_[u]) + as_[y] * ju + as_[d] * (f * D + lu) + as_[e] * b_[u] - kap * as_[u],
    e: X(as_[e]) + as_[y] * c + as_[e] * b_[e] - kap * as_[e],
    s: X(as_[s]) + as_[u] - kap * as_[s] - m * D,
    h: X(as_[h]) + as_[y] * de - kap * as_[h],
}
S_w = X(phh) - kap * phh + A * (X(S_s) - kap * S_s + as_[y] * ph3 + as_[d] * ph4 + as_[e] * S_x)
Pw = sp.expand(pu * w + (as_[h] - bar) * r - m * D * h + A * sum(ww[v] * v for v in ww) + S_w)
zero((Pw_calc - Pw.xreplace({w: Xh + A * Xs, r: A * Xh})).xreplace({pu: A * bar}), "A5 Pw (uses pu = A bar)")
zero(Pw.coeff(w) - pu, "A5 coefficient of w in Pw")
AA.r["P"].update({w: Pw, r: Pr})
print("A5  P r = -A m D h + A (X phh - kap phh)")
print("    P w = pu w + (I D + py de - bar) r - m D h + A sum_x w_x x + S_w   (uses pu = A bar; no A^-1)")
print("    with as_x the coefficients of P s (A3):")
print("    w_y = X as_y + as_y jy + as_d ly + as_e b_y - kap as_y")
print("    w_d = X as_d + as_y jd + as_d ld + as_u c B D + as_e b_d - kap as_d")
print("    w_u = X as_u + as_y ju + as_d (f D + lu) + as_e b_u - kap as_u")
print("    w_e = X as_e + as_y c + as_e b_e - kap as_e")
print("    w_s = X pu + as_u - kap pu - m D            w_h = X as_h + as_y de - kap as_h")
print("    S_w = X phh - kap phh + A (X S_s - kap S_s + as_y ph3 + as_d ph4 + as_e S_x)")
for v in (y, d, u, e, s, h):
    for i, cf in enumerate(dpoly(ww[v], D)):
        print("      w_%s[D^%d] = %s" % (v, i, lean(cf)))

# ---- A6. weights: R.1 - R.5 ---------------------------------------------------------------
section("LAYER A. Weights (D = lam^2; y,d,u,e,s,h,w,r of weights 0,1,1,2,3,1,5,3): R.1-R.5")
lam = sp.Symbol("lam")
WT = dict(zip(STATE, [0, 1, 1, 2, 3, 1, 5, 3]))
SCALE = {v: lam**WT[v] * v for v in STATE}
SCALE[D] = lam**2


def scaled(ex, wt):
    """ex is an unscaled row; return {power of lam: row in scaled variables}, divided by lam^wt"""
    ex = hom(ex)
    zero(ex - sum(ex.coeff(v) * v for v in STATE), "linear in the state")
    q_ = sp.expand(ex.xreplace(SCALE) / lam**wt)
    out = {}
    for term in sp.Add.make_args(q_):
        k_ = 0
        if lam in term.free_symbols:
            cf, ex_ = term.as_coeff_exponent(lam)
            assert lam not in cf.free_symbols
            k_, term = int(ex_), cf
        out[k_] = out.get(k_, 0) + term
    return {k_: sp.expand(v) for k_, v in out.items() if sp.expand(v) != 0}


TRANSPORT = {y: Py, d: e, u: Pu, e: Pe, s: Ps, h: phh, w: Pw, r: Pr}
SC = {v: scaled(TRANSPORT[v], WT[v]) for v in STATE}
CS = scaled(R0, 5)
assert max(CS) == 0 and min(CS) >= -5
for v in (y, d, u, e, s, h):
    assert max(SC[v], default=0) <= 1, v
    assert all(row.free_symbols.isdisjoint({w, r}) for row in SC[v].values()), v
    assert all(D not in row.free_symbols for row in SC[v].values())
assert max(SC[w]) == 0 and max(SC[r], default=0) <= 0, "P W has no positive power of lam"
M1 = {v: SC[v].get(1, sp.Integer(0)) for v in STATE}
M0 = {v: SC[v].get(0, sp.Integer(0)) for v in STATE}
zero(M1[y] - (be * d + ga * u), "R.2 y")
zero(M1[d] - e, "R.2 d")
zero(M1[u] - B * y, "R.2 u")
zero(M1[e] - (J * u + ga * B * d + A * H * s), "R.2 e")
for v in (s, h, w, r):
    zero(M1[v], "R.2 zero rows")
zero(M0[y] - al * y, "M0 y")
zero(M0[d], "M0 d")
zero(M0[u] - (pd * d + pu * u), "M0 u")
zero(M0[e] - (M * y + al * e), "M0 e")
sMain = I * h + Cd * d + V1 * u + pu * s
zero(M0[s] - sMain, "M0 s")
zero(M0[h], "M0 h")
wMain = I * r + A * (Cd * f * u + V1 * c * B * d + (V1 - m) * s) + pu * w
zero(M0[w] - wMain, "R.3 leading part of P W")
zero(M0[r] + A * m * h, "M0 r")
print("R.1  P U = (lam M1 + M0 + lam^-1 M_-1 + lam^-2 M_-2 + lam^-3 M_-3) U + sources; every matrix D-free;")
print("     no w, r in the six rows.  Rows of the matrices (as linear forms in the scaled variables):")
for v in (y, d, u, e, s, h):
    for k_ in sorted(SC[v], reverse=True):
        print("       (P U)_%s [lam^%+d] = %s" % (v, k_, lean(SC[v][k_])))
    if not SC[v]:
        print("       (P U)_%s = 0 (homogeneous part)" % v)
print("R.2  M1 U = (be d + ga u, e, B y, J u + ga B d + A H s, 0, 0)   [ga = A H c = A chi]")
print("R.3  P W = pu W + m_W(U, r) + ..., powers lam^0..lam^-5, no lam^1:")
for k_ in sorted(SC[w], reverse=True):
    print("       (P W) [lam^%+d] = %s" % (k_, lean(SC[w][k_])))
for k_ in sorted(SC[r], reverse=True):
    print("       (P r/lam^3) [lam^%+d] = %s" % (k_, lean(SC[r][k_])))

C5, C4 = CS[0], CS[-1]
zero(C5 - (J * s + H * w), "R.4 C5")
zero(C4 - (CY * y + CE * e), "R.4 C4")
zero(C5.xreplace(M1), "R.5")
zero(SC[w][-1] - A * (c * Ys * e + B * c * f * py * y), "R.3 m_W^(1)")
for j_ in range(0, 6):
    form = sum(A * cf * v for v in (y, d, u, e, s, h) for i, cf in enumerate(dpoly(ww[v], D)) if 2 * i + WT[v] == 5 - j_)
    if j_ == 0:
        form += I * r + pu * w
    if j_ == 2:
        form += (py * de - bar) * r - m * h
    zero(SC[w].get(-j_, 0) - form, "R.3 m_W^(%d)" % j_)
for j_ in range(0, 6):
    form = sum(cf * v for v in (y, d, u, e, s, h) for i, cf in enumerate(dpoly(kk[v], D)) if 2 * i + WT[v] == j_)
    if j_ == 5:
        form += H * w
    zero(CS.get(j_ - 5, 0) - form, "R.4 C_%d" % j_)
zero(dpoly(kk[y], D)[2] - CY, "k_y2 = CY")
zero(dpoly(kk[e], D)[1] - CE, "k_e1 = CE")
assert len(dpoly(kk[d], D)) == 2 and len(dpoly(kk[u], D)) == 2
print("R.4  constraint = lam^5 (C5 + lam^-1 C4 + ... + lam^-5 C0)(U, W), all D-free, no r:")
for k_ in sorted(CS, reverse=True):
    print("       C%d = %s" % (5 + k_, lean(CS[k_])))
print("     C5 = J s + H w;  C4 = CY y + CE e")
print("R.5  C5(M1 U) = 0 (M1 has zero s and w rows)")
# the pivots: coefficient of u in P e and of s in the constraint are J D + (D-free)
cu = dpoly(a_[u], D)
cs0 = dpoly(kk[s], D)
assert len(cu) == 2 and len(cs0) == 2
zero(cu[1] - J, "pivot u")
zero(cs0[1] - J, "pivot s")
zero(cu[0] - eps_u / c, "pivot u remainder")
zero(cs0[0] - (eps_u / c + X(A * H) - (ld + 2 * kap) * A * H), "pivot s remainder")
print("Pivots: coeff of u in P e = J D + eps_u/c;  coeff of s in (6) = J D + eps_u/c + X(A H) - (ld + 2 kap) A H")

# ---- A7. R.6 ---------------------------------------------------------------------------
section("LAYER A. R.6: the weight-five part of P(constraint)")
PR0 = P(hom(R0))
PS = scaled(PR0, 5)
assert max(PS) == 0, "the lam^6 term of P(6) vanishes"
Lrow = PS[0]
L_struct = sp.expand(T(J) * s + T(H) * w + C5.xreplace({s: M0[s], w: M0[w]}) + C4.xreplace(M1))
zero(Lrow - L_struct, "L = T C5 + C5 M0 + C4 M1")
Lx, Lv, Ls, Lh, Lw, Lr = [sp.expand(Lrow.coeff(v)) for v in (d, u, s, h, w, r)]
zero(Lrow.coeff(y), "L has no y")
zero(Lrow.coeff(e), "L has no e")
zero(Lh - J * I, "h pivot")
zero(Lw - (T(H) + pu * H), "c_w")
zero(Lr - H * I, "r coefficient")
zero(V1 + CE + 4 * m, "F2: V1 + CE = -4 m")
S1 = f * Cd / c + CY
zero(S1 - (2 * f * B * jd / c - 2 * T(f * B)), "F1: f Cd/c + CY = 2 f B jd/c - 2 T(f B)")
zero(Lx - (S1 * be + (V1 + CE) * ga * B), "L_d")
zero(Lv - (S1 * ga + (V1 + CE) * J), "L_u")
zero(Ls - (T(J) + pu * J - 5 * m * A * H), "c_s")
print("L = T C5 + C5 M0 + C4 M1 = L_f(d,u) + c_s s + J I h + c_w W + H I r, with")
print("  L_f = S1 (be d + ga u) - 4 m (ga B d + J u),   S1 := f Cd/c + CY = -2 (T(f B) - f B jd/c) = -2 T(c f B)/c")
print("  c_s = T J + pu J - 5 m A H,   c_w = T H + pu H,   h pivot J I,   r coefficient H I")
print("  (V1 + CE = -4 m and the form of S1 are identities of the abstract layer)")
DEEP = [int(a_.split("=")[1]) if "=" in a_ else 2 for a_ in sys.argv if a_.startswith("--deep")]
if DEEP:
    # Lemma G by brute force: form row i = P(row i-1) in full and read its weights.
    t1 = time.time()
    Ri, top, sizes = PR0, Lrow, [len(sp.Add.make_args(PR0))]  # row 1 = P(6), homogeneous
    for i in range(2, DEEP[0] + 1):
        Ri = P(Ri)
        PSi = scaled(Ri, 4 + i)
        assert max(PSi) == 0, "row %d has weight <= %d" % (i, 4 + i)
        zero(PSi[0] - top.xreplace(M1), "Lemma G: top part of row %d is (top part of row %d) o M1" % (i, i - 1))
        zero(PSi[0].coeff(w) - sp.Integer(0), "no w at top weight of row %d" % i)
        top = PSi[0]
        sizes.append(sum(len(sp.Add.make_args(v)) for v in PSi.values()))
        print("Lemma G, row %d (--deep): %d terms; weight <= %d and the part of weight %d is m_%d o M1, "
              "m_1 = L  [%.0f s]" % (i, sizes[-1], 4 + i, 4 + i, i - 1, time.time() - t1), flush=True)
    print("Lemma G on rows 1..%d: term counts %s" % (DEEP[0], sizes))
# slow factor
null = {y: 0, e: 0, d: A * ga * H, u: -A * be * H, s: Delta, h: 0, r: 0, w: 0}
for v in STATE:
    zero(M1[v].xreplace(null), "null vector in ker M1")
slow = sp.expand(J * Delta * Lw - H * Lrow.xreplace(null))
zero(slow - Delta * (J * T(H) - H * T(J) + A * m * H**2), "slow factor")
zero(Lx * ga - Lv * be - 4 * m * Delta, "L_f on the null direction")
zero(Lrow.xreplace(null) - Delta * (T(J) + pu * J - m * A * H), "L on the null vector")
zero(J * (Lw - (H / J) * (T(J) + pu * J - m * A * H)) - J**2 * (T(H) / J - H * T(J) / J**2 + A * m * H**2 / J**2), "J I G")
print("Slow factor: with (d,u,s) = (A ga H, -A be H, Delta) [ker M1],")
print("  J Delta c_w - H L(null) = Delta (J T H - H T J + A m H^2), from  L_d ga - L_u be = 4 m Delta")
# E1b Step 3
rd, ru = sp.symbols("rd ru")
Mf = sp.Matrix([[0, be, ga, 0], [0, 0, 0, 1], [B, 0, 0, 0], [0, ga * B, J, 0]])
r0 = sp.Matrix([[0, rd, ru, 0]])
r1, r2 = r0 * Mf, r0 * Mf * Mf
zero(r1[0] - B * ru, "Step 3")
zero(r1[3] - rd, "Step 3")
zero(r1[1], "Step 3")
zero(r1[2], "Step 3")
N2 = sp.Matrix([[ga * B, J], [B * be, ga * B]])
rp = sp.Matrix([[rd, ru]]) * N2
zero(r2[0], "Step 3")
zero(r2[3], "Step 3")
zero(r2[1] - rp[0], "Step 3")
zero(r2[2] - rp[1], "Step 3")
zero(N2.det() + B * Delta, "det N2 = -B Delta")
zero(rd * rp[1] - ru * rp[0] - (J * rd**2 - B * be * ru**2), "q(r)")
zero(sp.Matrix([[be, ga], [ga * B, J]]).det() - Delta, "det(phi1, phi2) = Delta")
# E1b Step 4: the 4x4 block with rows r Mf^i, i = 1..4
qf = lambda v: sp.expand(v[0] * (v * N2)[1] - v[1] * (v * N2)[0])
rv = sp.Matrix([[rd, ru]])
Fm = sp.Matrix.vstack(*[r0 * Mf**i for i in range(1, 5)])
zero(sp.Matrix([[B * ru, rd], [B * rp[1], rp[0]]]).det() + B * qf(rv), "Step 4: block on (y, e) = -B q(r)")
zero(Fm.det() - B * qf(rv) * qf(rv * N2), "Step 4: det F = B q(r) q(r N2)")
print("E1b Step 4: det of the rows r Mf^i (i=1..4) on (y,d,u,e) = B q(r) q(r N2), q(r) = det(r, r N2)")
print("E1b Steps 2-3: det(phi1,phi2) = Delta; r Mf = (B ru,0,0,rd); r Mf^2 = (0, r N2, 0); det N2 = -B Delta;")
print("  det(r, r N2) = J rd^2 - B be ru^2")
# transverse degrees (E1a step 4): X y, X d, X e, X(P e) with P e kept as a datum
pe_dat = sp.Symbol("pe_dat")
AA.modes.add(pe_dat)
save = AA.r["P"][e]
AA.r["P"][e] = pe_dat
XPe = sp.expand(P(hom(Xe)) + kap * pe_dat + m * D * e)
AA.r["P"][e] = save
degs = []
for ex in (hom(Xy), hom(Xd), hom(Xe), XPe):
    row = []
    for v in (y, d, u, e, pe_dat):
        cf = sp.expand(ex.coeff(v))
        row.append(-1 if cf == 0 else len(dpoly(cf, D)) - 1)
    degs.append(tuple(row))
print("Transverse D-degrees on (y,d,u,e,Pe) [-1 = absent]:", degs)
assert all(a1 <= b1 for ra, rb in zip(degs, [(0, 0, 0, 0, -1), (0, 0, 1, -1, -1), (2, 1, 1, 0, -1), (2, 2, 2, 1, 0)])
           for a1, b1 in zip(ra, rb))
NCHECK[0] += 1
# source derivative orders
def order(ex):
    best = {}
    for v in FORCING(sp.expand(ex)):
        i = 0
        while v.name[i] in OPS:
            i += 1
        best[v.name[i:]] = max(best.get(v.name[i:], 0), i)
    return dict(sorted(best.items()))


print("Orders of derivatives of the forcings (number of T/X/P applied):")
for name, ex in (("P e", Pe), ("X e", Xe), ("P s", Ps), ("(6)", R0), ("P w", Pw), ("P r", Pr)):
    print("   %-4s %s" % (name, order(ex)))

# =====================================================================================
# Layer K: concrete coefficients
# =====================================================================================
section("LAYER K. Concrete coefficients (rows.py's free setting: T rho = t rho, T b = g b, T A = T dp = 0, X rho = z rho ell, X a = -ell k a)")
a, rho, b, t, z, k, q, C, dp, sigma = sp.symbols("a rho b t z k q C dp sigma")
BASE_NAMES |= {v.name for v in (a, rho, b, t, z, k, q, C, dp, sigma)}
ell, L = 1 / (b * rho), A / b
omega, eta = L / rho**2, L**2 / rho**2
g = -q - t
KA = Alg({rho: t * rho, b: g * b, A: 0, dp: 0, D: 0}, {rho: z * rho * ell, a: -ell * k * a, D: 0}, STATE + [sigma])
KA.r["P"][sigma] = -C * D * sigma
c_k = -ell
VAL = {
    c: c_k, de: -1 / b, B: -1 / rho**2, A: A, H: rho * (g - eta * t), kap: ell * k,
    m: KA.X(omega) - ell * k * omega, al: -eta * t, be: k - eta * z, f: c_k * (1 + eta),
    py: -2 * omega * t, pd: -2 * omega * z, pu: 2 * eta * t, bar: 2 * A * t / (b**2 * rho**2),
    jy: -ell * k, jd: ell * q, ju: KA.X(L) + ell * k * L,
    ly: -ell * (q + (1 + eta) * t), ld: -ell * (1 + eta) * z, lu: ell * (q + (1 + eta) * t) * L,
    ph1: -(1 + eta) / 2 * sigma, ph2: -omega * sigma, ph3: sp.Integer(0), ph4: c_k * (1 + eta) * sigma / 2,
    phh: dp * sigma / b,
}
VALN = {v.name: ex for v, ex in VAL.items()}


def spec(ex):
    """specialize an abstract expression: every atom word(base) goes to word applied to the value"""
    ex = sp.expand(ex)
    sub = {}
    for v in ex.free_symbols:
        name = v.name
        i = 0
        while i < len(name) and name[i] in OPS and name[i:] not in BASE_NAMES:
            i += 1
        word, base = name[:i], name[i:]
        if base not in VALN:
            assert not word or base in ("h", "s"), name
            continue
        img = VALN[base]
        for op in reversed(word):
            img = KA.app(op, img)
        sub[v] = img
    return sp.expand(ex.xreplace(sub))


for name, ex in (("ell", ell), ("L", L), ("omega", omega), ("eta", eta), ("g", g)):
    print("  %-6s = %s" % (name, lean_factored(sp.factor(ex))))
print("values of the abstract coefficients:")
for v in COEF:
    print("  %-6s = %s" % (v.name, lean_factored(sp.factor(VAL[v])) if VAL[v].free_symbols else VAL[v]))
print("forcings: ph1 = Q sigma (Q = -(1+eta)/2), ph2 = -omega sigma, ph3 = 0, ph4 = f sigma/2, phh = dp sigma/b;  P sigma = -C D sigma")
# the identities
zero(KA.T(VAL[c]) + VAL[jd], "K jd: T c + jd = 0")
zero(VAL[al] * VAL[de] - KA.T(VAL[de]) - VAL[c] * VAL[H], "K defect: al de - T de = c H")
zero(VAL[pu] - A * VAL[bar], "K bar: pu = A bar")
zero(KA.T(A), "K ta")
zero(VAL[jy] + VAL[kap], "K jy + kap = 0")
zero(VAL[de] - VAL[c] * rho, "K de = c rho")
zero(spec(ga) - A * (c_k * VAL[H]), "K ga = A chi")
zero(spec(J) - (1 + eta) * VAL[be], "K J = (1+eta) be")
zero(spec(I) - 1 / (b * rho**2), "K I' = 1/(b rho^2)")
zero(spec(Delta) - ((1 + eta) * VAL[be]**2 + A**2 * (c_k * VAL[H])**2 / rho**2), "K Delta")
zero(VAL[f] * VAL[B] - (1 + eta) / (b * rho**3), "K f B0")
Shat_times = (q - t) * (1 + eta) + eta * q  # (1+eta) * hat S
zero(spec(S1) * (1 + eta) + 4 * VAL[f] * VAL[B] * Shat_times, "K S1 = -4 f B0 hat S")
zero(2 * Shat_times * VAL[c] * VAL[f] * VAL[B] - (1 + eta) * KA.T(VAL[c] * VAL[f] * VAL[B]), "K hat S = T log(c f B0)/2")
zero(VAL[c] * VAL[f] * VAL[B] + (1 + eta) / (b**2 * rho**4), "K c f B0")
zero(Shat_times - (2 * q * (1 + eta) + VAL[H] / rho), "K hat S = 2 q + H/(rho (1+eta))")
zero(VAL[H] + rho * (q + (1 + eta) * t), "K H = -rho (q + (1+eta) t)")
zero(spec(Lw) - (KA.T(VAL[H]) + VAL[pu] * VAL[H]), "K c_w")
zero(VAL[pu] - 2 * g + 2 * VAL[H] / rho, "K pu - 2 T log b = -2 H/rho (E2b Step 3)")
zero(spec(J) * VAL[c] / (-(1 + eta) / 2) - 2 * VAL[be] / (b * rho), "K J c/Q = 2 be/(b rho) (E2b Step 3)")
print("identities: T c + jd = 0;  al de - T de = c H;  pu = A bar;  T A = 0;  jy + kap = 0;  de = c rho;")
print("  ga = A chi;  J = (1+eta) be;  I = 1/(b rho^2);  Delta = (1+eta) be^2 + A^2 chi^2/rho^2;")
print("  S1 = -4 f B0 hat S with hat S = q - t + eta q/(1+eta) = (1/2) T log(c f B0),  c f B0 = -(1+eta)/(b^2 rho^4)")
print("  hat S = 2 q + H/(rho (1+eta));  H = -rho (q + (1+eta) t);  pu - 2 T log b = -2 H/rho;  J c/Q = 2 be/(b rho)")
print("concrete values of the derived coefficients:")
for name, ex in (("J", J), ("M", M), ("I", I), ("U1", U1), ("U2", U2), ("V1", V1), ("Cd", Cd), ("CY", CY),
                 ("CE", CE), ("Ys", Ys), ("eps_y", eps_y), ("eps_d", eps_d), ("eps_u", eps_u),
                 ("nu_y", nu_y), ("nu_d", nu_d), ("nu_u", nu_u), ("sg_y", sg_y), ("sg_d", sg_d), ("sg_u", sg_u),
                 ("c_s", Ls), ("c_w", Lw)):
    v = spec(ex)
    fx = sp.factor(v)
    print("  %-6s = %s" % (name, lean_factored(fx)))
# concrete sources (15), (16)
xs_, xxs_ = sp.Symbol("Xsigma"), sp.Symbol("XXsigma")
Qk = -(1 + eta) / 2
Se_k = spec(S_e / c)
zero(Se_k - (Se_k.coeff(xs_) * xs_ + Se_k.coeff(sigma) * sigma), "(15) Pe form")
zero(Se_k.coeff(xs_) - Qk / c_k, "(15) Pe leading")
assert Se_k.coeff(sigma).free_symbols.isdisjoint({D, C})
zero(Se_k.coeff(sigma) - (KA.X(Qk) + VAL[ju] * omega + VAL[be] * VAL[f] / 2 - VAL[de] * dp / b) / c_k, "o_e")
Sx_k = spec(S_x)
zero(Sx_k - Sx_k.coeff(sigma) * sigma, "(15) Xe form")
lead_x = -VAL[f] * (omega + C / 2) * D
tail_x = sp.expand(Sx_k.coeff(sigma) - lead_x)
assert tail_x.free_symbols.isdisjoint({D, C})
zero(tail_x - (VAL[ly] * Qk - VAL[lu] * omega + KA.T(VAL[f]) / 2), "o_x")
Ss_k = spec(S_s)
zero(Ss_k.coeff(xs_) + omega, "(15) Ps leading")
tail_s = sp.expand(Ss_k - Ss_k.coeff(xs_) * xs_)
zero(tail_s - tail_s.coeff(sigma) * sigma, "(15) Ps form")
assert tail_s.coeff(sigma).free_symbols.isdisjoint({D, C})
zero(tail_s.coeff(sigma) - (VAL[pd] * VAL[f] / 2 - VAL[m]), "o_s")
S0_k = spec(S_0)
gc = c_k**2 * (1 / rho**2 + (omega + C)**2)
rest = sp.expand(S0_k - Qk / c_k * (xxs_ + gc * D**2 * sigma))
zero(rest - rest.coeff(xs_) * xs_ - rest.coeff(sigma) * sigma, "(16) form")
assert rest.coeff(xs_).free_symbols.isdisjoint({D, C, sp.Symbol("TC"), sp.Symbol("XC")})
csig = sp.expand(rest.coeff(sigma))
assert len(dpoly(csig, D)) <= 2
assert sp.Poly(csig, C, sp.Symbol("TC"), sp.Symbol("XC")).total_degree() <= 1
Sw_k = spec(S_w)
print("sources (15): in P e:  (Q/c) X sigma + o_e sigma;   in X e:  -f (omega + C/2) D sigma + o_x sigma;")
print("              in P s:  -omega X sigma + o_s sigma     (o_e, o_x, o_s free of D and of C)")
print("  o_e = %s" % lean_factored(sp.factor(Se_k.coeff(sigma))))
print("  o_x = %s" % lean_factored(sp.factor(tail_x)))
print("  o_s = %s" % lean_factored(sp.factor(tail_s.coeff(sigma))))
print("source (16) in (6): (Q/c)(X^2 sigma + g_c D^2 sigma) + o_1 X sigma + (o_01 D + o_00) sigma,")
print("  o_1 free of D, C, TC, XC; o_01, o_00 of total degree <= 1 in (C, TC, XC)")
print("  o_1  = %s" % lean_factored(sp.factor(rest.coeff(xs_))))
print("  o_01 = %s" % lean_factored(sp.factor(dpoly(csig, D)[1])))
print("  o_00 = %s" % lean_factored(sp.factor(dpoly(csig, D)[0])))
print("source in P w: orders", {v.name for v in Sw_k.free_symbols if "sigma" in v.name})

# =====================================================================================
# Layer F: (4) from the strain equations
# =====================================================================================
section("LAYER F. (4) from the strain equations, two routes")
Ty, Tu, Xy_, Xd_ = sp.symbols("Ty Tu Xy Xd")
target = {
    Ty: spec(Py) - omega * D * y, Tu: spec(Pu) - omega * D * u, Xy_: spec(Xy), Xd_: spec(Xd),
}
# route 1: chart (m, phi, psi), metric diag(a^2, rho^2, ell^2); d/dm = a T, d/dphi = D, d/dpsi = X
CH = Alg(KA.r["T"], KA.r["X"], [])
CH.r["T"].update({y: Ty, d: e - omega * D * d, u: Tu})
CH.r["X"].update({y: Xy_, d: Xd_, u: s + c_k * (-1 / rho**2) * D * d})
coord = [lambda ex: a * CH.T(ex), lambda ex: D * ex, lambda ex: CH.X(ex)]
vv = [(y - L * u) / a, u, d / ell]
G0 = sp.diag(a**2, rho**2, ell**2)
jac = sp.Matrix(3, 3, lambda i, j: coord[j](vv[i]))
E = G0 * jac + jac.T * G0 + sp.Matrix(3, 3, lambda i, j: sum(vv[k_] * coord[k_](G0[i, j]) for k_ in (0, 2)))  # d/dphi of the metric is 0
Pvec = sp.Matrix([1 / a, omega, 0])
eqs = list((E + sigma * G0) * Pvec + sp.Matrix([0, 0, h / b])) + [(G0.inv() * E).trace() / 2 + sigma]
eqs = [sp.expand(q_) for q_ in eqs]
unk = [Ty, Tu, Xy_, Xd_]
M4 = sp.Matrix(4, 4, lambda i, j: sp.expand(eqs[i].coeff(unk[j])))
n4 = sp.Matrix([sp.expand(eqs[i] - sum(M4[i, j] * unk[j] for j in range(4))) for i in range(4)])
assert all(q_.free_symbols.isdisjoint(unk) for q_ in n4)
M4i = M4.inv().applyfunc(sp.factor)
for i, v in enumerate(unk):
    # (unknown - target) = sum_j M4i[i,j] eq_j
    zero(sum(M4i[i, j] * eqs[j] for j in range(4)) - (v - target[v]), "F chart row %s" % v)
print("the four strain equations in the chart (each = 0):")
for i, q_ in enumerate(eqs):
    print("   E%d = %s" % (i + 1, lean(q_)))
print("route 1 (chart): with E1,E2,E3 the m, phi, psi components of (E + sigma G0) P + (h/b) dpsi and E4 = tr(G0^-1 E)/2 + sigma:")
for i, name in enumerate(("T y - [..]", "T u - [..]", "X y - [..]", "X d - [..]")):
    print("   %-11s = %s" % (name, " + ".join("(%s)*E%d" % (lean_factored(M4i[i, j]), j + 1) for j in range(4) if M4i[i, j] != 0)))
# route 2: orthonormal frame E1 = T, E2 = N, E3 = R/rho; v = aT E1 + d E2 + rho u E3
FR = Alg({rho: t * rho, b: g * b, A: 0, D: 0}, {D: 0}, [])
Nrho = z * rho  # N rho = z rho; N = X/ell
FR.r["X"][rho] = z * rho * ell
FR.r["T"].update({y: Ty, d: e - omega * D * d, u: Tu})
FR.r["X"].update({y: Xy_, d: Xd_, u: s + c_k * (-1 / rho**2) * D * d})
aT = y - L * u
N_ = lambda ex: FR.X(ex) / ell
nab = [
    [FR.T(aT) - k * d, FR.T(d) + k * aT, FR.T(rho * u)],
    [N_(aT) - q * d, N_(d) + q * aT, N_(rho * u)],
    [D * aT / rho - rho * u * t, D * d / rho - rho * u * z, D * u + t * aT + z * d],
]
Sym = lambda i, j: nab[i][j] + nab[j][i]
Pfr = [1, 0, omega * rho]
rhs = [-sigma, -h * rho - 0, -sigma * omega * rho]
feqs = [sp.expand(sum(Sym(i, j) * Pfr[i] for i in range(3)) - rhs[j]) for j in range(3)]
feqs.append(sp.expand(nab[0][0] + nab[1][1] + nab[2][2] + sigma))
solf = sp.solve(feqs, unk, dict=True)[0]
for v in unk:
    zero(solf[v] - target[v], "F frame row %s" % v)
print("route 2 (frame, connection coefficients k, q, t, z, no coordinates): the same four rows. ")
print("   Inputs of route 2: nabla_T T = k N, nabla_N T = q N, T rho = t rho, N rho = z rho, T b = -(q+t) b, T A = 0.")
print("   Inputs of route 1: X a = -ell k a, T ell = q ell (as T b = -(q+t) b), T rho = t rho, X rho = z rho ell, T A = 0.")
print("(4) concretely:")
print("   P y = al y + be d + A chi u + Q sigma,   P u = B0 D y + py y + pd d + pu u - omega sigma,")
print("   X y = c e + de h + jy y + jd d + ju u,   X d = f D u + ly y + ld d + lu u + f sigma/2")

# =====================================================================================
# Layer C: cross-check against rows.py
# =====================================================================================
section("LAYER C. Cross-check against swarm/X186/review/rows.py (run unchanged)")
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    G = runpy.run_path("swarm/X186/review/rows.py")
print("rows.py prints:")
for line in buf.getvalue().strip().splitlines():
    print("   |", line)
rh, xs_r, xxs_r = G["rh"], G["xs"], G["xxs"]
TO_ROWS = {Xh: rh / A, Xs: (w - rh / A) / A, r: rh, xs_: xs_r, xxs_: xxs_r}
SRC0 = {sigma: 0, xs_r: 0, xxs_r: 0}


def conc(ex):
    return sp.expand(spec(ex).xreplace(TO_ROWS))


pairs = [
    ("Py", conc(Py), G["Py"]), ("Pu", conc(Pu), G["Pu"]), ("Xy", conc(Xy), G["Xy"]), ("Xd", conc(Xd), G["Xd"]),
    ("Pe", conc(Pe), G["Pe"]), ("Xe", conc(Xe), G["Xe"]), ("Ps", conc(Ps), G["Ps"]),
    ("constraint row", conc(R0), G["row"]),
    ("Pw (homogeneous)", conc(Pw).xreplace(SRC0), G["Pw"].xreplace(SRC0)),
    ("Pw source kept by rows.py", conc(A * (as_[e] * S_x + as_[d] * ph4 + as_[y] * ph3)),
     G["Pw"] - G["Pw"].xreplace(SRC0)),
    ("row1 = L", conc(Lrow), G["row1"]),
    ("fast = L_f", conc(Lx * d + Lv * u), G["fast"]),
    ("lead = C5", conc(C5), G["lead"]),
]
for name, mine, theirs in pairs:
    zero(mine - theirs, "C " + name)
    print("   %-20s agrees (%d terms)" % (name, len(sp.Add.make_args(sp.expand(theirs)))))
for v, vr in zip(STATE, G["base"]):
    zero(conc(M1[v]) - G["M1"][vr], "C M1 %s" % v)
    zero(conc(M0[v]) - G["M0"][vr], "C M0 %s" % v)
print("   M1, M0 (8 rows each) agree")
zero(conc(slow) - G["slow_times_JDelta"], "C slow")
print("   slow_times_JDelta    agrees")
# exact random evaluation of the big identities, no polynomial algebra
rand_eval([(conc(R0), G["row"], "constraint"), (conc(Pw).xreplace(SRC0), G["Pw"].xreplace(SRC0), "Pw"),
           (conc(Lrow), G["row1"], "row1"), (conc(Pe), G["Pe"], "Pe"), (conc(Ps), G["Ps"], "Ps"),
           (conc(Xe), G["Xe"], "Xe")])
print("   random rational points (3 each, exact): constraint, Pw, row1, Pe, Ps, Xe agree")

# =====================================================================================
# Layer L: certificates for `linear_combination`
# =====================================================================================
section("LAYER L. Certificates: each row as one `linear_combination` of the bracket instance and the hypotheses")
print("Model of the Lean proof: `have h := comm x; rw [rows] at h; simp only [map_add, Leibniz rules] at h;")
print("linear_combination e*h + sum mu_i*hyp_i (+ Q*inv)`. Atoms X y, P y, ... are NOT substituted here; ci is an")
print("independent symbol with c*ci = 1 (inv), X ci = -ci^2 X c, T ci = ci^2 jd. Each line below was checked as a")
print("polynomial identity:  goal.lhs - goal.rhs = sum (multiplier)*(hyp.lhs - hyp.rhs).")
ci = sp.Symbol("ci")
BASE_NAMES.add("ci")


def red(ex):
    """the representative written in Lean: c^-n becomes ci^n, monomials never hold both"""
    ex = sp.expand(ex)
    out = ex.replace(lambda v: v.is_Pow and v.base == c and v.exp.is_negative, lambda v: ci**(-v.exp))
    for term in sp.Add.make_args(sp.expand(out)):
        pw = term.as_powers_dict()
        assert pw.get(c, 0) >= 0 and (pw.get(c, 0) == 0 or pw.get(ci, 0) == 0)
    return sp.expand(out)


RAW = Alg({c: -jd, de: al * de - c * H, A: 0, D: 0, ci: ci**2 * jd}, {D: 0, ci: -ci**2 * sp.Symbol("Xc")}, [])
RAW.modes = set(AA.modes)


def at(name):
    v = sp.Symbol(name)
    RAW.modes.add(v)
    return v


def divide_inv(E):
    """E = Q*(c*ci - 1) + rem, rem without monomials holding both c and ci"""
    Q, rem = 0, 0
    for term in sp.Add.make_args(sp.expand(E)):
        pw = term.as_powers_dict()
        n = min(pw.get(c, 0), pw.get(ci, 0))
        base = term / (c * ci)**n
        rem += base
        Q += base * sum((c * ci)**i for i in range(n))
    return sp.expand(Q), sp.expand(rem)


CERTS = {}


SIZES = {}


def certify(name, G, hyps, use_inv=False):
    """hyps: list of (label, H = lhs - rhs, pivot atom). Returns the multipliers."""
    E = sp.expand(G)
    used = []
    for label, Hh, piv in hyps:
        Hh = sp.expand(Hh)
        if isinstance(piv, tuple):  # a fixed multiplier
            mu = piv[0]
        else:
            den = Hh.coeff(piv)
            assert den in (1, -1), (name, label, den)
            mu = sp.expand(E.coeff(piv) / den)
        if mu == 0:
            continue
        E = sp.expand(E - mu * Hh)
        assert isinstance(piv, tuple) or piv not in E.free_symbols, (name, label)
        used.append((label, mu))
    if use_inv:
        Q, E = divide_inv(E)
        if Q != 0:
            used.append(("p.inv", Q))
    zero(E, "certificate " + name)
    # independent re-check of the stated combination
    tot = sp.expand(G - sum(mu * (c * ci - 1 if label == "p.inv" else dict((l_, h_) for l_, h_, _ in hyps)[label])
                            for label, mu in used))
    zero(tot, "certificate re-check " + name)
    CERTS[name] = used
    print("  %-10s linear_combination  %s" % (name, " + ".join("(%s)*%s" % (lean(mu), label) for label, mu in used)
                                               if sum(len(str(mu)) for _, mu in used) < 900 else
                                               "[%d multipliers, %d terms in all; see the generated Lean file]"
                                               % (len(used), sum(len(sp.Add.make_args(mu)) for _, mu in used))))
    # size of the problem `ring` has to normalize: goal, and the products multiplier*(hyp.lhs - hyp.rhs)
    hd = dict((l_, h_) for l_, h_, _ in hyps)
    hd["p.inv"] = c * ci - 1
    nt = lambda ex: len(sp.Add.make_args(sp.expand(ex))) if sp.expand(ex) != 0 else 0
    atoms = set(sp.expand(G).free_symbols)
    for label, mu in used:
        atoms |= sp.expand(hd[label]).free_symbols | sp.sympify(mu).free_symbols
    SIZES[name] = (nt(G), sum(nt(mu * hd[label]) for label, mu in used), len(atoms))
    print("  %-10s   [size for ring: goal %d monomials, products %d monomials, %d atoms]"
          % ("", SIZES[name][0], SIZES[name][1], SIZES[name][2]))
    return used


aXy, aXd, aXu, aXe, aXs, aXh = [at(n_) for n_ in ("Xy", "Xd", "Xu", "Xe", "Xs", "Xh")]
aPy, aPd, aPu, aPe, aPs, aPh, aPw, aPr = [at(n_) for n_ in ("Py", "Pd", "Pu", "Pe", "Ps", "Ph", "Pw", "Pr")]
aPXh, aPXs, aXphh = at("PXh"), at("PXs"), sp.Symbol("Xphh")
ROWH = [("q.Xy", aXy - Xy, aXy), ("q.Xd", aXd - Xd, aXd), ("q.Xu", aXu - Xu, aXu),
        ("q.Py", aPy - Py, aPy), ("q.Pu", aPu - Pu, aPu), ("q.Pd", aPd - e, aPd), ("q.Ph", aPh - phh, aPh)]
# A1: h := comm y, after rw [Py, Xy] and Leibniz
h1 = RAW.X(Py) - (RAW.P(Xy) + kap * Py + m * D * y)
certify("cPe", c * aPe - cPe, [("h", h1, (sp.Integer(-1),))] + ROWH)
Pe_red = red(Pe)
certify("Pe", aPe - Pe_red, [("cPe", c * aPe - cPe, (ci,))], use_inv=True)
# A2: h := comm d, after rw [Pd, Xd]
h2 = aXe - (RAW.P(Xd) + kap * e + m * D * d)
certify("Xe", aXe - Xe, [("h", h2, aXe)] + ROWH)
# A3: h := comm u, after rw [Pu, Xu]
h3 = RAW.X(Pu) - (RAW.P(Xu) + kap * Pu + m * D * u)
certify("Ps", aPs - Ps, [("h", h3, aPs)] + ROWH)
# A4: h := comm e, after rw [Pe, Xe]
h4 = RAW.X(Pe_red) - (RAW.P(Xe) + kap * Pe_red + m * D * e)
R0_red = red(R0)
THM = [("Pe", aPe - Pe_red, aPe), ("Xe", aXe - Xe, aXe), ("Ps", aPs - Ps, aPs)]
WR = [("q.w", w - aXh - A * aXs, w), ("q.r", r - A * aXh, r)]
certify("constraint", R0_red, [("h", h4, (sp.Integer(1),))] + THM[:2] + ROWH + WR[:1], use_inv=True)
# A5: P r and P w.  hh := comm h (after rw [Ph]); hs := comm s (after rw [Ps]);
#     hPr : P r = A * P (X h)   and   hPw : P w = P (X h) + A * P (X s)   (from q.r, q.w, Pmul, ta)
hh = aXphh - (aPXh + kap * phh + m * D * h)
hs = RAW.X(Ps) - (aPXs + kap * Ps + m * D * s)
certify("Pr", aPr - Pr, [("hPr", aPr - A * aPXh, aPr), ("hh", hh, aPXh)])
certify("Pw", aPw - Pw, [("hPw", aPw - aPXh - A * aPXs, aPw), ("hh", hh, aPXh), ("hs", hs, aPXs)]
        + THM[:2] + ROWH + WR + [("p.bar", pu - A * bar, pu)])
print("  (in `Pw` the last multiplier is on p.bar : pu = A*bar)")

# small identities of section 4 in the form a Lean file would hold them (ci independent)
JL, ML = ci * be * f, ci * (-m - ju * B)
CEL = ML * c - U1 - m
S1L = f * Cd * ci + CY
print("  identities of the abstract layer with J := ci*be*f, M := ci*(-m - ju*B), CE := M*c - U1 - m, S1 := f*Cd*ci + CY:")
certify("F2", V1 + CEL + 4 * m, [], use_inv=True)
certify("F1", S1L - (2 * f * B * jd * ci - 2 * RAW.T(f * B)), [], use_inv=True)
LdL = JL * Cd + H * A * V1 * c * B + CY * be + CEL * ga * B
LuL = JL * V1 + H * A * Cd * f + CY * ga + CEL * JL
LsL = RAW.T(JL) + JL * pu + H * A * (V1 - m) + CEL * A * H
certify("L_d", LdL - (S1L * be - 4 * m * ga * B), [], use_inv=True)
certify("L_u", LuL - (S1L * ga - 4 * m * JL), [], use_inv=True)
certify("c_s", LsL - (RAW.T(JL) + pu * JL - 5 * m * A * H), [], use_inv=True)
certify("null", LdL * ga - LuL * be - 4 * m * (be * JL - ga**2 * B), [], use_inv=True)
print("  (null: L_d*ga - L_u*be = 4*m*(be*J - ga^2*B), with L_d, L_u in the raw forms of section 4)")
# the certificates once more at random rational points (no polynomial algebra)
rng_pairs = []
for name_, G_, hyps_ in (("cPe", c * aPe - cPe, [("h", h1)] + [(l_, h_) for l_, h_, _ in ROWH]),
                          ("constraint", R0_red, [("h", h4)] + [(l_, h_) for l_, h_, _ in THM[:2] + ROWH + WR])):
    table = dict(hyps_)
    table["p.inv"] = c * ci - 1
    rng_pairs.append((G_, sum(mu * table[label] for label, mu in CERTS[name_]), "certificate " + name_))
rand_eval(rng_pairs)
print("  certificates cPe and constraint also hold at random rational points (exact)")

# =====================================================================================
# Lean draft
# =====================================================================================
GREEK = {"de": "δ", "kap": "κ", "al": "α", "be": "β", "ph1": "φ₁", "ph2": "φ₂", "ph3": "φ₃", "ph4": "φ₄", "phh": "φh"}
COEFN = {v.name for v in COEF} | {"ci", "D"}
MODEN = {v.name for v in STATE + FORC}


def split_atom(name):
    i = 0
    while i < len(name) and name[i] in OPS and name[i:] not in BASE_NAMES:
        i += 1
    return name[:i], name[i:]


def l2atom(sym):
    word, base = split_atom(sym.name)
    assert base in COEFN or base in MODEN, sym
    out = ("g." if base in COEFN else "z.") + GREEK.get(base, base)
    for op in reversed(word):
        out = "p.%s %s" % (op, out if " " not in out else "(" + out + ")")
    return out if not word else "(" + out + ")"


def is_mode_atom(sym):
    return split_atom(sym.name)[1] in MODEN


def l2(ex, nonum=False):
    """Lean term over g : Data R, p : Frame g, z : State R. The mode atom is the last factor of each
    monomial (so that Pmul applies). nonum: no numerals and no powers (safe under simp with Leibniz)."""
    ex = sp.expand(ex)
    if ex == 0:
        return "0"
    terms = []
    for term in sp.Add.make_args(ex):
        cf, rest = term.as_coeff_Mul()
        assert cf.is_Integer, term
        pw = {} if rest == 1 else rest.as_powers_dict()
        coefs = sorted([v for v in pw if not is_mode_atom(v)], key=lambda v: (len(split_atom(v.name)[0]), v.name))
        modes = [v for v in pw if is_mode_atom(v)]
        assert len(modes) <= 1 and all(pw[v] == 1 for v in modes), term
        fs = []
        for v in coefs + modes:
            n_ = int(pw[v])
            assert n_ > 0
            fs += [l2atom(v)] * n_ if nonum else [l2atom(v) if n_ == 1 else "%s^%d" % (l2atom(v), n_)]
        body = "*".join(fs) if fs else "1"
        n_, sgn = abs(int(cf)), ("-" if cf < 0 else "+")
        if nonum and n_ > 1:
            terms += [(sgn, body)] * n_
        else:
            terms.append((sgn, body if n_ == 1 else ("%d*%s" % (n_, body) if fs else str(n_))))
    out = terms[0][1] if terms[0][0] == "+" else "-" + terms[0][1]
    for sgn, body in terms[1:]:
        out += " %s %s" % (sgn, body)
    return out


def wrap(text, indent="      ", width=100):
    words, lines, cur = text.split(" "), [], ""
    for wd in words:
        if cur and len(cur) + len(wd) + 1 > width:
            lines.append(cur)
            cur = wd
        else:
            cur = wd if not cur else cur + " " + wd
    lines.append(cur)
    return ("\n" + indent).join(lines)


LABEL = {"cPe": "cPe q", "Pe": "Pe q", "Xe": "Xe q", "Ps": "Ps q"}


def cert_lean(name):
    return wrap(" + ".join("(%s)*%s" % (l2(mu), LABEL.get(label, label)) for label, mu in CERTS[name]), "    ")


SIMP = "simp only [map_add, map_sub, map_neg, p.Xmul, p.Pmul, p.Tmul, p.TD, p.XD, p.jd, p.defect, p.ta"
LEAN = """/-
GENERATED by swarm/M288/rows_check.py. NOT COMPILED: no Lean toolchain was reachable from the lane's
sandbox. Treat as text to paste. What IS checked (by the generator, exactly): every statement below, and
every `linear_combination` as a polynomial identity in the atoms, under this model of the proof state:
`h` is the bracket instance after `rw` with the rows and after Leibniz expansion down to atoms.
The simp calls and the small lemmas X_one, T_one, Xci, Tci are untested Lean.

Mathematics: swarm/M288/rows_identities.md, section 2 (layer A). Names follow
QS.Meridian.High.Data (lean-pressure/QS/Proofs/ZeroJoinHighSystem.lean); here the variables are
unscaled, D = i n is a field of Data, and the rows carry forcing terms φ₁..φ₄, φh.
-/
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Group.Hom.Defs

namespace QS.FlatRows

/-- Coefficients of the rows (4). -/
structure Data (R : Type) where
  c : R
  ci : R
  δ : R
  B : R
  A : R
  H : R
  κ : R
  m : R
  α : R
  β : R
  f : R
  py : R
  pd : R
  pu : R
  bar : R
  jy : R
  jd : R
  ju : R
  ly : R
  ld : R
  lu : R
  D : R

/-- T, X are derivations; P = T + ω D on modes, so P (a*b) = T a*b + a*P b. `comm` is (Br). -/
structure Frame {R : Type} [CommRing R] (g : Data R) where
  T : R →+ R
  X : R →+ R
  P : R →+ R
  Tmul : ∀ a b, T (a*b) = T a*b + a*T b
  Xmul : ∀ a b, X (a*b) = X a*b + a*X b
  Pmul : ∀ a b, P (a*b) = T a*b + a*P b
  TD : T g.D = 0
  XD : X g.D = 0
  comm : ∀ x, X (P x) = P (X x) + g.κ*P x + g.m*g.D*x
  inv : g.c*g.ci = 1
  jd : T g.c = -g.jd
  defect : T g.δ = g.α*g.δ - g.c*g.H
  ta : T g.A = 0
  bar : g.pu = g.A*g.bar

structure State (R : Type) where
  y : R
  d : R
  u : R
  e : R
  s : R
  h : R
  w : R
  r : R
  φ₁ : R
  φ₂ : R
  φ₃ : R
  φ₄ : R
  φh : R

variable {R : Type} [CommRing R] {g : Data R}

/-- The rows (4) with forcing, and the definitions of e, s, w, r. -/
structure Rows (p : Frame g) (z : State R) : Prop where
  Py : p.P z.y = PYROW
  Pu : p.P z.u = PUROW
  Xy : p.X z.y = XYROW
  Xd : p.X z.d = XDROW
  Pd : p.P z.d = z.e
  Xu : p.X z.u = z.s + g.c*g.B*g.D*z.d
  Ph : p.P z.h = z.φh
  w : z.w = p.X z.h + g.A*p.X z.s
  r : z.r = g.A*p.X z.h

namespace Frame

variable (p : Frame g)

theorem X_one : p.X 1 = 0 := by
  have h := p.Xmul 1 1
  simp only [mul_one, one_mul] at h
  linear_combination -h

theorem T_one : p.T 1 = 0 := by
  have h := p.Tmul 1 1
  simp only [mul_one, one_mul] at h
  linear_combination -h

theorem Xci : p.X g.ci = -(g.ci*g.ci*p.X g.c) := by
  have h := congrArg p.X p.inv
  rw [p.Xmul, p.X_one] at h
  linear_combination g.ci*h - (p.X g.ci)*p.inv

theorem Tci : p.T g.ci = g.ci*g.ci*g.jd := by
  have h := congrArg p.T p.inv
  rw [p.Tmul, p.T_one, p.jd] at h
  linear_combination g.ci*h - (p.T g.ci)*p.inv

end Frame

namespace Rows

variable {p : Frame g} {z : State R} (q : Rows p z)
include q

/-- A1, form c * P e. -/
theorem cPe : g.c*p.P z.e =
      CPE := by
  have h := p.comm z.y
  rw [q.Py, q.Xy] at h
  SIMP] at h
  linear_combination
    CERT_CPE

/-- A1: P e = J D u + γ B D d + M D y + α e + A H s + H h + ci (ε_y y + ε_d d + ε_u u + S_e). -/
theorem Pe : p.P z.e =
      PE := by
  linear_combination
    CERT_PE

/-- A2: X e = f B D² y + D ((f py + lu B) y + U₁ d + U₂ u) + ν_y y + ν_d d + ν_u u + (ld + κ) e + S_x. -/
theorem Xe : p.X z.e =
      XE := by
  have h := p.comm z.d
  rw [q.Pd, q.Xd] at h
  SIMP] at h
  linear_combination
    CERT_XE

/-- A3: P s = D (Y_s y + C_d d + V₁ u + I h) + ς_y y + ς_d d + ς_u u + py c e + pu s + py δ h + S_s. -/
theorem Ps : p.P z.s =
      PS := by
  have h := p.comm z.u
  rw [q.Pu, q.Xu] at h
  SIMP] at h
  linear_combination
    CERT_PS

/-- A4, the constraint (6): H w + Σ k_x x + S_0 = 0, every coefficient explicit. No r, no inverse of A. -/
theorem constraint :
      CONSTRAINT = 0 := by
  have h := p.comm z.e
  rw [q.Pe, q.Xe] at h
  SIMP, p.Xci, p.Tci] at h
  linear_combination
    CERT_CONSTRAINT

/-- A5. -/
theorem Pr : p.P z.r =
      PR := by
  have hPr : p.P z.r = g.A*p.P (p.X z.h) := by rw [q.r, p.Pmul, p.ta]; ring
  have hh := p.comm z.h
  rw [q.Ph] at hh
  linear_combination
    CERT_PR

/-- A5: P w = pu w + (I D + py δ - bar) r - m D h + A Σ w_x x + S_w. Uses pu = A bar; no inverse of A. -/
theorem Pw : p.P z.w =
      PW := by
  have hPw : p.P z.w = p.P (p.X z.h) + g.A*p.P (p.X z.s) := by
    rw [q.w, map_add, p.Pmul, p.ta]; ring
  have hh := p.comm z.h
  rw [q.Ph] at hh
  have hs := p.comm z.s
  rw [q.Ps] at hs
  SIMP] at hs
  linear_combination
    CERT_PW

end Rows

end QS.FlatRows
"""
FILL = {
    "PYROW": l2(Py, True), "PUROW": l2(Pu, True), "XYROW": l2(Xy, True), "XDROW": l2(Xd, True),
    "CPE": wrap(l2(cPe)), "PE": wrap(l2(Pe_red, True)), "XE": wrap(l2(Xe, True)), "PS": wrap(l2(Ps, True)),
    "CONSTRAINT": wrap(l2(R0_red)), "PR": wrap(l2(Pr)), "PW": wrap(l2(Pw)),
    "CERT_CPE": cert_lean("cPe"), "CERT_PE": cert_lean("Pe"), "CERT_XE": cert_lean("Xe"),
    "CERT_PS": cert_lean("Ps"), "CERT_CONSTRAINT": cert_lean("constraint"), "CERT_PR": cert_lean("Pr"),
    "CERT_PW": cert_lean("Pw"), "SIMP": SIMP,
}
for key in sorted(FILL, key=len, reverse=True):
    LEAN = LEAN.replace(key, FILL[key])
if "--lean" in sys.argv:
    out_path = sys.argv[sys.argv.index("--lean") + 1]
    with open(out_path, "w") as fh:
        fh.write(LEAN)
    print()
    print("Lean draft written: %s (%d lines; uncompiled)" % (out_path, LEAN.count("\n")))
# the statements of the Lean draft are the checked objects: re-read them through the printer's inverse
# is not attempted; instead the printer is checked on the constraint by evaluation at a random point
import re
def l2_eval(text, point):
    """evaluate a printed Lean term (no nested p.T/p.X of compounds) at a point {atom name: value}"""
    names = {}
    def repl(mo):
        key = "v%d" % len(names)
        names[key] = point[mo.group(0)]
        return key
    # atoms: parenthesized operator words or plain g./z. names
    expr = re.sub(r"\((?:p\.[TXP] \(?)+[gz]\.[^\s()*+\-^]+\)*|[gz]\.[^\s()*+\-^]+", repl, text)
    return eval(expr.replace("^", "**"), {"__builtins__": {}}, names)
rng = random.Random(7)
for nm_, ex_, nonum_ in (("constraint", R0_red, False), ("Pe", Pe_red, True), ("Pw", Pw, False), ("Ps", Ps, True)):
    syms = sorted(ex_.free_symbols, key=str)
    pt = {v: sp.Rational(rng.randint(2, 50), rng.randint(2, 50)) for v in syms}
    val_text = l2_eval(l2(ex_, nonum_), {l2atom(v): pt[v] for v in syms})
    zero(val_text - ex_.xreplace(pt), "Lean printer round trip " + nm_)
print("Lean printer: the printed statements of constraint, Pe, Pw, Ps evaluate to the checked expressions")

print()
print("ALL CHECKS PASSED: %d exact checks, %.1f s" % (NCHECK[0], time.time() - T0))
