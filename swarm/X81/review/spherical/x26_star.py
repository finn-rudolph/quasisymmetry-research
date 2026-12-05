"""X81 referee (part S): independent derivation of the geometric-axis obstruction (*) of cylinder_screen.md for the
strict invariant sector (lambda = 0) and its evaluation on X26's family.

Own rows: cylindrical strain of v = (a, b, c) (lambda = 0), direction (s_z, 1, -s_R), multiplied by powers of R;
ansatz a = R A(w,z), b = R B(w,z), c = C(w,z), w = R^2, s_z = h(w,z), s_R = R Q(w,z).
Solve order by order in w with C_0 = 0 (vertical translation removed), C_1 = c1(z) != 0, and collect the first
compatibility condition. Then substitute the normalised flux S = -sqrt(1 - t^2 - p w - D4 w^2 - E w^3) of X26's
family in length units (cylinder_screen.md) and compute the ideal of the coefficient conditions in (a, b, j, E).
"""
import sympy as sp
import time
t0 = time.time()
R, z, w = sp.symbols('R z w')
N = 3
# background as series in w with symbolic z-functions
hs = [sp.Function(f'h{i}')(z) for i in range(N)]
Qs = [sp.Function(f'Q{i}')(z) for i in range(N)]
h = sum(hs[i] * w**i for i in range(N)); Q = sum(Qs[i] * w**i for i in range(N))
As = [sp.Function(f'A{i}')(z) for i in range(N)]
Bs = [sp.Function(f'B{i}')(z) for i in range(N)]
Cs = [sp.Function(f'C{i}')(z) for i in range(N + 1)]
Aw = sum(As[i] * w**i for i in range(N)); Bw = sum(Bs[i] * w**i for i in range(N)); Cw = sum(Cs[i] * w**i for i in range(N + 1))
# cylindrical fields in R (w = R^2), own strain formulas
a = R * Aw.subs(w, R**2); b = R * Bw.subs(w, R**2); c = Cw.subs(w, R**2)
t = h.subs(w, R**2); q = R * Q.subs(w, R**2)
S_RR = sp.diff(a, R); S_pp = a / R; S_zz = sp.diff(c, z)
S_Rp = (sp.diff(b, R) - b / R) / 2; S_Rz = (sp.diff(a, z) + sp.diff(c, R)) / 2; S_pz = sp.diff(b, z) / 2
E_R = S_RR * t + S_Rp - S_Rz * q
E_p = S_Rp * t + S_pp - S_pz * q
E_z = S_Rz * t + S_pz - S_zz * q
div = S_RR + S_pp + S_zz
rows = [sp.expand(e) for e in (E_R, E_p, E_z, div)]

def coeff(e, k):
    return sp.expand(e).coeff(R, k)

sol = {Cs[0]: 0, As[0]: 0}
c1 = Cs[1]
L = sp.Symbol('Lz')
def sub(e):
    e = e.subs(sol).doit()
    return sp.expand(e)

# collect equations by power of R; solve successively
unknown_order = []
eqs_all = []
for k in range(0, 2 * N):
    for i, rw in enumerate(rows):
        co = sub(coeff(rw, k))
        if co != 0:
            eqs_all.append((k, i, co))
# Solve in a fixed order: B0', A1, B1, C2, A2, then compatibility
def solve_for(expr, var):
    s_ = sp.solve(expr, var)
    assert len(s_) == 1
    return s_[0]
def find(kk, ii):
    for k, i, co in eqs_all:
        if k == kk and i == ii:
            return sub(co)
    return None
for k, i, co in eqs_all[:12]:
    print('R^%d row %d:' % (k, i), sp.simplify(co))
print('seconds %.1f' % (time.time() - t0))

