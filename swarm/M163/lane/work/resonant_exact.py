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
JAC = [[p.derivative(i) for i in range(7)] for p in EQ2]

def terms(p):
    return [(Fraction(int(co.p), int(co.q)), tuple(int(k) for k in e)) for e, co in zip(p.monoms(), p.coeffs())]
EQt = [terms(p) for p in EQ2]; JACt = [[terms(q) for q in row] for row in JAC]

def ev(tl, z, ctxm):
    """evaluate a term list at z (list of mp or iv numbers) in the context ctxm (mp or iv)"""
    tot = ctxm.mpf(0)
    pw = [{0: ctxm.mpf(1), 1: zi} for zi in z]
    for co, e in tl:
        term = ctxm.mpf(co.numerator) / co.denominator
        for i, k in enumerate(e):
            if k:
                if k not in pw[i]:
                    pw[i][k] = z[i] ** k
                term = term * pw[i][k]
        tot = tot + term
    return tot

# ---- Part 2: Newton and Krawczyk
mp.dps = 60; iv.dps = 60
z = [mp.mpf(s) for s in START]
for it in range(12):
    F = mp.matrix([ev(tl, z, mp) for tl in EQt])
    J = mp.matrix([[ev(tl, z, mp) for tl in row] for row in JACt])
    dz = mp.lu_solve(J, -F)
    z = [zi + dz[i] for i, zi in enumerate(z)]
    print("   Newton step %d: |F| = %s, |dz| = %s" % (it, mp.nstr(mp.norm(F, mp.inf), 3), mp.nstr(mp.norm(dz, mp.inf), 3)))
    if mp.norm(dz, mp.inf) < mp.mpf(10) ** (-50):
        break
print("approximate solution (t = %s, dl = %s):" % (T0, DL0 if not AXI else "-4c/t = " + mp.nstr(dl_of(z[0], mp.mpf(1)), 30)))
for n, zi in zip(UN, z):
    print("   %-5s = %s" % (n, mp.nstr(zi, 40)))
rad = mp.mpf(10) ** (-30)
z0 = [mp.mpf(mp.nstr(zi, 45)) for zi in z]                    # exact binary numbers
X = [iv.mpf([zi - rad, zi + rad]) for zi in z0]
Z0 = [iv.mpf(zi) for zi in z0]
F0 = [ev(tl, Z0, iv) for tl in EQt]
JX = [[ev(tl, X, iv) for tl in row] for row in JACt]
Jm = mp.matrix([[ev(tl, z0, mp) for tl in row] for row in JACt])
Y = mp.inverse(Jm)
Yi = [[iv.mpf(Y[i, j]) for j in range(7)] for i in range(7)]
ok = True
for i in range(7):
    acc = Z0[i]
    for j in range(7):
        acc = acc - Yi[i][j] * F0[j]
    for k in range(7):
        m = iv.mpf(1 if i == k else 0)
        for j in range(7):
            m = m - Yi[i][j] * JX[j][k]
        acc = acc + m * (X[k] - Z0[k])
    inside = (acc.a > X[i].a) and (acc.b < X[i].b)
    ok = ok and bool(inside)
    print("   Krawczyk component %-5s: K - z0 in [%s, %s]   inside the box of radius 1e-30: %s" %
          (UN[i], mp.nstr(mp.mpf(acc.a) - z0[i], 5), mp.nstr(mp.mpf(acc.b) - z0[i], 5), bool(inside)))
print("KRAWCZYK TEST PASSED: the seven equations have a unique solution in the box z0 +- 1e-30" if ok else "KRAWCZYK TEST FAILED")
print("   det of the Jacobian at z0 = %s ; mu = %s +- 1e-30 ; c = %s +- 1e-30" %
      (mp.nstr(mp.det(Jm), 10), mp.nstr(z0[4], 32), mp.nstr(z0[0], 32)))

