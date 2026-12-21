"""Which data do the P4 / P5 rows read?  (random regular data, exact arithmetic)"""
import random, sys
from conic import *
random.seed(7); N = 13
def rr(lo=-3, hi=3, den=4): return Fr(random.randint(lo * den, hi * den), den)
def rnz():
    while True:
        x = rr()
        if x != 0: return x
bv = {}
def bfun(i, j):
    if (i, j) not in bv: bv[(i, j)] = rr()
    return bv[(i, j)]
n = rnz()
base = dict(n=n, I2=rr(), I4=rr(), I6=rr(), j2=rr(), j4=rr(), pp=rr(), pp2=rr(), pp4=rr())
k = Ser([abs(rnz())] + [rr() for _ in range(N - 1)]); tau = Ser([rr() for _ in range(N)]); sigma = Ser([rr() for _ in range(N)])
ma, mb = {}, {}
for (j, m) in [(1, 1), (2, 2), (3, 1), (3, 3), (4, 2), (4, 4)]:
    c, s = cos_sin(m * n, N); p, qq = rr(), rr()
    ma[(j, m)] = c * p - s * qq; mb[(j, m)] = s * p + c * qq
def rows(prof_over=None, bover=None, drop=None):
    pr = dict(base); pr.update(prof_over or {})
    bf = (lambda i, j: bover.get((i, j), bfun(i, j))) if bover else bfun
    d = Data(Profiles(bf, pr["n"], pr["I2"], pr["I4"], pr["I6"], pr["j2"], pr["j4"], pr["pp"], pr["pp2"], pr["pp4"]), k, tau, sigma, dict(ma), dict(mb), N)
    if drop is not None: d = d.without(drop)
    cx = Ctx(d)
    return [C(cx, 2, 0), C(cx, 3, 0), C(cx, 3, 2), C(cx, 4, 0), C(cx, 4, 2), C(cx, 4, 3)]
ref = rows()
def cmp(name, other):
    same = [(x - y).is_zero() for x, y in zip(ref, other)]
    print("%-28s rows unchanged [C20 C30 C32 | C40 C42 C43]: %s" % (name, same))
cmp("drop modes j=4", rows(drop=4))
cmp("drop modes j=3", rows(drop=3))
cmp("drop modes j=2", rows(drop=2))
cmp("change I6", rows(dict(I6=base["I6"] + 1)))
cmp("change j4", rows(dict(j4=base["j4"] + 1)))
cmp("change pp4", rows(dict(pp4=base["pp4"] + 1)))
cmp("change pp2", rows(dict(pp2=base["pp2"] + 1)))
cmp("change j2", rows(dict(j2=base["j2"] + 1)))
cmp("change I4", rows(dict(I4=base["I4"] + 1)))
cmp("change b50,b32", rows(bover={(5, 0): bfun(5, 0) + 1, (3, 2): bfun(3, 2) + 1}))
cmp("change b40", rows(bover={(4, 0): bfun(4, 0) + 1}))
cmp("change b30", rows(bover={(3, 0): bfun(3, 0) + 1}))
