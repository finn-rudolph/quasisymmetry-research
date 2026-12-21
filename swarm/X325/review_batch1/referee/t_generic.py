"""Cross-validation of qs.py against the packet's own HasIncrementsOn formulas on random regular data."""
import random, sys, time
from fractions import Fraction as Fr
from math import factorial
from qs import *

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
N = int(sys.argv[2]) if len(sys.argv) > 2 else 16

def rr(lo=-3, hi=3, den=4):
    return Fr(random.randint(lo * den, hi * den), den)

def rnz():
    while True:
        x = rr()
        if x != 0: return x

def rser(N, scale=1):
    return Ser([rr() for _ in range(N)])

def cos_sin(w, N):
    c = [Fr(0)] * N; s = [Fr(0)] * N
    for j in range(N):
        if j % 2 == 0: c[j] = Fr((-1) ** (j // 2)) * w ** j / factorial(j)
        else: s[j] = Fr((-1) ** (j // 2)) * w ** j / factorial(j)
    return Ser(c), Ser(s)

bvals = {}
def bfun(i, j):
    if (i, j) not in bvals: bvals[(i, j)] = rr()
    return bvals[(i, j)]
n = rnz()
prof = Profiles(bfun, n, rr(), rr(), rr(), rr(), rr(), rr(), rr(), rr())
k = Ser([abs(rnz())] + [rr() for _ in range(N - 1)])
tau = rser(N); sigma = rser(N)
ma, mb = {}, {}
amp = {}
for (j, m) in [(1, 1), (2, 2), (3, 1), (3, 3), (4, 2), (4, 4)]:
    c, s = cos_sin(m * n, N)
    p, qq = rr(), rr(); amp[(j, m)] = (p, qq)
    # a + i b = (p + i q) e^{i m n t}
    ma[(j, m)] = c * p - s * qq
    mb[(j, m)] = s * p + c * qq
    assert (ma[(j, m)].der() + mb[(j, m)] * (m * n)).is_zero() and (mb[(j, m)].der() - ma[(j, m)] * (m * n)).is_zero()
d = Data(prof, k, tau, sigma, ma, mb, N)
t0 = time.time()
cx = Ctx(d)
x = sigma * (-n)
pD = k.der() * k.inv() + x
def show(name, s, nshow=3):
    print("  %-34s len=%2d zero=%s  %s" % (name, len(s), s.is_zero(), [str(c) for c in s.c[:nshow]]))
for m in range(2, 6):
    print("m =", m, "deg(shape) =", max((i + j for comp in shape(cx, m) for (i, j) in comp), default=0))
    show("pivot C d %d 1" % m, C(cx, m, 1))
    for i in range(m):
        pass
print("time shape", time.time() - t0)
# increments: delta w.r.t. removing modes j = m-1
def delta(m, i):
    cx0 = Ctx(d.without(m - 1))
    return C(cx, m, i) - C(cx0, m, i)
def dQ(m):
    return delta(m, 0) * (Fr(m - 1) * n)
a, b = ma[(1, 1)], mb[(1, 1)]
show("linear: dQ2 - claim", dQ(2) - (pD * a + b * n) * Fr(2, 3))
a, b = ma[(2, 2)], mb[(2, 2)]
show("quadratic: dQ3 - claim", dQ(3) - (pD * a * 2 + b * (3 * n)))
show("quadratic: dC32 - claim", delta(3, 2) - b * Fr(-1, 2))
a, b, c, e = ma[(3, 1)], mb[(3, 1)], ma[(3, 3)], mb[(3, 3)]
show("cubic: dQ4 - claim", dQ(4) - (pD * (a + c * 9) * 2 + (b + e * 9) * (4 * n)) * Fr(1, 5))
show("cubic: dC42 - claim", delta(4, 2) - (b - e * 9) * Fr(1, 5))
show("cubic: dC43 - claim", delta(4, 3) - (c * 3 - a) * Fr(1, 5))
a, b, c, e = ma[(4, 2)], mb[(4, 2)], ma[(4, 4)], mb[(4, 4)]
show("quartic: dQ5 - claim", dQ(5) - (pD * (a + c * 4) * 4 + (b + e * 5) * (8 * n)) * Fr(1, 3))
show("quartic: dC52 - claim", delta(5, 2) - e * (-4))
show("quartic: dC53 - claim", delta(5, 3) - (a * (-2) + c * 8) * Fr(1, 3))
show("quartic: dC54 - claim", delta(5, 4) - (b * (-1) + e * 2) * Fr(1, 3))
print("total time", time.time() - t0)
# the `direct` field
def initialTerminal(dd, m):
    c = Ctx(dd)
    return terminal(c, beforeFree(c, m, shape(c, m - 1)), m)
ok = True
for m in range(2, 6):
    diff = p_sub(initialTerminal(d, m), initialTerminal(d.without(m - 1), m))
    rt = R(transported(d, m - 1), N)
    for i in range(m):
        lhs = cf(diff, m - 1 - i, i, N); rhs = cf(rt, m - 1 - i, i, N) * Fr(1, m + 1)
        z = (lhs - rhs).is_zero(); ok &= z
        if not z: print("direct FAILS at", m, i)
print("direct field holds for m=2..5, all i<m:", ok)
