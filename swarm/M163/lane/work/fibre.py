"""The fibre Z(kappa) = V(R0,R1,R2,R3,DR1,DR2) of the fifth-order profile map: exact rank computations.

 (1) generic rank: at a random rational point P with random lower constants, hFFF, the four m's and hFFFF are solved
     from R0 = R1 = R2 = D R1 = D R2 = R3 = 0; the Jacobian d(R0,R1,R2,R3,DR1,DR2)/dP (6x7) has rank 6, and D(P) is not
     in its kernel (the fibre is a smooth curve at P, and D is transverse to it).
 (2) the matrix A of m-coefficients of (R1,R2,DR1,DR2): det A, and two 3x3 minors (rows 1,2,3 and rows 1,2,4) factored;
     rows 1,2 have rank 2.
 (3) polar strata: at random points with D a = 0, with D b = 0, and with D a = D b = 0: the ranks of A and of [A | r].
 (4) at a random Killing point (as in killing.py): rank of the 6x7 Jacobian.
Usage: pyenv/bin/python work/fibre.py [seed]"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fl import *
from flint import fmpq_mat

def Q(x):
    x = Fraction(x); return fmpq(x.numerator, x.denominator)
S = Sys(consts=None, free=CONST)
names = S.names; ctx = S.ctx
MS = ("mFFF", "mFFG", "mFGG", "mGGG")
SIX = {"R0": S.rows["R0_Xi"], "R1": S.rows["R1_W12"], "R2": S.rows["R2_W21"], "R3": S.rows["R3_H04"]}
SIX["DR1"] = S.D(SIX["R1"]); SIX["DR2"] = S.D(SIX["R2"])
ORDER = ("R0", "R1", "R2", "R3", "DR1", "DR2")

def ev(x, v):
    num, sh = x
    r = num(*[Q(v[n]) for n in names])
    return Fraction(int(r.p), int(r.q)) / (v["t"] ** sh[0] * v["c"] ** sh[1] * v["d"] ** sh[2])
def gradP(x, v):
    num, sh = x; f = ev(x, v); g = []
    for i, n in enumerate(CHART):
        r = num.derivative(i)(*[Q(v[m]) for m in names])
        gi = Fraction(int(r.p), int(r.q)) / (v["t"] ** sh[0] * v["c"] ** sh[1] * v["d"] ** sh[2])
        if n in ("t", "c", "d"): gi -= sh[("t", "c", "d").index(n)] * f / v[n]
        g.append(gi)
    return g
def lin_system(v):
    """A (4x4) and r (4) with (R1,R2,DR1,DR2) = A m + r at the point v (m-values in v ignored)"""
    base = dict(v)
    for m in MS: base[m] = Fraction(0)
    eqs = [SIX["R1"], SIX["R2"], SIX["DR1"], SIX["DR2"]]
    r = [ev(e, base) for e in eqs]; A = []
    for e, r0 in zip(eqs, r):
        row = []
        for m in MS:
            b1 = dict(base); b1[m] = Fraction(1); row.append(ev(e, b1) - r0)
        A.append(row)
    return A, r
def solve_affine(x, name, v):
    v0 = dict(v); v0[name] = Fraction(0); v1 = dict(v); v1[name] = Fraction(1)
    f0, f1 = ev(x, v0), ev(x, v1)
    return -f0 / (f1 - f0)
def mat(rows): return fmpq_mat(len(rows), len(rows[0]), [Q(x) for r in rows for x in r])

rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
rr = lambda: Fraction(rnd.randint(-9, 9) or 1, rnd.randint(1, 5))

print("(1) generic point")
for trial in range(2):
    v = {n: rr() for n in names}
    v["hFFF"] = solve_affine(SIX["R0"], "hFFF", v)
    A, r = lin_system(v)
    sol = mat(A).solve(fmpq_mat(4, 1, [Q(-x) for x in r]))
    for i, m in enumerate(MS): v[m] = Fraction(int(sol[i, 0].p), int(sol[i, 0].q))
    v["hFFFF"] = solve_affine(SIX["R3"], "hFFFF", v)
    assert all(ev(SIX[k], v) == 0 for k in ORDER) and all(ev(S.rows[n], v) == 0 for n in ROWS)
    J = [gradP(SIX[k], v) for k in ORDER]
    Dv = [ev(S.field[x], v) for x in CHART]
    JD = [sum(a * b for a, b in zip(row, Dv)) for row in J]
    print("   trial %d: all eight rows vanish at P; rank of 6x7 Jacobian = %d ; J.D(P) = %s"
          % (trial, mat(J).rank(), ["0" if x == 0 else "%.3g" % float(x) for x in JD]))

print("(2) structure of A (symbolic)")
def coeff_of(x, cname):
    num, sh = x; i = names.index(cname); d = {}
    for e, c in zip(num.monoms(), num.coeffs()):
        if e[i] == 1:
            e = list(e); e[i] = 0; d[tuple(e)] = c
    return S.norm((ctx.from_dict(d), sh))
zero = (ctx.from_dict({}), (0, 0, 0))
def det(M):
    n = len(M)
    if n == 1: return M[0][0]
    out = zero
    for j in range(n):
        if M[0][j][0] == 0: continue
        out = S.add(out, S.mul(M[0][j], det([row[:j] + row[j + 1:] for row in M[1:]])), 1 if j % 2 == 0 else -1)
    return out
As = [[coeff_of(SIX[k], m) for m in MS] for k in ("R1", "R2", "DR1", "DR2")]
def fshow(x):
    fac = x[0].factor()
    return "%s * %s / (t^%d c^%d d^%d)" % (fac[0], " * ".join("(%s)^%d" % (str(f), m) for f, m in fac[1]), *x[1])
print("   det A                       =", fshow(det(As)))
print("   minor rows(1,2,3) cols(1,2,3) =", fshow(det([[As[i][j] for j in (0, 1, 2)] for i in (0, 1, 2)])))
print("   minor rows(1,2,4) cols(1,2,3) =", fshow(det([[As[i][j] for j in (0, 1, 2)] for i in (0, 1, 3)])))
print("   minor rows(1,2) cols(1,2)     =", fshow(det([[As[i][j] for j in (0, 1)] for i in (0, 1)])))

print("(3) polar strata")
for label in ("Da = 0", "Db = 0", "Da = Db = 0"):
    for rep in range(2):
        v = {n: rr() for n in names}
        if label == "Da = Db = 0":
            v["a"] = v["c"] + v["d"] - v["dl"] * v["t"] / 2          # D t = 0
        if label == "Db = 0":
            b = v["a"] + v["dl"] * v["t"]
            v["hF"] = b ** 2 - 2 * v["dl"] * v["t"] * v["d"]        # D b = 0
            assert ev(S.field["a"], v) + v["dl"] * ev(S.field["t"], v) == 0 and ev(S.field["a"], v) != 0
        else:
            v["hF"] = v["a"] ** 2 + 2 * v["dl"] * v["t"] * v["c"]   # D a = 0
            assert ev(S.field["a"], v) == 0
        A, r = lin_system(v)
        Ar = [row + [x] for row, x in zip(A, r)]
        print("   %-12s: rank A = %d, rank [A|r] = %d  (inconsistent iff larger)" % (label, mat(A).rank(), mat(Ar).rank()))

print("(4) Killing point")
v = {n: None for n in names}
for n in ("t", "c", "d", "dl", "omF", "omG", "lFG", "lGG", "mFGG", "mGGG"): v[n] = rr()
v["a"] = v["c"] + v["d"] - v["dl"] * v["t"] / 2
sig = v["dl"] * v["t"] + 2 * (v["c"] - v["d"])
v["u"], v["v"], v["e"] = -sig, sig, Fraction(0)
v["hF"] = v["a"] ** 2 + 2 * v["dl"] * v["t"] * v["c"]
for n in names:
    if v[n] is None: v[n] = Fraction(0)
def solve_target(x, name, target):
    v0 = dict(v); v0[name] = Fraction(0); v1 = dict(v); v1[name] = Fraction(1)
    f0, f1 = ev(x, v0), ev(x, v1)
    return (target - f0) / (f1 - f0)
v["hFF"] = solve_target(S.A, "hFF", sig ** 2)
v["lFF"] = solve_target(S.field["e"], "lFF", Fraction(0))
v["hFFF"] = solve_target(SIX["R0"], "hFFF", Fraction(0))
assert all(ev(S.field[x], v) == 0 for x in CHART)
A, r = lin_system(v)
# solve R1 = R2 = 0 for mFFF, mFFG with mFGG, mGGG as chosen
import sympy
x1, x2 = sympy.symbols("x1 x2")
eqs = []
for i in range(2):
    eqs.append(sympy.Rational(A[i][0].numerator, A[i][0].denominator) * x1 + sympy.Rational(A[i][1].numerator, A[i][1].denominator) * x2
               + sympy.Rational((A[i][2] * v["mFGG"] + A[i][3] * v["mGGG"] + r[i]).numerator, (A[i][2] * v["mFGG"] + A[i][3] * v["mGGG"] + r[i]).denominator))
so = sympy.solve(eqs, [x1, x2])
v["mFFF"] = Fraction(int(so[x1].p), int(so[x1].q)); v["mFFG"] = Fraction(int(so[x2].p), int(so[x2].q))
v["hFFFF"] = solve_target(SIX["R3"], "hFFFF", Fraction(0))
print("   stationary point; the six functions vanish:", all(ev(SIX[k], v) == 0 for k in ORDER), "; all eight rows vanish:", all(ev(S.rows[n], v) == 0 for n in ROWS))
J = [gradP(SIX[k], v) for k in ORDER]
print("   rank A at the Killing point =", mat(A).rank(), "; rank of the 6x7 Jacobian d(R0,R1,R2,R3,DR1,DR2)/dP =", mat(J).rank())
