import sys
from stage import *
a = Fr(4, 3); t = Fr(2); om = Fr(1); N = 16
x = t * t
A, B = (x * x + 1) / (2 * x), (x * x - 1) / (2 * x)
c0, s0, k0 = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t), Fr(1)
def bfun(i, j): return S("b%d%d" % (i, j))
prof = dict(b=bfun, I2=S("I2"), I4=S("I4"), I6=S("I6"), j2=S("j2"), j4=S("j4"), pp=S("pp"), pp2=S("pp2"), pp4=S("pp4"))
d, aux = conic_data(a, A, B, om, c0, s0, k0, prof, (S("U"), S("V")), N)
cx = Ctx(d)
red, monos = rref_equations(Q(cx, 2).c)
print("Q2 with j2 symbolic: rank", len(red))
for r in red: print("   0 =", r)
