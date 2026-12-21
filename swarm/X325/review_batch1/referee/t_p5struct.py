import sys, time
from stage import *
a = Fr(sys.argv[1]); t = Fr(sys.argv[2]); om = Fr(sys.argv[3]); N = int(sys.argv[4])
x = t * t
A, B = (x * x + 1) / (2 * x), (x * x - 1) / (2 * x)
c0, s0, k0 = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t), Fr(1)
red = solve_q2(a, A, B, c0, s0, k0, om)
b20, pp = lin_solve_2x2(red)
b02 = b20 - red[2].d.get((), Fr(0))
# P4 linear relations found before: b03 = b21, b12 = b30 - c  (c read off below at short order)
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
    if (("b03", 1),) in r.d and r.d[(("b03", 1),)] == 1:
        env["b03"] = S("b03") - r      # b03 = -(rest)
    if (("b12", 1),) in r.d and r.d[(("b12", 1),)] == 1:
        env["b12"] = S("b12") - r
print("b03 =", env["b03"], "; b12 =", env["b12"], flush=True)
t0 = time.time()
d, aux = conic_data(a, A, B, om, c0, s0, k0, mk(env), (S("U"), S("V")), N)
cx = Ctx(d)
c42 = C(cx, 4, 2); print("C42 len", len(c42), "t=%.0f" % (time.time() - t0), flush=True)
c43 = C(cx, 4, 3); q4 = Q(cx, 4)
print("lens", len(c42), len(c43), len(q4), "t=%.0f" % (time.time() - t0), flush=True)
for nm, eqs in [("C42", c42.c), ("C43", c43.c), ("Q4", q4.c), ("all", c42.c + c43.c + q4.c)]:
    red3, monos = rref_equations(eqs)
    names = sorted({n_ for m in monos for n_, _ in m})
    print(nm, ": symbols", names, "monomials", len(monos), "rank", len(red3), flush=True)
    if nm == "all":
        print("monomial list:", ["*".join(n_ if e == 1 else "%s^%d" % (n_, e) for n_, e in m) or "1" for m in monos])
        for r in red3:
            keys = sorted(r.d, key=lambda k: (-sum(e for _, e in k), k))
            print("   0 =", " + ".join("%.6g*%s" % (float(r.d[k]), "*".join(n_ if e == 1 else "%s^%d" % (n_, e) for n_, e in k) or "1") for k in keys))
