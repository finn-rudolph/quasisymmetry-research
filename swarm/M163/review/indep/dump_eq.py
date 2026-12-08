"""Doubly resonant symmetric Killing data: exact equations and a rigorous existence certificate (Krawczyk).

Setting (see result.md, Theorem G).  Symmetric constants omG = lFG = mFFG = mGGG = 0; t = T0, dl = DL0 (rational,
fixed); symmetric stationary point p(c) = (T0, c, -c, -DL0*T0/2, -(DL0*T0+4c), DL0*T0+4c, 0), fixed by the reversing
map theta.  hF, hFF, lFF, hFFF, mFFF are eliminated exactly by D(p) = 0, R0(p) = 0, R1(p) = 0 (each is affine with a
monomial coefficient).  Lam = dD/dP(p), rows dR_i(p).  Unknowns z = (c, omF, lGG, mFGG, mu, x, y),
e+ = (1, x, -x, -DL0/2, y, -y, 0) (tangent to Fix(theta)).  Equations (polynomial over Q after clearing powers of c):
    (Lam^2 e+ - mu e+)_{t,c,u} = 0,   dR0.e+ = 0,   dR1.e+ = 0,   dR3.e+ = 0,   dR1.(Lam e+) = 0.

Part 1 (exact, symbolic in all seven unknowns): builds the equations; checks D(p) = 0, R2(p) = 0 identically, and the
   parity identities used in the proof.
Part 2: Newton in 60-digit arithmetic from a floating point start, then a Krawczyk test in interval arithmetic
   (mpmath.iv): proves that the system has a (unique) solution in an explicit box of radius 1e-30.
Part 3: at the solution, the full spectrum of Lam and the values dR_i.e for i = 0..7 on all eigenvectors (60 digits,
   not interval; an independent numerical confirmation of the parity argument).

Part 4 (interval arithmetic on the certified box): a 5x5 minor of [dR_i Lam^k] is nonzero (dim T_p <= 2); the
   second-order obstruction Omega = det[Lam b1, Lam b2, Lam b3, D''(p)[e1,e2]] on the odd space is nonzero.
Part 5 (60 digits, not interval): rank of the 6x7 Jacobian of (R0,R1,R2,R3,DR1,DR2) at p and the pencil of the two
   quadratic forms on its kernel (is the fibre Z(kappa) itself a surface at p?).

Usage: pyenv/bin/python work/resonant_exact.py axi [T0 c omF lGG mFGG mu x y]     axisymmetric datum: dl = -4c/T0
       pyenv/bin/python work/resonant_exact.py [T0 DL0 c omF lGG mFGG mu x y]     dl = DL0 fixed (helical axis)
(defaults: T0 = -1, and the two data quoted in result.md; the starting values come from resonant_search*.py)
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fl import *
from flint import fmpq_mpoly_ctx, fmpq, Ordering
import mpmath
from mpmath import mp, iv

SYMZERO = {"omG": 0, "lFG": 0, "mFFG": 0, "mGGG": 0}
FREE = ("dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "lFF", "lGG", "mFFF", "mFGG")
args = sys.argv[1:]
AXI = bool(args) and args[0] == "axi"       # axisymmetric data: dl = -4c/T0 (sigma = 0, zero torsion), dl not fixed
if AXI:
    T0 = Fraction(args[1]) if len(args) > 1 else Fraction(-1)
    DL0 = None
    START = [float(a) for a in args[2:9]] if len(args) >= 9 else \
        [-0.1818216669284, 4.290364395126, 3.885960254, -19.38769371877, 0.2627605025061, -0.05665343001866, 1.088575433438]
else:
    T0 = Fraction(args[0]) if args else Fraction(-1)
    DL0 = Fraction(args[1]) if len(args) > 1 else Fraction(1)
    START = [float(a) for a in args[2:9]] if len(args) >= 9 else \
        [0.190278238934, 4.28595540475, 2.92093234688, -13.3724761633, 0.588363773866, -0.0172941650113, -1.48087755529]
def dl_of(cval, one_):
    """value of dl at a given c (number or interval); one_ = 1 in the same arithmetic"""
    return (one_ * DL0.numerator) / DL0.denominator if not AXI else (-4 * cval * T0.denominator) / T0.numerator

def Qf(x):
    x = Fraction(x); return fmpq(x.numerator, x.denominator)

t00 = time.time()
S = Sys(consts=SYMZERO, free=FREE)
names = S.names
TN = ("c", "ci", "hFF", "lFF", "hFFF", "mFFF", "omF", "lGG", "mFGG", "mu", "x", "y", "hFFFF", "mFFG", "mGGG")
T = fmpq_mpoly_ctx.get(TN, Ordering.degrevlex)
G = dict(zip(TN, T.gens()))
c, ci = G["c"], G["ci"]
one = T.from_dict({tuple([0] * len(TN)): 1})
def K(x): return one * Qf(x)

def red(p):
    """use c*ci = 1"""
    d = {}
    for e, co in zip(p.monoms(), p.coeffs()):
        e = [int(k) for k in e]; m = min(e[0], e[1]); e[0] -= m; e[1] -= m
        e = tuple(e); d[e] = d.get(e, 0) + co
    return T.from_dict({e: co for e, co in d.items() if co != 0})

DLp = K(DL0) if not AXI else c * Qf(Fraction(-4) / T0)           # dl as an element of T
a0p = -DLp * Qf(T0 / 2)
sig = DLp * Qf(T0) + 4 * c
SUB = {"t": K(T0), "c": c, "d": -c, "a": a0p, "u": -sig, "v": sig, "e": K(0), "dl": DLp,
       "hF": a0p * a0p + 2 * DLp * Qf(T0) * c, "hFF": G["hFF"], "hFFF": G["hFFF"], "hFFFF": G["hFFFF"],
       "omF": G["omF"], "lFF": G["lFF"], "lGG": G["lGG"], "mFFF": G["mFFF"], "mFGG": G["mFGG"]}
def comp(x):
    """Laurent element of S at the symmetric point -> element of T"""
    num, sh = x
    sh = [int(k) for k in sh]
    if num == 0:
        return K(0)
    p = num.compose(*[SUB[n] for n in names], ctx=T)
    return red(p * ci ** (sh[1] + sh[2]) * Qf(Fraction((-1) ** sh[2]) / T0 ** sh[0]))

def subs1(p, name, val):
    return red(p.compose(*[val if n == name else G[n] for n in TN], ctx=T))

def affine_solve(p, name):
    """p = alpha + beta*name with beta a monomial in c, ci: return -alpha/beta"""
    i = TN.index(name)
    d0, d1 = {}, {}
    for e, co in zip(p.monoms(), p.coeffs()):
        e = [int(k) for k in e]
        if e[i] == 0: d0[tuple(e)] = co
        else:
            assert e[i] == 1; e[i] = 0; d1[tuple(e)] = co
    assert len(d1) == 1, "coefficient of %s is not a monomial" % name
    (e, co), = d1.items()
    assert all(k == 0 for k in e[2:])
    inv = T.from_dict({tuple([e[1], e[0]] + [0] * (len(TN) - 2)): 1 / co})   # c^i ci^j -> c^j ci^i
    return red(-T.from_dict(d0) * inv)

def dP(x, i):
    num, sh = x
    out = (num.derivative(i), sh)
    if i < 3 and sh[i]:
        sh2 = list(sh); sh2[i] += 1
        out = S.add(out, (num * int(sh[i]), tuple(sh2)), -1)
    return S.norm(out)

# ---- Part 1: constants of the symmetric Killing datum
VAL = {}
def full(p):
    for n in ("hFF", "lFF", "hFFF", "mFFF", "hFFFF"):
        if n in VAL:
            p = subs1(p, n, VAL[n])
    return p
A_T = comp(S.A)
VAL["hFF"] = affine_solve(A_T - sig * sig, "hFF")
VAL["lFF"] = affine_solve(full(comp(S.field["e"])), "lFF")
VAL["hFFF"] = affine_solve(full(comp(S.rows["R0_Xi"])), "hFFF")
VAL["mFFF"] = affine_solve(full(comp(S.rows["R1_W12"])), "mFFF")
VAL["hFFFF"] = affine_solve(full(comp(S.rows["R3_H04"])), "hFFFF")
print("check D(p) = 0 identically:", all(full(comp(S.field[x])) == 0 for x in CHART))
print("check R0(p) = ... = R7(p) = 0 identically (hFF, lFF, hFFF, mFFF, hFFFF eliminated):",
      [full(comp(S.rows[n])) == 0 for n in ROWS])
Lam = [[full(comp(dP(S.field[xn], j))) for j in range(7)] for xn in CHART]
dR = {k: [full(comp(dP(S.rows[n], j))) for j in range(7)] for k, n in
      (("R0", "R0_Xi"), ("R1", "R1_W12"), ("R2", "R2_W21"), ("R3", "R3_H04"), ("R7", "R7_H40"))}
print("built Lam and dR0, dR1, dR2, dR3, dR7 at the symmetric Killing datum  (%.0f s)" % (time.time() - t00))

half = DLp * Qf(Fraction(1, 2))
bas_even = [[K(1), K(0), K(0), -half, K(0), K(0), K(0)], [K(0), K(1), K(-1), K(0), K(0), K(0), K(0)],
            [K(0), K(0), K(0), K(0), K(1), K(-1), K(0)]]
bas_odd = [[K(0), K(1), K(1), K(0), K(0), K(0), K(0)], [K(0), K(0), K(0), K(1), K(0), K(0), K(0)],
           [K(0), K(0), K(0), K(0), K(1), K(1), K(0)], [K(0), K(0), K(0), K(0), K(0), K(0), K(1)]]
def dot(r, v): return red(sum((ri * vi for ri, vi in zip(r, v)), K(0)))
def matvec(M, v): return [dot(row, v) for row in M]
def is_even(v): return v[1] + v[2] == 0 and v[3] + half * v[0] == 0 and v[4] + v[5] == 0 and v[6] == 0
def is_odd(v): return v[0] == 0 and v[1] - v[2] == 0 and v[4] - v[5] == 0
print("parity checks (exact, identically in c, omF, lGG, mFGG):")
print("   Lam maps even vectors to odd ones:", all(is_odd(matvec(Lam, b)) for b in bas_even),
      "; odd to even:", all(is_even(matvec(Lam, b)) for b in bas_odd))
print("   dR0.(odd) = 0:", all(dot(dR["R0"], w) == 0 for w in bas_odd))
tT = K(T0)
print("   (dR1 - t dR2).(even) = 0:", all(dot(dR["R1"], b) - tT * dot(dR["R2"], b) == 0 for b in bas_even),
      "; (dR1 + t dR2).(odd) = 0:", all(dot(dR["R1"], w) + tT * dot(dR["R2"], w) == 0 for w in bas_odd))
print("   (dR3 + t^4 dR7).(odd) = 0:", all(red(dot(dR["R3"], w) + tT ** 4 * dot(dR["R7"], w)) == 0 for w in bas_odd),
      "; (dR3 - t^4 dR7).(even) = 0:", all(red(dot(dR["R3"], b) - tT ** 4 * dot(dR["R7"], b)) == 0 for b in bas_even))

# ---- the seven equations
x, y, mu = G["x"], G["y"], G["mu"]
ep = [K(1), x, -x, -half, y, -y, K(0)]
Le = matvec(Lam, ep); LLe = matvec(Lam, Le)
EQ = [red(LLe[0] - mu), red(LLe[1] - mu * x), red(LLe[4] - mu * y),
      dot(dR["R0"], ep), dot(dR["R1"], ep), dot(dR["R3"], ep), dot(dR["R1"], Le)]
UN = ("c", "omF", "lGG", "mFGG", "mu", "x", "y")
T2 = fmpq_mpoly_ctx.get(UN, Ordering.degrevlex)
def clear(p):
    """multiply by a power of c, drop ci: element of T2"""
    k = max([int(e[1]) for e in p.monoms()] + [0])
    d = {}
    for e, co in zip(p.monoms(), p.coeffs()):
        e = [int(q) for q in e]
        assert all(e[TN.index(n)] == 0 for n in TN if n not in UN and n != "ci")
        key = tuple([e[0] + k - e[1]] + [e[TN.index(n)] for n in UN[1:]])
        d[key] = d.get(key, 0) + co
    return T2.from_dict(d)
EQ2 = [clear(p) for p in EQ]
print("the seven equations: terms %s, total degrees %s" % ([len(p) for p in EQ2], [p.total_degree() for p in EQ2]))
# --- referee addition: dump the lane's equations EQ (before clearing) and EQ2 as strings
import json
out = {"TN": list(TN), "UN": list(UN), "EQ": [str(p) for p in EQ], "EQ2": [str(p) for p in EQ2],
       "VAL": {k: str(v) for k, v in VAL.items()}}
fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lane_eq_%s.json" % ("axi" if AXI else "hel"))
json.dump(out, open(fn, "w"))
print("dumped", fn)
