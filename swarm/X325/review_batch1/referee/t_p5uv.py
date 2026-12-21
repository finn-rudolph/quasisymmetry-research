import sys, time
from stage import *
a = Fr(sys.argv[1]); t = Fr(sys.argv[2]); om = Fr(sys.argv[3]); N = int(sys.argv[4])
x = t * t
A, B = (x * x + 1) / (2 * x), (x * x - 1) / (2 * x)
c0, s0, k0 = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t), Fr(1)
red = solve_q2(a, A, B, c0, s0, k0, om)
b20, pp = lin_solve_2x2(red)
b02 = b20 - red[2].d.get((), Fr(0))
env = dict(b11=MP(), b02=b02, b20=b20, pp=pp)
def mk(env):
    def bfun(i, j):
        nm = "b%d%d" % (i, j)
        return env.get(nm, S(nm))
    return dict(b=bfun, I2=S("I2"), I4=S("I4"), I6=S("I6"), j2=Fr(0), j4=S("j4"), pp=pp, pp2=S("pp2"), pp4=S("pp4"))
d, aux = conic_data(a, A, B, om, c0, s0, k0, mk(env), (S("U"), S("V")), 16)
cx = Ctx(d)
red2, monos = rref_equations(C(cx, 3, 2).c + Q(cx, 3).c)
for r in red2:
    if r.d.get((("b03", 1),)) == 1: env["b03"] = S("b03") - r
    if r.d.get((("b12", 1),)) == 1: env["b12"] = S("b12") - r
d, aux = conic_data(a, A, B, om, c0, s0, k0, mk(env), (S("U"), S("V")), N)
cx = Ctx(d)
c42 = C(cx, 4, 2); c43 = C(cx, 4, 3); q4 = Q(cx, 4)
red3, monos = rref_equations(c42.c + c43.c + q4.c)
out = ["a=%s t=%s A=%s om=%s N=%d: monomials %d rank %d" % (a, t, A, om, N, len(monos), len(red3))]
for r in red3:
    if r.d.get((("U", 1),)) == 1 or r.d.get((("V", 1),)) == 1:
        out.append("   0 = %s" % r)
print("\n".join(out))