# ---- Part 3: numerical confirmation at the solution (60 digits)
vals = dict(zip(UN, z)); vals["ci"] = 1 / z[0]
valsI = dict(zip(UN, X)); valsI["ci"] = 1 / X[0]
def evT(p, vv=None, ctxm=mp):
    vv = vals if vv is None else vv
    tot = ctxm.mpf(0)
    for e, co in zip(p.monoms(), p.coeffs()):
        term = ctxm.mpf(int(co.p)) / int(co.q)
        for n, k in zip(TN, e):
            k = int(k)
            if k:
                term = term * vv[n] ** k
        tot = tot + term
    return tot
L = mp.matrix([[evT(q) for q in row] for row in Lam])
E, ER = mp.eig(L)
print("spectrum of Lam at the solution:", [mp.nstr(ev_, 12) for ev_ in E])
print("values |dR_i . e| / (|dR_i| |e|) on the eigenvectors (rows R0, R1, R2, R3, R7):")
for j in range(7):
    e = [ER[i, j] for i in range(7)]
    ne = mp.sqrt(sum(abs(q) ** 2 for q in e))
    out = []
    for k in ("R0", "R1", "R2", "R3", "R7"):
        r = [evT(q) for q in dR[k]]
        out.append(mp.nstr(abs(sum(ri * ei for ri, ei in zip(r, e))) / (ne * mp.sqrt(sum(abs(q) ** 2 for q in r))), 3))
    print("   lam = %-28s %s" % (mp.nstr(E[j], 12), out))
print("constants at the solution: hF = %s, hFF = %s, lFF = %s, hFFF = %s, mFFF = %s" % (
    mp.nstr(evT(SUB["hF"]), 15),
    mp.nstr(evT(VAL["hFF"]), 15), mp.nstr(evT(VAL["lFF"]), 15), mp.nstr(evT(VAL["hFFF"]), 15), mp.nstr(evT(VAL["mFFF"]), 15)))
print("total time %.0f s" % (time.time() - t00))

