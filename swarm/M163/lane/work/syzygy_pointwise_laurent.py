"""Independent check of the four syzygies with the plain-Python loader rows/laurent.py only (no python-flint):
both sides are evaluated exactly (Fractions) at random rational points of all 21 variables; D R1, D R2 are computed
with laurent.Data.D.  Usage: python3 work/syzygy_pointwise_laurent.py [seed]   (about a minute)"""
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rows"))
import laurent
from fractions import Fraction as Fr
L = laurent.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rows"))
ALL, ROWS = laurent.ALL, laurent.ROWS
DR1 = L.D(L.chart["R1_W12"]); DR2 = L.D(L.chart["R2_W21"])
print("D R1: %d terms, D R2: %d terms" % (len(DR1), len(DR2)))
rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
ok = True
for trial in range(3):
    pt = {k: Fr(rnd.randint(-9, 9) or 1, rnd.randint(1, 7)) for k in ALL}
    R = [laurent.ev(L.chart[n], pt) for n in ROWS]
    d1, d2 = laurent.ev(DR1, pt), laurent.ev(DR2, pt)
    t, c, d, a, u, v, dl, omG = (pt[k] for k in ("t", "c", "d", "a", "u", "v", "dl", "omG"))
    tau1 = -2*c*d + c*u - dl*omG/6
    tau2 = (-4*c*d + Fr(5, 2)*c*u - d*v/2 - dl*omG/2) / t
    tau3 = (-2*c*d + 2*c*u - d*v - dl*omG/2) / t**2
    tau4 = (c*u/2 - d*v/2 - dl*omG/6) / t**3
    rhs4 = 4/t*R[3] + t*c*R[1] - tau1*R[0]
    rhs5 = 6/t**2*R[3] + (c + a/4)*R[1] + t*c*R[2] + d1/4 - tau2*R[0]
    rhs6 = 4/t**3*R[3] + (Fr(2, 3)*c + Fr(2, 3)*d + a/6)/t*R[1] + (c - a/6)*R[2] + d1/(6*t) + d2/6 - tau3*R[0]
    rhs7 = R[3]/t**4 + (c/6 + d/6 + a/24)/t**2*R[1] + (c/4 + d/4 - a/24)/t*R[2] + d1/(24*t**2) + d2/(24*t) - tau4*R[0]
    res = [R[4] == rhs4, R[5] == rhs5, R[6] == rhs6, R[7] == rhs7]
    ok &= all(res)
    print("trial", trial, "identities for R4, R5, R6, R7 hold exactly:", res, " (R4 = %.4g)" % float(R[4]))
print("ALL OK" if ok else "FAILURE")
