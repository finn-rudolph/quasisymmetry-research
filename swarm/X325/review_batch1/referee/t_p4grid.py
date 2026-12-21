import sys, time
from stage import *
from p4solve import *
import numpy as np
a = Fr(sys.argv[1]); t = Fr(sys.argv[2]); om = Fr(sys.argv[3]); sgn = int(sys.argv[4]) if len(sys.argv) > 4 else 1
N = 20
x = t * t
A, B = (x * x + 1) / (2 * x), (x * x - 1) / (2 * x)
c0, s0, k0 = (1 - t * t) / (1 + t * t), sgn * 2 * t / (1 + t * t), Fr(1)
red = solve_q2(a, A, B, c0, s0, k0, om)
if len(red) != 4:
    print("a=%s A=%s om=%s: Q2 rank %d" % (a, A, om, len(red)), [str(r) for r in red]); sys.exit()
b20, pp = lin_solve_2x2(red)
b02 = b20 - red[2].d.get((), Fr(0))
env = dict(b11=MP(), b02=b02, b20=b20, pp=pp)
def bfun(i, j):
    nm = "b%d%d" % (i, j)
    return env.get(nm, S(nm))
prof = dict(b=bfun, I2=S("I2"), I4=S("I4"), I6=S("I6"), j2=Fr(0), j4=S("j4"), pp=pp, pp2=S("pp2"), pp4=S("pp4"))
d, aux = conic_data(a, A, B, om, c0, s0, k0, prof, (S("U"), S("V")), N)
cx = Ctx(d)
c32 = C(cx, 3, 2); q3 = Q(cx, 3)
red2, monos = rref_equations(c32.c + q3.c)
names = sorted({nm for m in monos for nm, _ in m})
try:
    E, I4p, b30p, res, g = solve_p4(red2)
except AssertionError as e:
    print("a=%s A=%s om=%s: unexpected structure; monos %s rank %d" % (a, A, om, names, len(red2)))
    for r in red2: print("    0 =", r)
    sys.exit()
roots = [np.roots([float(v) for v in reversed(p)]) for p in res]
def fmt(rs): return "[" + ", ".join(("%.11g" % z.real) if abs(z.imag) < 1e-9 else ("%.3g%+.3gi" % (z.real, z.imag)) for z in rs) + "]"
print("a=%s t=%s A=%.4f om=%s: syms %s rank %d; gcd deg %d; roots1 %s roots2 %s" % (a, t, float(A), om, names, len(red2), len(g) - 1, fmt(roots[0]), fmt(roots[1])))
