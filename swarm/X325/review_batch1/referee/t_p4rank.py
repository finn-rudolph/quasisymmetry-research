import sys
from stage import *
a = Fr(sys.argv[1]); t = Fr(sys.argv[2]); om = Fr(sys.argv[3])
x = t * t
A, B = (x * x + 1) / (2 * x), (x * x - 1) / (2 * x)
c0, s0, k0 = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t), Fr(1)
red = solve_q2(a, A, B, c0, s0, k0, om, N=30)
print("Q2 (26 Taylor coefficients): rank", len(red))
b20, pp = lin_solve_2x2(red)
b02 = b20 - red[2].d.get((), Fr(0))
env = dict(b11=MP(), b02=b02, b20=b20, pp=pp)
def bfun(i, j):
    nm = "b%d%d" % (i, j)
    return env.get(nm, S(nm))
prof = dict(b=bfun, I2=S("I2"), I4=S("I4"), I6=S("I6"), j2=Fr(0), j4=S("j4"), pp=pp, pp2=S("pp2"), pp4=S("pp4"))
outs = {}
for N in (14, 20, 30):
    d, aux = conic_data(a, A, B, om, c0, s0, k0, prof, (S("U"), S("V")), N)
    cx = Ctx(d)
    c32 = C(cx, 3, 2); q3 = Q(cx, 3)
    red2, monos = rref_equations(c32.c + q3.c)
    outs[N] = [repr(r) for r in red2]
    print("N=%d: %d+%d Taylor coefficients, %d monomials, rank %d, same as previous: %s" % (N, len(c32), len(q3), len(monos), len(red2), outs[N] == outs.get({20: 14, 30: 20}.get(N))), flush=True)
