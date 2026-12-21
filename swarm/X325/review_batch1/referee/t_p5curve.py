"""Near the special curve where the P4 rows become solvable (a=4/3): are the P5 rows solvable too?"""
import sys, time
import numpy as np
from stage import *
from p4solve import *
a = Fr(4, 3); t = Fr(sys.argv[1]); om = Fr(sys.argv[2]); N = int(sys.argv[3])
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
d, aux = conic_data(a, A, B, om, c0, s0, k0, mk(env), (S("U"), S("V")), 20)
cx = Ctx(d)
red2, monos = rref_equations(C(cx, 3, 2).c + Q(cx, 3).c)
E, I4p, b30p, res, g = solve_p4(red2)
r1 = np.roots([float(v) for v in reversed(res[0])]); r2 = np.roots([float(v) for v in reversed(res[1])])
best = min(((abs(z1 - z2), z1, z2) for z1 in r1 for z2 in r2), key=lambda z: z[0])
print("closest pair of roots of the two P4 residual quartics:", best)
I2v = float(((best[1] + best[2]) / 2).real)
I4v = float(peval(I4p, Fr(I2v))); b30v = float(peval(b30p, Fr(I2v)))
print("I2 ~ %.8f  I4 ~ %.8f  b30 ~ %.8f" % (I2v, I4v, b30v))
for r in red2:
    if r.d.get((("b03", 1),)) == 1: env["b03"] = S("b03") - r
    if r.d.get((("b12", 1),)) == 1: env["b12"] = S("b12") - r
d, aux = conic_data(a, A, B, om, c0, s0, k0, mk(env), (S("U"), S("V")), N)
cx = Ctx(d)
c42 = C(cx, 4, 2); c43 = C(cx, 4, 3); q4 = Q(cx, 4)
red3, monos = rref_equations(c42.c + c43.c + q4.c)
print("P5 rows: monomials %d rank %d" % (len(monos), len(red3)))
vals = dict(I2=I2v, I4=I4v, b30=b30v)
unk = ["b22", "b40", "pp2"]
rows = []; rhs = []; skipped = []
for r in red3:
    names = {n_ for k in r.d for n_, _ in k}
    if names & {"U", "V", "b04", "b13", "b21", "b31"}:
        skipped.append(str(r)[:60]); continue
    co = [0.0] * 3; c = 0.0
    for k, v in r.d.items():
        v = float(v); un = None
        for n_, e in k:
            if n_ in vals: v *= vals[n_] ** e
            elif n_ in unk: un = n_; assert e == 1
            else: raise ValueError(n_)
        if un is None: c += v
        else: co[unk.index(un)] += v
    rows.append(co); rhs.append(-c)
print("rows kept", len(rows), "; rows that only fix U, V, b04, b13, b21:", len(skipped))
M = np.array(rows); y = np.array(rhs)
sol, resid, rk, sv = np.linalg.lstsq(M, y, rcond=None)
print("least squares in (b22, b40, pp2):", sol, "rank", rk)
print("residual vector:", M @ sol - y)
print("norm of residual %.4g   (norm of rhs %.4g)" % (np.linalg.norm(M @ sol - y), np.linalg.norm(y)))