# ---- solve the recursion, keep C1 symbolic with C1' = L C1 (L from the R^2 row-1 equation)
eq = {(k, i): sub(co) for k, i, co in eqs_all}
B0p = solve_for(eq[(1, 2)], sp.Derivative(Bs[0], z))           # B0' = -2 h0 C1
A1 = solve_for(eq[(2, 3)], As[1])                               # A1 = -C1'/4
B1 = solve_for(eq[(2, 0)].subs(As[1], A1), Bs[1])
row21 = sp.expand(eq[(2, 1)].subs({sp.Derivative(Bs[0], z): B0p}).subs({Bs[1]: B1}).subs({As[1]: A1}))
C1p = solve_for(row21, sp.Derivative(Cs[1], z))                 # C1' = L C1
Lexpr = sp.simplify(C1p / Cs[1])
print('L =', Lexpr)
def red(e):
    """replace derivatives of C1 using C1' = L C1, repeatedly"""
    e = e.doit()
    for _ in range(4):
        e = e.subs(sp.Derivative(Cs[1], (z, 3)), sp.diff(sp.diff(Lexpr * Cs[1], z), z))
        e = e.subs(sp.Derivative(Cs[1], (z, 2)), sp.diff(Lexpr * Cs[1], z))
        e = e.subs(sp.Derivative(Cs[1], z), Lexpr * Cs[1])
        e = e.doit()
    return sp.expand(e)
A1 = red(A1); B1 = red(B1)
C2 = solve_for(eq[(3, 2)].subs({As[1]: A1, Bs[1]: B1}).doit(), Cs[2])
C2 = red(C2)
A2 = red(solve_for(eq[(4, 3)].subs(Cs[2], C2).doit(), As[2]))
r0 = red(eq[(4, 0)].subs({As[2]: A2, Cs[2]: C2, As[1]: A1, Bs[1]: B1}).doit())
r1 = red(eq[(4, 1)].subs({sp.Derivative(Bs[0], z): B0p}).subs({As[2]: A2, Cs[2]: C2, As[1]: A1, Bs[1]: B1}).doit())
r1 = red(r1)
B2r0 = solve_for(r0, Bs[2])
obstruction = sp.simplify(red(r1.subs(Bs[2], B2r0)) / Cs[1])
print('obstruction general (h_i, Q_i):', sp.count_ops(obstruction), 'ops; seconds %.1f' % (time.time() - t0))

# ---- X26 data in length units: S = -sqrt(1 - t^2 - p w - D4 w^2 - E w^3)
aa, bb, jj, EE = sp.symbols('a b j E')
tt = z
p = aa + bb * tt**2 + 8 * EE * tt**4
D4 = jj - 12 * EE * tt**2
F = 1 - tt**2 - p * w - D4 * w**2 - EE * w**3
S = -sp.sqrt(F)
hser = sp.series(sp.diff(S, tt), w, 0, 3).removeO()
Qser = sp.series(2 * sp.diff(S, w), w, 0, 3).removeO()
data = {}
for i in range(N):
    data[hs[i]] = sp.simplify(hser.coeff(w, i))
    data[Qs[i]] = sp.simplify(Qser.coeff(w, i))
ob = obstruction
# substitute functions and their z-derivatives
for i in range(N):
    for kder in (3, 2, 1):
        ob = ob.subs(sp.Derivative(hs[i], (z, kder)), sp.diff(data[hs[i]], tt, kder))
        ob = ob.subs(sp.Derivative(Qs[i], (z, kder)), sp.diff(data[Qs[i]], tt, kder))
ob = ob.subs({hs[i]: data[hs[i]] for i in range(N)}).subs({Qs[i]: data[Qs[i]] for i in range(N)})
ob = sp.factor(sp.together(sp.simplify(ob)))
num, den = sp.fraction(ob)
print('denominator:', sp.factor(den))
num = sp.expand(num)
# the numerator may carry a power of sqrt(1 - t^2); strip it
num = sp.expand(sp.simplify(num / sp.sqrt(1 - tt**2)**sp.Poly(num, sp.sqrt(1 - tt**2)).degree())) if num.has(sp.sqrt(1 - tt**2)) else num
assert not num.has(sp.sqrt(1 - tt**2)), num
conds = [co for co in sp.Poly(num, tt).coeffs() if co != 0]
print('number of coefficient conditions', len(conds))
G = sp.groebner(conds, aa, bb, jj, EE, order='grevlex')
print('own basis over Q:', list(G))
# j != 0 is forced by the family (j = ell^2/d); test with an inverse
u = sp.Symbol('u')
G2 = sp.groebner(conds + [1 - u * jj], u, aa, bb, jj, EE, order='grevlex')
print('with j invertible:', list(G2))
print('seconds %.1f' % (time.time() - t0))
