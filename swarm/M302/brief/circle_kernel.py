"""Brief writer's first test for M302: congruent circle lines in class K.

Y = rho (cos th, sin th, 0), body velocity along sigma: w + Omega x Y.
Condition beta_sigma: <Y_tau, w + Omega x Y> = beta_sigma |Y_tau|^2 for all tau.
Dividing by rho*th_tau (th_tau > 0), it reads, as an identity in th:
    -w1 sin th + w2 cos th + rho*Om3 = beta_sigma * rho * th_tau(th).
Check symbolically that w3, Om1, Om2 drop out, and that the residual is exactly the
speed law th_tau = d3 - c1 sin th + c2 cos th with w1 = rho c1, w2 = rho c2, Om3 = d3 (beta_sigma = 1).
"""
import sympy as sp

th, rho = sp.symbols('theta rho', positive=True)
w1, w2, w3, O1, O2, O3, bs, c1, c2, d3 = sp.symbols('w1 w2 w3 O1 O2 O3 beta_s c1 c2 d3', real=True)
g = sp.Function('g')(th)  # th_tau as a function of th

Y = sp.Matrix([rho*sp.cos(th), rho*sp.sin(th), 0])
Yth = Y.diff(th)
Ytau = Yth*g
w = sp.Matrix([w1, w2, w3])
Om = sp.Matrix([O1, O2, O3])
V = w + Om.cross(Y)
lhs = sp.expand(Ytau.dot(V))
rhs = sp.expand(bs*Ytau.dot(Ytau))
res = sp.simplify((lhs - rhs)/(rho*g))
print("residual / (rho th_tau) =", res)
free = [s for s in (w3, O1, O2) if res.has(s)]
print("w3, O1, O2 appear:", free)
# Substitute the speed law and the body rates
sub = {w1: rho*c1, w2: rho*c2, O3: d3, bs: 1}
law = d3 - c1*sp.sin(th) + c2*sp.cos(th)
check = sp.simplify(res.subs(sub).subs(g, law))
print("residual with speed law =", check)
ok = (not free) and check == 0
print("PASS" if ok else "FAIL")
raise SystemExit(0 if ok else 1)
