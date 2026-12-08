"""M162 item 1: own checks of "what g and k are" (brief items 1, 4, 5).  Exact; internally checked.

(1) (D) solved as a power series with unknown h-coefficients (sympy, no use of recursion (3)):
    h_G = 0, h_GG = omF, h_GGG = 2 lFG + omF omG, and the model h = 2G^2/F <=> (F d_F + 2G d_G) L = 4.
(4) H_2 built in M145's engine (swarm/M145/hierarchy_check.py, its definitions executed up to the chi-building
    loop): q_2 = Q, q_3 = P_3 + harmonic(X3) with the octupole X3 left FREE.  Prints [Z Zb] H_2, [Z Zb] h(F,G)_2,
    checks that X3 does not enter them, that K Kb [Z Zb](H_2 - h(F,G)_2) equals the file C3 (after reduction), and
    reads the Q = 0 part: 4|g|^2 + (13/2) h_F |K|^2.
(5) (V) in the chart: velocity grading (a,u,v:1, e:2, positions 0) of field.txt and rows_chart.txt
    (swarm/M146/attach/rows/).  Top layer: constants; top-1 layer: constants after lFG = (k - omF omG)/2.
Usage: swarm/sw run M162 swarm/M162/meaning/check.py
"""
import re
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
FAIL = []


