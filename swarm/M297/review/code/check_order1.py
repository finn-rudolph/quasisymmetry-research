"""M297. Check: 21's order-one equations reproduce X151 J (r=-1): P=(g-1)/(2g-1) or g=-1/2, with P = n U1/T."""
import sys
sys.path.insert(0, "swarm/M297/review/code")
from local import make_ring, expand
import sympy as sp

R, G = make_ring(1)
S, eqs = expand(R, G, 1, rows="QCMN", verbose=False)
sy = {nm: sp.Symbol(nm) for nm in R.names()}
def tos(p):
    return sp.sympify(str(p).replace("^", "**"), locals=sy)
j, T, n, h = sy["j"], sy["T"], sy["n"], sy["h"]
E = {k: [sp.expand(tos(c).subs({h: 1 / n, sy["b11"]: 0}).subs(j, sp.I)) for c in v] for k, v in eqs.items()}
# order 0: Q0 -> b02, M0 -> c30
b02 = sp.solve(E["Q"][0], sy["b02"])[0]
c30 = sp.solve(E["M"][0].subs(sy["b02"], b02), sy["c30"])[0]
sub = {sy["b02"]: b02, sy["c30"]: c30, sy["X1"]: sp.solve(E["R"][1], sy["X1"])[0]}
P = sp.Symbol("P")
sub[sy["U1"]] = P * T / n
sub[sy["V1"]] = T * P * T / n  # Riccati order two: V1 = T U1
eq1 = [sp.together(sp.expand(E[s][1].subs(sub))) for s in "QCMN"]
sol = sp.solve(eq1[:2], [sy["pp"], P], dict=True)
print("Q1,C1 ->", [{k: sp.factor(v) for k, v in d.items()} for d in sol])
for s0 in sol:
    m = sp.factor(sp.numer(sp.together(eq1[2].subs(s0))))
    nn = sp.factor(sp.numer(sp.together(eq1[3].subs(s0))))
    print("M1:", m)
    print("N1:", nn)
    # eliminate I2
    I2 = sy["I2"]
    res = sp.factor(sp.resultant(sp.Poly(m, I2).as_expr(), sp.Poly(nn, I2).as_expr(), I2)) if m.has(I2) and nn.has(I2) else None
    print("resultant in I2:", res)
