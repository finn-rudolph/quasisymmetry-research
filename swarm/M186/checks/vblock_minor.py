"""M186 check 3: the repeated scalar block in the degree-37 count of line.md.

Model of the decoupled V = (sigma, X sigma / D, X^2 sigma / D^2) block:
    T V = (-D C Id + N0 + D^{-1} N1) V,   N0 V = (0, -J V_0, -2 J V_1),  N1 V = (0, 0, kappa V_0),
row recursion  c_{i+1} = T c_i + c_i M,  c_0 = D^2 q (g, 0, 1) + D (a0, a1, a2) + (b0, b1, b2)
with C, J, g, q, kappa, a*, b* generic functions of arclength (random rational polynomials, exact).
Claims checked for every triple of rows i1 < i2 < i3 <= 8:
    deg_D det(c_i1, c_i2, c_i3) <= 6 + (i1 + i2 + i3 - 3),
and for (6,7,8): top coefficient = (-C)^18 q^3 * 2 W,  W = J g'' - J' g' + 2 J^3.
Then the order count: maximum over the choice of the three V rows of (U orders) + (V order).
"""
import sympy as sp, random, itertools
random.seed(1861)
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
l, D = sp.symbols('l D')
rc = lambda: sp.Rational(random.randint(-5, 5), random.randint(1, 4))
rp = lambda: sum(rc()*l**i for i in range(3)) + 1
C, J, g, q, kap = rp(), rp(), rp(), rp(), rp()
aa = [rp() for _ in range(3)]; bb = [rp() for _ in range(3)]
T = lambda F: sp.diff(F, l)
M = sp.Matrix([[-D*C, 0, 0], [-J, -D*C, 0], [kap/D, -2*J, -D*C]])   # (M V)_i rows
c = [sp.Matrix([[D**2*q*g + D*aa[0] + bb[0], D*aa[1] + bb[1], D**2*q + D*aa[2] + bb[2]]])]
for i in range(8):
    c.append((c[-1].applyfunc(T) + c[-1]*M).applyfunc(sp.expand))
def degD(expr):
    expr = sp.expand(expr*D**20)
    return sp.Poly(expr, D).degree() - 20 if expr != 0 else None
def top(expr):
    expr = sp.expand(expr*D**20)
    return sp.factor(sp.Poly(expr, D).LC())
ok = True; worst = []
dets = {}
for tri in itertools.combinations(range(9), 3):
    dt = sp.Matrix.vstack(*[c[i] for i in tri]).det(method='berkowitz')
    dg = degD(dt); bound = 6 + sum(tri) - 3
    dets[tri] = dg
    if dg is not None and dg > bound: ok = False
    if dg == bound: worst.append(tri)
say("deg_D of every 3x3 minor <= 6 + (i1+i2+i3-3):", ok, "| number of triples attaining the bound:", len(worst), "of 84")
dt = sp.Matrix.vstack(c[6], c[7], c[8]).det(method='berkowitz')
W = J*T(T(g)) - T(J)*T(g) + 2*J**3
pred = (-C)**18*q**3*2*W
say("rows (6,7,8): degree", degD(dt), "| top coefficient - (-C)^18 q^3 2W =", sp.expand(top(dt) - pred))
# order count in lambda (D = lambda^2): U-block row orders 5,5,6,...,12; V minor order <= 12 + 2(sum - 3)
oU = [5, 5, 6, 7, 8, 9, 10, 11, 12]
best = sorted(((sum(oU[i] for i in range(9) if i not in tri) + 12 + 2*(sum(tri) - 3), tri)
               for tri in itertools.combinations(range(9), 3)), reverse=True)[:3]
say("largest total orders (order, V rows):", best, "| minus column weights 14 ->", best[0][0] - 14, "= 2 *", (best[0][0] - 14)//2)
open(__file__.replace('.py', '.txt'), 'w').write("\n".join(out) + "\n")
