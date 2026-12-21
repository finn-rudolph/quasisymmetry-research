import random, sys, time
from conic import *
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
N = 14
def rr(lo=-3, hi=3, den=4): return Fr(random.randint(lo * den, hi * den), den)
def mkprof(j2=Fr(0), zero=()):
    bv = {}
    def bfun(i, j):
        if (i, j) not in bv: bv[(i, j)] = rr()
        return bv[(i, j)]
    p = dict(b=bfun, I2=rr(), I4=rr(), I6=rr(), j2=j2, j4=rr(), pp=rr(), pp2=rr(), pp4=rr())
    for z in zero: p[z] = Fr(0)
    return p
A, B = Fr(89, 80), Fr(39, 80)
pts = [(Fr(12, 13), Fr(5, 13), Fr(5, 4)), (Fr(-4, 5), Fr(3, 5), Fr(17, 20)), (Fr(161, 289), Fr(-240, 289), Fr(20, 17))]
def rows(d):
    cx = Ctx(d)
    return dict(Ric=riccati(d), Q2=Q(cx, 2), C32=C(cx, 3, 2), Q3=Q(cx, 3), C42=C(cx, 4, 2), C43=C(cx, 4, 3), Q4=Q(cx, 4))
for a in [Fr(4, 3), Fr(1), Fr(2)]:
    for om in [Fr(1), Fr(-3, 2)]:
        for (c0, s0, k0) in pts[:2]:
            for UV in [(Fr(0), Fr(0)), (Fr(1, 2), Fr(-1, 3))]:
                prof = mkprof()
                d, aux = conic_data(a, A, B, om, c0, s0, k0, prof, UV, N)
                assert check_regular(d)
                r = rows(d)
                print("a=%s om=%s pt=(%s,%s) UV=%s :" % (a, om, c0, s0, UV),
                      " ".join("%s:%s" % (nm, "0" if s.is_zero() else "%.3g" % float(s.c[0])) for nm, s in r.items()))