# ---- Part 4 (interval arithmetic on the certified box): the tangent space of Z_infty at p is exactly 2-dimensional,
#      and the second-order obstruction to an invariant surface tangent to it.
import numpy as np
def ivdet(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    tot = iv.mpf(0)
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        tot = tot + ((-1) ** j) * M[0][j] * ivdet(minor)
    return tot
def nz(q):
    return bool(q.a > 0 or q.b < 0)
LamI = [[evT(q, valsI, iv) for q in row] for row in Lam]
dRI = {k: [evT(q, valsI, iv) for q in dR[k]] for k in ("R0", "R1", "R2", "R3")}
rowsI = []; labels = []
for k in ("R0", "R1", "R2", "R3"):
    rI = dRI[k]
    for power in range(7):
        rowsI.append(rI); labels.append("d%s.Lam^%d" % (k, power))
        rI = [sum((rI[i] * LamI[i][j] for i in range(7)), iv.mpf(0)) for j in range(7)]
O = np.array([[float(mp.mpf(q.mid)) for q in r] for r in rowsI])
O = O / np.linalg.norm(O, axis=1)[:, None]
sv = np.linalg.svd(O, compute_uv=False)
print("observability matrix [dR_i Lam^k], i = 0..3, k = 0..6 (28 x 7): singular values (floating point):", ["%.2e" % q for q in sv])
# choose 5 rows and 5 columns with a well-conditioned minor (greedy, floating point), then certify it
import itertools
best = None
rows_sel = []
Rm = O.copy()
for _ in range(5):
    j = int(np.argmax(np.linalg.norm(Rm, axis=1))); rows_sel.append(j)
    q = Rm[j] / np.linalg.norm(Rm[j]); Rm = Rm - np.outer(Rm @ q, q)
for cols in itertools.combinations(range(7), 5):
    dval = abs(np.linalg.det(O[np.ix_(rows_sel, cols)]))
    if best is None or dval > best[0]:
        best = (dval, cols)
cols_sel = best[1]
minor = ivdet([[rowsI[i][j] for j in cols_sel] for i in rows_sel])
print("   5x5 minor, rows %s, columns %s: interval [%s, %s]  => nonzero: %s  (rank >= 5, so dim T_p Z_infty <= 2)" %
      ([labels[i] for i in rows_sel], [CHART[j] for j in cols_sel], mp.nstr(mp.mpf(minor.a), 12), mp.nstr(mp.mpf(minor.b), 12), nz(minor)))

t0 = time.time()
H = [[[full(comp(dP(dP(S.field[xn], i), j))) for j in range(7)] for i in range(7)] for xn in CHART]
HI = [[[evT(H[k][i][j], valsI, iv) for j in range(7)] for i in range(7)] for k in range(7)]
hI = dl_of(X[0], iv.mpf(1)) / 2
epI = [iv.mpf(1), X[5], -X[5], -hI, X[6], -X[6], iv.mpf(0)]
def mvI(M, v): return [sum((M[i][j] * v[j] for j in range(7)), iv.mpf(0)) for i in range(7)]
def BI(v1, v2): return [sum((HI[k][i][j] * v1[i] * v2[j] for i in range(7) for j in range(7)), iv.mpf(0)) for k in range(7)]
wI = mvI(LamI, epI)
B1 = BI(epI, epI); B2 = BI(wI, wI)
Bt = [B1[k] - B2[k] / X[4] for k in range(7)]             # = D''(p)[e1, e2], e1,2 = e+ +- w/lam
print("second-order term B = D''(p)[e1,e2]: components (midpoints)", [mp.nstr(mp.mpf(q.mid), 8) for q in Bt])
print("   (it is an odd vector: components t, c-d, u-v contain 0: %s)" %
      [bool((q.a <= 0 <= q.b)) for q in (Bt[0], Bt[1] - Bt[2], Bt[4] - Bt[5])])
idx = (1, 3, 4, 6)                                         # coordinates on the odd space: c(=d), a, u(=v), eta
basI = [[iv.mpf(1), iv.mpf(0), iv.mpf(0), -hI, iv.mpf(0), iv.mpf(0), iv.mpf(0)],
        [iv.mpf(0), iv.mpf(1), iv.mpf(-1), iv.mpf(0), iv.mpf(0), iv.mpf(0), iv.mpf(0)],
        [iv.mpf(0), iv.mpf(0), iv.mpf(0), iv.mpf(0), iv.mpf(1), iv.mpf(-1), iv.mpf(0)]]
colsO = [[mvI(LamI, b)[i] for i in idx] for b in basI] + [[Bt[i] for i in idx]]
Om = ivdet([[colsO[j][i] for j in range(4)] for i in range(4)])
nrm = [mp.sqrt(sum(mp.mpf(q.mid) ** 2 for q in col)) for col in colsO]
print("Omega = det[Lam b1, Lam b2, Lam b3, B] on the odd space: interval [%s, %s]  => nonzero: %s" %
      (mp.nstr(mp.mpf(Om.a), 15), mp.nstr(mp.mpf(Om.b), 15), nz(Om)))
print("   normalized (divided by the norms of the four columns): %s    (%.0f s)" %
      (mp.nstr(mp.mpf(Om.mid) / (nrm[0] * nrm[1] * nrm[2] * nrm[3]), 8), time.time() - t0))
if T0 == -1:
    print("the same datum after the scaling with mu = i (physical, real form): t = 1, dl = %s i, c = %s i, d = %s i, a = %s i," %
          (mp.nstr(dl_of(z[0], mp.mpf(1)), 12), mp.nstr(-z[0], 12), mp.nstr(z[0], 12), mp.nstr(dl_of(z[0], mp.mpf(1)) * mp.mpf(T0.numerator) / T0.denominator / 2, 12)))
    print("   sigma = dl*t + 4c = %s (torsion of the axis = i*sigma/2 in the real form: %s)" %
          (mp.nstr(dl_of(z[0], mp.mpf(1)) * mp.mpf(T0.numerator) / T0.denominator + 4 * z[0], 12),
           mp.nstr((dl_of(z[0], mp.mpf(1)) * mp.mpf(T0.numerator) / T0.denominator + 4 * z[0]) / 2, 12)))
    print("   omF = %s, lGG = %s, mFGG = %s (real); exponents of the two surviving modes: +- %s i  (oscillating)" %
          (mp.nstr(z[1], 12), mp.nstr(-z[2], 12), mp.nstr(-z[3], 12), mp.nstr(mp.sqrt(z[4]), 12)) if z[4] > 0 else
          "   surviving exponents real: +- %s" % mp.nstr(mp.sqrt(-z[4]), 12))
print("total time %.0f s" % (time.time() - t00))

# ---- Part 5 (60 digits, not interval): is the fibre Z(kappa) itself two-dimensional at p?
#      J = d(R0,R1,R2,R3,DR1,DR2)/dP(p) has rank 5 with kernel V = span(e+, w); l = left null vector; the tangent cone of
#      Z(kappa) at p lies in {v in V : q(v) = l.F''(p)[v,v] = 0}.
t0 = time.time()
HR = {k: [[full(comp(dP(dP(S.rows[n], i), j))) for j in range(7)] for i in range(7)]
      for k, n in (("R0", "R0_Xi"), ("R1", "R1_W12"), ("R2", "R2_W21"), ("R3", "R3_H04"))}
HRm = {k: mp.matrix([[evT(HR[k][i][j]) for j in range(7)] for i in range(7)]) for k in HR}
HDm = [mp.matrix([[evT(H[k][i][j]) for j in range(7)] for i in range(7)]) for k in range(7)]
dRm = {k: mp.matrix([[evT(q) for q in dR[k]]]) for k in ("R0", "R1", "R2", "R3")}
J6 = mp.matrix(6, 7)
for i, k in enumerate(("R0", "R1", "R2", "R3")):
    for j in range(7): J6[i, j] = dRm[k][0, j]
for i, k in ((4, "R1"), (5, "R2")):
    r = dRm[k] * L
    for j in range(7): J6[i, j] = r[0, j]
U_, s_, V_ = mp.svd_r(J6, full_matrices=True)
print("singular values of the 6x7 Jacobian d(R0,R1,R2,R3,DR1,DR2)/dP at p:", [mp.nstr(q, 5) for q in s_])
print("   (rank 4: by parity the even rows live on the 3-dimensional even space and kill e+, the odd rows are spanned by")
print("    d(R1 - t R2) and d(R1 + t R2).Lam; so ker J is 3-dimensional and contains V = span(e+, w))")
lvecs = [[U_[i, col] for i in range(6)] for col in (4, 5)]      # two left null vectors
kvecs = [mp.matrix([V_[row, i] for i in range(7)]) for row in (4, 5, 6)]   # basis of ker J
print("   |l J| =", [mp.nstr(mp.norm(mp.matrix([lv]) * J6), 3) for lv in lvecs], " |J k| =", [mp.nstr(mp.norm(J6 * kv), 3) for kv in kvecs])
epm = mp.matrix([1, z[5], -z[5], -dl_of(z[0], mp.mpf(1)) / 2, z[6], -z[6], 0])
wm = L * epm
def Bm(v1, v2): return mp.matrix([(v1.T * HDm[k] * v2)[0, 0] for k in range(7)])
def F2(v1, v2):
    """second derivative of (R0,R1,R2,R3,DR1,DR2) at p along (v1, v2)"""
    out = [(v1.T * HRm[k] * v2)[0, 0] for k in ("R0", "R1", "R2", "R3")]
    for k in ("R1", "R2"):
        out.append(((HRm[k] * v1).T * (L * v2))[0, 0] + ((HRm[k] * v2).T * (L * v1))[0, 0] + (dRm[k] * Bm(v1, v2))[0, 0])
    return out
Qs = [mp.matrix([[sum(li * fi for li, fi in zip(lv, F2(kvecs[a], kvecs[b]))) for b in range(3)] for a in range(3)]) for lv in lvecs]
print("   the two quadratic forms l_a.F''(p)[v,v] on ker J (3x3 symmetric matrices):")
for Qm in Qs:
    print("      ", [[mp.nstr(Qm[a, b], 6) for b in range(3)] for a in range(3)])
# det(Q1 + s Q2) as a cubic in s: if it is not identically zero the pencil contains a smooth conic, so the two conics meet
# in at most 4 points and the tangent cone of Z(kappa) at p consists of at most 4 lines: dim_p Z(kappa) <= 1.
ss = [mp.mpf(q) for q in (-2, -1, 0, 1, 2, 3)]
print("   det(Q1 + s Q2) at s = -2..3:", [mp.nstr(mp.det(Qs[0] + q * Qs[1]), 8) for q in ss], "  (%.0f s)" % (time.time() - t0))

# ---- Part 6 (interval arithmetic on the certified box): second-order coefficients of the rows along the surviving
#      modes.  e1,2 = e+ +- w/lam, Lam e1,2 = +- lam e1,2, lam = sqrt(mu).  If 2 lam is not an eigenvalue of Lam,
#      q_i = -1/2 (Lam -+ 2 lam)^(-1) D''(p)[e_i,e_i] and rho_i(R) = dR(p).q_i + 1/2 R''(p)[e_i,e_i] is the coefficient
#      of exp(+-2 lam s) in R along any solution  p + eps (z1 exp(lam s) e1 + z2 exp(-lam s) e2 + const) + O(eps^2),
#      divided by z_i^2 (result.md, Theorem G.5).
if X[4].a > 0:
    t0 = time.time()
    lamI = iv.sqrt(X[4])
    HRI = {k: [[evT(HR[k][i][j], valsI, iv) for j in range(7)] for i in range(7)] for k in HR}
    print("second-order coefficients of the rows along the modes (interval arithmetic); lam = %s" % mp.nstr(mp.mpf(lamI.mid), 20))
    for sgn, nm in ((1, "e1"), (-1, "e2")):
        eI = [epI[k] + sgn * wI[k] / lamI for k in range(7)]
        chk = [mvI(LamI, eI)[k] - sgn * lamI * eI[k] for k in range(7)]
        MI = [[LamI[i][j] - (2 * sgn * lamI if i == j else iv.mpf(0)) for j in range(7)] for i in range(7)]
        detM = ivdet(MI)
        rhs = [-q / 2 for q in BI(eI, eI)]
        qI = []
        for j in range(7):
            Mj = [[(rhs[i] if k == j else MI[i][k]) for k in range(7)] for i in range(7)]
            qI.append(ivdet(Mj) / detM)
        print("   %s: |Lam e - (+-lam) e| <= %s ; det(Lam - (%+d) 2 lam) in [%s, %s] => nonzero: %s" % (
            nm, mp.nstr(max(mp.mpf(max(abs(q.a), abs(q.b))) for q in chk), 3), sgn, mp.nstr(mp.mpf(detM.a), 12), mp.nstr(mp.mpf(detM.b), 12), nz(detM)))
        ne2 = sum(mp.mpf(q.mid) ** 2 for q in eI)
        for k in ("R0", "R1", "R2", "R3"):
            rho = sum((dRI[k][j] * qI[j] for j in range(7)), iv.mpf(0)) + \
                sum((HRI[k][i][j] * eI[i] * eI[j] for i in range(7) for j in range(7)), iv.mpf(0)) / 2
            nd = mp.sqrt(sum(mp.mpf(q.mid) ** 2 for q in dRI[k]))
            print("      rho_%s(%s) in [%s, %s]  => nonzero: %s   (divided by |d%s| |e|^2: %s)" % (
                nm, k, mp.nstr(mp.mpf(rho.a), 15), mp.nstr(mp.mpf(rho.b), 15), nz(rho), k, mp.nstr(mp.mpf(rho.mid) / (nd * ne2), 6)))
    print("   (%.0f s)" % (time.time() - t0))