def ok(cond, msg):
    print(("OK   " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        FAIL.append(msg)


# ---------------------------------------------------------------- (1)
print("== (1) (D) as a power series, unknown h coefficients")
f, G = sp.symbols("f G")
omF, omG, lFF, lFG, lGG, mFFF, mFFG, mFGG, mGGG = sp.symbols("omF omG lFF lFG lGG mFFF mFFG mFGG mGGG")
hF, hFF, hFFF = sp.symbols("hF hFF hFFF")
L = omF * f + omG * G + (lFF * f**2 + 2 * lFG * f * G + lGG * G**2) / 2 + \
    (mFFF * f**3 + 3 * mFFG * f**2 * G + 3 * mFGG * f * G**2 + mGGG * G**3) / 6
N = 4
unk = {(a, b): sp.Symbol(f"h{a}_{b}") for a in range(N + 1) for b in range(1, N + 1) if a + b <= N}
hser = hF * f + hFF * f**2 / 2 + hFFF * f**3 / 6 + sum(c * f**a * G**b / (sp.factorial(a) * sp.factorial(b))
                                                       for (a, b), c in unk.items())
E = sp.expand(sp.diff(hser, G) - G * sp.diff(L, f) - hser * sp.diff(L, G))
eqs = [E.coeff(f, a).coeff(G, b) for a in range(N) for b in range(N) if a + b <= N - 1]
sol = sp.solve(eqs, list(unk.values()), dict=True)
ok(len(sol) == 1, "(D) through order 3 determines the h-coefficients with a G uniquely")
s = sol[0]
ok(s[unk[(0, 1)]] == 0, "h_G = 0")
ok(sp.simplify(s[unk[(0, 2)]] - omF) == 0, "h_GG = omega_F")
ok(sp.expand(s[unk[(0, 3)]] - (2 * lFG + omF * omG)) == 0, "h_GGG = 2 l_FG + omega_F omega_G (= k)")
print("   h_GGGG =", sp.factor(s[unk[(0, 4)]]) if (0, 4) in unk and unk[(0, 4)] in s else "n/a")
F_, psi = sp.symbols("F"), sp.Function("psi")
hm, wm = 2 * G**2 / F_, F_**4 * psi(G / F_**2)
Lm = sp.log(wm)
ok(sp.simplify(sp.diff(hm, G) - G * sp.diff(Lm, F_) - hm * sp.diff(Lm, G)) == 0,
   "model h = 2G^2/F, w = F^4 psi(G/F^2) satisfies (D) for every psi")
Lg = sp.Function("Lg")(F_, G)
ok(sp.simplify((sp.diff(hm, G) - G * sp.diff(Lg, F_) - hm * sp.diff(Lg, G)) * F_ / G
               + (F_ * sp.diff(Lg, F_) + 2 * G * sp.diff(Lg, G) - 4)) == 0,
   "with h = 2G^2/F, (D) is -(G/F) [(F d_F + 2G d_G) L - 4]")
# field-line readings, symbolic in F, G, H along a line (d/ds F = G, d/ds G = H)
s_ = sp.Symbol("s")
Fs, Gs, Hs = sp.Function("Fs")(s_), sp.Function("Gs")(s_), sp.Function("Hs")(s_)
dds = lambda e: sp.diff(e, s_).subs({sp.Derivative(Fs, s_): Gs, sp.Derivative(Gs, s_): Hs})
ok(sp.simplify(dds(dds(1 / Fs)) - (2 * Gs**2 - Fs * Hs) / Fs**3) == 0, "(1/F)'' = (2G^2 - F H)/F^3 (B-flow time)")
ddtau = lambda e: dds(e) / Fs                                  # d tau = |B|^2 ds = F ds
beta = sp.log(Fs) / 2
bt = sp.simplify(ddtau(beta))
btt = sp.simplify(ddtau(bt))
ok(sp.simplify(bt - Gs / (2 * Fs**2)) == 0 and sp.simplify(btt - (Fs * Hs - 2 * Gs**2) / (2 * Fs**4)) == 0,
   "Boozer time: beta_tau = G/(2F^2), beta_tautau = (F H - 2G^2)/(2F^4)")
g_, k_, y = sp.symbols("g k y")
h1G = (4 + g_) / 2 * G**2 + k_ / 6 * G**3
expr = sp.expand(((h1G - 2 * G**2) / 2).subs(G, 2 * y))
ok(sp.expand(expr - (g_ * y**2 + sp.Rational(2, 3) * k_ * y**3)) == 0,
   "on F = 1: beta_tautau = g beta_tau^2 + (2k/3) beta_tau^3 + O(beta_tau^4)")

# ---------------------------------------------------------------- (4)
print("== (4) H_2 in M145's engine")
src = (ROOT / "swarm/M145/hierarchy_check.py").read_text()
cutp = src.index("T = Tube(qs, MAXL - 1).profiles()")       # engine + its own multipole loop (q_2..q_5 solved)
argv, sys.argv = sys.argv, [sys.argv[0]]
ENG = {"__name__": "m145_engine", "__file__": str(ROOT / "swarm/M145/hierarchy_check.py")}
exec(compile(src[:cutp], "hierarchy_check.py[engine]", "exec"), ENG)
sys.argv = argv
V, C, cr, fmpq = ENG["V"], ENG["C"], ENG["cr"], ENG["fmpq"]
q2 = ENG["harmonic"](V["Q0"], 2)
T = ENG["Tube"](q2, 1, need_H=False)
Eq = ENG["s_add"](ENG["s_dot"](T.u1), ENG["s_mul"](ENG["s_add"](ENG["ONE_S"], ENG["s_neg"](ENG["P"])), ENG["lap"](q2), 1),
                  ENG["s_neg"](ENG["inner"](ENG["P"], q2, 1)))
P3 = ENG["invlap"](ENG["s_neg"](ENG["s_part"](ENG["s_tr"](Eq, 1), 1)))
qs = ENG["s_add"](q2, P3, ENG["harmonic"](V["X3"], 3))
T = ENG["Tube"](qs, 2).profiles()
ctx = ENG["ctx"]
Qnames = [n for n in ctx.names() if re.fullmatch(r"Qb?\d+", n)]
H2 = ENG["s_part"](T.H, 2)[(1, 1)]
h2 = ENG["s_part"](T.hFG, 2)[(1, 1)]
R2 = ENG["s_part"](T.R, 2)[(1, 1)]
Hfree = H2.a.compose(*[ctx.constant(0) if n in Qnames else gg for n, gg in zip(ctx.names(), ctx.gens())])
ok(not any(e[ctx.names().index(x)] for e in Hfree.monoms() for x in ("X3", "Xb3", "DUMMY")),
   "at Q = 0 the free octupole X3 (and its derivative) does not enter [Z Zb] H_2")
ok(H2.b.is_zero() and h2.b.is_zero(), "[Z Zb] H_2 and [Z Zb] h(F,G)_2 are real (no i)")
zeroQ = [ctx.constant(0) if n in Qnames else gg for n, gg in zip(ctx.names(), ctx.gens())]
H2q0, h2q0 = H2.a.compose(*zeroQ), h2.a.compose(*zeroQ)
print("   [Z Zb] H_2 at Q = 0:", H2q0)
print("   [Z Zb] h(F,G)_2 at Q = 0:", h2q0)
Kj, Kbj, gj, gbj = V["K"], V["Kb"], V["g"], V["gb"]
ok(H2q0 == 4 * gj * gbj + fmpq(13, 2) * V["hF"] * Kj * Kbj, "[Z Zb] H_2 = 4|g|^2 + (13/2) h_F |K|^2 at Q = 0")
ok(h2q0 == fmpq(3, 2) * V["hF"] * Kj * Kbj + V["hFF"] * Kj * Kbj + V["hF"] * V["omG"] * (Kj * gbj + Kbj * gj)
   + V["omF"] * gj * gbj, "[Z Zb] h(F,G)_2 = (3/2)h_F|K|^2 + h_FF|K|^2 + h_F omG (K gb + Kb g) + omF |g|^2 at Q = 0")
# full C3 against the file (all Q)
# with the engine's solved octupole c_3^* (its loop): the full C3
Ts = ENG["Tube"](ENG["s_add"](ENG["q"][2], ENG["q"][3]), 2).profiles()
R2s = ENG["s_part"](Ts.R, 2)[(1, 1)]
ok(R2s.b.is_zero(), "[Z Zb] R_2 with c_3^* is real")
c3 = ENG["lnorm"](R2s.a * Kj * Kbj)
txt = (ROOT / "swarm/X64/lane/polys/C3.txt").read_text().replace("\n", "").replace(" ", "")
fmap = {"K0": "K", "Kb0": "Kb", "u0": "u", "ub0": "ub", "g0": "g", "gb0": "gb", "I": None}
filep = ctx.constant(0)
imag = False
for tm in re.findall(r"[+-]?[^+-]+", txt):
    m = ctx.constant(-1 if tm.startswith("-") else 1)
    for fac in tm.lstrip("+-").split("*"):
        if re.fullmatch(r"\d+(/\d+)?", fac):
            nd = fac.split("/")
            m *= fmpq(int(nd[0]), int(nd[1]) if len(nd) > 1 else 1)
        else:
            v_, _, e_ = fac.partition("^")
            if v_ == "I":
                imag = True
                continue
            m *= V[fmap.get(v_, v_)] ** (int(e_) if e_ else 1)
    filep += m
ok(not imag and ENG["lnorm"](filep - c3).is_zero(), "K Kb [Z Zb](H_2 - h(F,G)_2) == file C3 (all Q_j, exact)")
print("   geometric |g|^2 part of [Z Zb]H_2 at Q=0: 5 from 10 Pdot^2, -1/2 from d_s<d P_3, d F_1>, -1/2 from"
      " <d P_3, d G_1> (hand, see meaning.md)")

# ---------------------------------------------------------------- (5)
print("== (5) (V) in the chart's velocity grading (a,u,v:1, e:2; positions, dl, constants: 0)")
DIR = ROOT / "swarm/M146/attach/rows"
CONST = ["hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
VW = dict(a=1, u=1, v=1, e=2)


def polys(path):
    out = {}
    for line in path.read_text().splitlines():
        mm = re.match(r"poly (\w+) = (.*);\s*$", line)
        if mm:
            out[mm.group(1)] = mm.group(2)
    return out


from flint import fmpq_mpoly_ctx as _mctx, fmpq as _q
VN = ["t", "c", "d", "a", "u", "v", "e", "ti", "ci", "di", "dl"] + CONST + ["k"]
cx = _mctx.get(tuple(VN))
GX = dict(zip(VN, cx.gens()))


def parse(body):
    out = cx.constant(0)
    for tm in re.findall(r"[+-]?[^+-]+", body.replace(" ", "")):
        m = cx.constant(-1 if tm.startswith("-") else 1)
        for fac in tm.lstrip("+-").split("*"):
            if re.fullmatch(r"\d+(/\d+)?", fac):
                nd = fac.split("/")
                m *= _q(int(nd[0]), int(nd[1]) if len(nd) > 1 else 1)
            else:
                v_, _, e_ = fac.partition("^")
                m *= GX[v_] ** (int(e_) if e_ else 1)
        out += m
    return out


P = dict(polys(DIR / "field.txt"))
P.update(polys(DIR / "rows_chart.txt"))
SUBK = [(GX["k"] - GX["omF"] * GX["omG"]) * _q(1, 2) if n == "lFG" else GX[n] for n in VN]
iv = [VN.index(n) for n in ("a", "u", "v", "e")]
ic = {n: VN.index(n) for n in CONST + ["k"]}


def layer(p, w):
    return cx.from_dict({m: c for m, c in zip(p.monoms(), p.coeffs())
                         if sum(VW[n] * m[j] for n, j in zip(("a", "u", "v", "e"), iv)) == w})


def cmons(p):
    return sorted({"*".join(f"{n}^{m[j]}" if m[j] > 1 else n for n, j in ic.items() if m[j]) or "1"
                   for m in p.monoms()})


for name, body in P.items():
    if name == "A":
        continue
    p = parse(body)
    top = max(sum(VW[n] * m[j] for n, j in zip(("a", "u", "v", "e"), iv)) for m in p.monoms())
    L0, L1 = layer(p, top), layer(p, top - 1).compose(*SUBK)
    c0, c1 = cmons(L0), cmons(L1)
    print(f"   {name}: top {top}; constant monomials at top {c0}; top-1 (lFG -> (k - omF omG)/2): {c1}", flush=True)
    ok(all(set(x.replace("^2", "").replace("^3", "").split("*")) <= {"1", "omF"} for x in c0),
       f"{name}: only omF at the velocity top")
    allowed = {"1", "omF", "omG", "lGG", "k", "hF"}
    ok(all(set(x.split("^")[0] for x in y.split("*")) <= allowed for y in c1),
       f"{name}: top-1 constants within omF, k, omG, lGG, hF")
    ok(all(("hF" not in y.split("*")) or ("omG" in [z.split("^")[0] for z in y.split("*")]) for y in c1),
       f"{name}: hF in the top-1 layer only together with omG")
    # every omF at the top comes with a^(2j) (so it is a polynomial in G a^2 with G = (omF-4)/(16tcd))
    bad = [m for m in L0.monoms() if m[ic["omF"]] and m[VN.index("a")] < 2 * m[ic["omF"]]]
    ok(not bad, f"{name}: omF^j at the top always carries a^(2j)")
print("ALL OK" if not FAIL else f"FAILURES: {FAIL}")
sys.exit(0 if not FAIL else 1)
