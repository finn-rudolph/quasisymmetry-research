"""Pointwise test of the syzygy claim:
   T_j := R_{3+j} - binom(4,j) t^{-j} R_3  vanishes wherever R0 = R1 = R2 = D R1 = D R2 = 0   (j = 1..4).
At a random rational point P and random lower constants: hFFF is solved from R0 = 0 and the four m's from
R1 = R2 = D R1 = D R2 = 0 (affine in the m's); hFFFF is arbitrary (it cancels in T_j).
Usage: pyenv/bin/python work/syzygy_test.py [seed] [ntrials]"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fl import *
from flint import fmpq_mat
from math import comb

def Q(x):
    x = Fraction(x); return fmpq(x.numerator, x.denominator)

S = Sys(consts=None, free=CONST)
names = S.names
DR = {n: S.D(S.rows[n]) for n in ("R0_Xi", "R1_W12", "R2_W21")}
print("terms: D R0 %d, D R1 %d, D R2 %d" % tuple(len(DR[n][0]) for n in ("R0_Xi", "R1_W12", "R2_W21")))

def ev(x, v):
    num, sh = x
    r = num(*[Q(v[n]) for n in names])
    return Fraction(int(r.p), int(r.q)) / (v["t"] ** sh[0] * v["c"] ** sh[1] * v["d"] ** sh[2])

def trial(rnd):
    val = {n: Fraction(rnd.randint(-9, 9) or 1, rnd.randint(1, 5)) for n in names}
    # hFFF from R0
    v0 = dict(val); v0["hFFF"] = Fraction(0); v1 = dict(val); v1["hFFF"] = Fraction(1)
    f0, f1 = ev(S.rows["R0_Xi"], v0), ev(S.rows["R0_Xi"], v1)
    val["hFFF"] = -f0 / (f1 - f0)
    ms = ("mFFF", "mFFG", "mFGG", "mGGG")
    eqs = [S.rows["R1_W12"], S.rows["R2_W21"], DR["R1_W12"], DR["R2_W21"]]
    base = dict(val)
    for m in ms: base[m] = Fraction(0)
    rhs = [ev(e, base) for e in eqs]
    A = []
    for e, r0 in zip(eqs, rhs):
        row = []
        for m in ms:
            b1 = dict(base); b1[m] = Fraction(1)
            row.append(ev(e, b1) - r0)
        A.append(row)
    Am = fmpq_mat(4, 4, [Q(x) for r in A for x in r])
    if Am.det() == 0:
        return None
    sol = Am.solve(fmpq_mat(4, 1, [Q(-x) for x in rhs]))
    for i, m in enumerate(ms):
        val[m] = Fraction(int(sol[i, 0].p), int(sol[i, 0].q))
    assert all(ev(e, val) == 0 for e in eqs) and ev(S.rows["R0_Xi"], val) == 0
    R = [ev(S.rows[n], val) for n in ROWS]
    T = [R[3 + j] - comb(4, j) * val["t"] ** (-j) * R[3] for j in range(1, 5)]
    dr0 = ev(DR["R0_Xi"], val)
    return T, dr0, R[3], val

rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
for k in range(int(sys.argv[2]) if len(sys.argv) > 2 else 3):
    out = trial(rnd)
    if out is None:
        print("singular 4x4 system, skipped"); continue
    T, dr0, r3, val = out
    print("trial", k, ": T_1..T_4 =", [str(x) if x == 0 else "%.6g" % float(x) for x in T], " D R0 = %.6g" % float(dr0), " R3 = %.6g" % float(r3))
    if dr0 != 0:
        print("     T_j / D R0 =", ["%.10g" % float(x / dr0) for x in T])
