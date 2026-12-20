"""M299 referee. Resultant of the lowest Q2 and C32 groups of Proposition M (from review/mixed_m.py's grouping)."""
import sys
sys.argv = ["mixed_m.py"]
sys.path.insert(0, "swarm/M299/review")
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    import mixed_m as M
import sympy as sp
m, xi = M.m, M.xi
gq = M.groups("Q2")[(-6, 2)]
gc = M.groups("C32")[(-8, 3)]
q = sp.factor_list(sp.numer(sp.together(gq)))
c = sp.factor_list(sp.numer(sp.together(gc)))
print("Q2 lowest factors:", q)
print("C32 lowest factors:", c)
qm = [f for f, e in q[1] if sp.degree(f, xi) == 2][0]
cm = [f for f, e in c[1] if sp.degree(f, xi) == 4][0]
R = sp.factor(sp.resultant(qm, cm, xi))
print("Res_xi(q_m, c_m) =", R)
print("real roots in m:", [r for r in sp.Poly(R, m).real_roots()])
# Q3 instead of C32
g3 = M.groups("Q3")
low3 = min(g3, key=lambda t: t[0] + t[1] * sp.Rational(-1, 2))
f3 = sp.factor_list(sp.numer(sp.together(g3[low3])))
print("Q3 lowest group", low3, "factors:", [(sp.degree(f, xi), e) for f, e in f3[1]])
q3 = [f for f, e in f3[1] if sp.degree(f, xi) >= 3][0]
R3 = sp.factor(sp.resultant(qm, q3, xi))
print("Res_xi(q_m, Q3 part) =", R3)
print("its real roots m < 1:", [sp.N(r, 8) for r in sp.Poly(R3, m).real_roots() if r < 1])
