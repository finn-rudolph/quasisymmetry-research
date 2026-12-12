"""X140 brief writer's first test: an independent check of S5's on-axis moment identity.

S5 (rounds/R21/strategy/strategy.tex, Sec. "A binormal identity for the exceptional integer case", eq. (moment)) claims:
for a harmonic chi (B = grad chi) along a unit-speed field line with G = B.grad|B|^2 = O(r^3), on the line
    E' = 0,            E = x^2 + y^2 + k^2/4,  x = k'/k, y = tau,
    D_J(Delta G / 4) = -4 S'',   J = k e_2 (binormal),  S = x y' - y x' + (E + x^2 + y^2) y.

Route here (independent of S5's matrix calculus and of axis.py): Frenet tubular coordinates (L, a, b) around the
line, the exact metric, a general harmonic chi = L + sum c_mn(L) a^m b^n through degree 5 solved order by order
from the Laplace equation, then F = |grad chi|^2 and G = <grad chi, grad F> as truncated series. Impose G = 0 to
degree 2 in (a, b), solve for the quadrupole and the free 3-jet, and compare.

Prints PASS/FAIL lines; exits 3 if a check could not be completed, 1 on a FAIL.
"""
import sys
import sympy as sp

L = sp.Symbol('L', real=True)
k = sp.Function('k')(L)
tau = sp.Integer(0)  # planar variant
DMAX = 5  # degree of chi in (a, b)


# ---------- truncated series in (a, b) with coefficients in functions of L ----------
def trunc(s, d):
    return {mn: c for mn, c in s.items() if mn[0] + mn[1] <= d and c != 0}


def add(*ss):
    out = {}
    for s in ss:
        for mn, c in s.items():
            out[mn] = out.get(mn, 0) + c
    return {mn: c for mn, c in out.items() if c != 0}


def scale(s, f):
    return {mn: f * c for mn, c in s.items()}


def mul(s1, s2, d):
    out = {}
    for (m1, n1), c1 in s1.items():
        for (m2, n2), c2 in s2.items():
            if m1 + m2 + n1 + n2 <= d:
                key = (m1 + m2, n1 + n2)
                out[key] = out.get(key, 0) + c1 * c2
    return {mn: c for mn, c in out.items() if c != 0}


def da(s):
    return {(m - 1, n): m * c for (m, n), c in s.items() if m > 0}


def db(s):
    return {(m, n - 1): n * c for (m, n), c in s.items() if n > 0}


def dL(s):
    out = {mn: sp.diff(c, L) for mn, c in s.items()}
    return {mn: c for mn, c in out.items() if c != 0}


def mono(m, n, c=1):
    return {(m, n): c}


ONE = {(0, 0): sp.Integer(1)}
D = DMAX + 2  # working degree for metric factors

# ---------- metric of Frenet tubular coordinates ----------
# X = r(L) + a N + b Bn; dX/dL = (1 - k a) T - tau b N + tau a Bn.
# g_LL = h^2 + tau^2 (a^2 + b^2), g_La = -tau b, g_Lb = tau a, g_aa = g_bb = 1, g_ab = 0; sqrt(det g) = h = 1 - k a.
a_, b_ = sp.symbols('a b')
h_exact = 1 - k * a_
g = sp.Matrix([[h_exact**2 + tau**2 * (a_**2 + b_**2), -tau * b_, tau * a_],
               [-tau * b_, 1, 0],
               [tau * a_, 0, 1]])
ginv_exact = sp.simplify(g.inv())
assert sp.simplify(g.det() - h_exact**2) == 0
claimed = sp.Matrix([[1, tau * b_, -tau * a_],
                     [tau * b_, h_exact**2 + tau**2 * b_**2, -tau**2 * a_ * b_],
                     [-tau * a_, -tau**2 * a_ * b_, h_exact**2 + tau**2 * a_**2]]) / h_exact**2
assert sp.simplify(ginv_exact - claimed) == sp.zeros(3, 3)

inv_h = {(n, 0): k**n for n in range(D + 1)}                 # 1/h
inv_h2 = {(n, 0): (n + 1) * k**n for n in range(D + 1)}      # 1/h^2
h = {(0, 0): sp.Integer(1), (1, 0): -k}
# g^{ij} as series
gLL = inv_h2
gLa = mul(mono(0, 1, tau), inv_h2, D)
gLb = mul(mono(1, 0, -tau), inv_h2, D)
gaa = add(ONE, mul(mono(0, 2, tau**2), inv_h2, D))
gab = mul(mono(1, 1, -tau**2), inv_h2, D)
gbb = add(ONE, mul(mono(2, 0, tau**2), inv_h2, D))
G_INV = {('L', 'L'): gLL, ('L', 'a'): gLa, ('L', 'b'): gLb, ('a', 'L'): gLa, ('b', 'L'): gLb,
         ('a', 'a'): gaa, ('a', 'b'): gab, ('b', 'a'): gab, ('b', 'b'): gbb}
DER = {'L': dL, 'a': da, 'b': db}


def inner_grad(f1, f2, d):
    """g^{ij} f1_i f2_j truncated at degree d."""
    out = {}
    for i in 'Lab':
        for j in 'Lab':
            out = add(out, mul(G_INV[(i, j)], mul(DER[i](f1), DER[j](f2), d), d))
    return trunc(out, d)


def laplacian(f, d):
    """(1/h) d_i (h g^{ij} f_j), truncated at degree d."""
    tot = {}
    for i in 'Lab':
        flux = {}
        for j in 'Lab':
            flux = add(flux, mul(G_INV[(i, j)], DER[j](f), d + 2))
        flux = mul(h, flux, d + 2)
        tot = add(tot, DER[i](flux))
    return trunc(mul(inv_h, tot, d), d)


# ---------- harmonic chi through degree DMAX ----------
c = {}
for dd in range(2, DMAX + 1):
    for m in range(dd + 1):
        c[(m, dd - m)] = sp.Function(f'c{m}{dd - m}')(L)
chi = add({(0, 0): L}, {mn: f for mn, f in c.items()})

subs_lap = {}
for dd in range(0, DMAX - 1):           # Laplace at degree dd fixes c_{m+2, n}, m + n = dd
    lap = laplacian(chi, dd)
    for m in range(dd + 1):
        n = dd - m
        eq = sp.expand(lap.get((m, n), 0))
        unk = c[(m + 2, n)]
        sol = sp.solve(eq, unk, dict=True)
        assert len(sol) == 1
        val = sp.expand(sol[0][unk])
        subs_lap[unk] = val
        chi = {mn: sp.expand(cc.subs(unk, val)) for mn, cc in chi.items()}
# substitute once more until stable (later solutions may contain earlier unknowns)
for _ in range(4):
    chi = {mn: sp.expand(cc.subs(subs_lap)) for mn, cc in chi.items()}
lap_check = laplacian(chi, DMAX - 2)
lap_ok = all(sp.simplify(v) == 0 for v in lap_check.values())
print(('PASS' if lap_ok else 'FAIL'), 'chi harmonic through degree', DMAX - 2)

free = {dd: (c[(0, dd)], c[(1, dd - 1)]) for dd in range(2, DMAX + 1)}

# ---------- F and G ----------
F = inner_grad(chi, chi, DMAX - 1)
G = inner_grad(chi, F, DMAX - 2)
print('F00 =', sp.simplify(F.get((0, 0), 0)), '; F10 =', sp.simplify(F.get((1, 0), 0)),
      '; F01 =', sp.simplify(F.get((0, 1), 0)))

# degree 1 of G: solve for the quadrupole (free c02, c11)
eqs1 = [sp.expand(G.get((1, 0), 0)), sp.expand(G.get((0, 1), 0))]
sol1 = sp.solve(eqs1, list(free[2]), dict=True)
if len(sol1) != 1:
    print('could not solve degree-1 conditions:', sol1)
    sys.exit(3)
sol1 = sol1[0]
print('quadrupole:', {str(kk): sp.simplify(v) for kk, v in sol1.items()})


def sub_all(expr, sol, nder=6):
    """substitute a solution for functions of L together with their L-derivatives"""
    e = expr
    for f, v in sol.items():
        for j in range(nder, 0, -1):
            e = e.subs(sp.Derivative(f, (L, j)), sp.diff(v, L, j))
        e = e.subs(f, v)
    return e


x = sp.diff(k, L) / k
y = tau
E = x**2 + y**2 + k**2 / 4

# second-order conditions
eqs2 = [sp.together(sub_all(G.get(mn, 0), sol1)) for mn in [(2, 0), (1, 1), (0, 2)]]
eqs2n = [sp.numer(e) for e in eqs2]
# which free 3-jet functions appear?
print('degree-2 conditions involve:', sorted({str(f) for e in eqs2n for f in e.atoms(sp.Function)
                                               if str(f).startswith('c')}))
# trace combination should be prop. to E'
trace = sp.simplify(sp.together(sub_all(laplacian(G, 0).get((0, 0), 0), sol1)))
print('Delta G on the axis (after degree-1 conditions; involves 3-jet?):',
      sorted({str(f) for f in trace.atoms(sp.Function) if str(f).startswith('c')}))

# solve two of the three for the free 3-jet; take the pair that is solvable
sol2 = None
for pair in [(0, 2), (0, 1), (1, 2)]:
    s = sp.solve([eqs2n[pair[0]], eqs2n[pair[1]]], list(free[3]), dict=True)
    if len(s) == 1:
        sol2 = s[0]
        rest = [i for i in range(3) if i not in pair][0]
        break
if sol2 is None:
    print('could not solve degree-2 conditions for the 3-jet')
    sys.exit(3)
resid = sp.factor(sp.together(sub_all(eqs2n[rest], sol2)))
Ep = sp.together(sp.diff(E, L))
ratio = sp.simplify(sp.together(resid / Ep))
print('residual of the third degree-2 condition / E\' =', ratio)
print(('PASS' if not ratio.has(sp.Derivative) and ratio.free_symbols <= {L} else 'CHECK'),
      'third condition is a multiple of E\' (energy law)')
trace2 = sp.simplify(sp.together(sub_all(trace, sol2) / Ep))
print('Delta G on axis / E\' =', trace2)

# ---------- D_J Delta G with J = k e_2 ----------
LapG = laplacian(G, 1)
DJ = sp.together(k * LapG.get((0, 1), 0) / 4)
DJ = sp.together(sub_all(sub_all(DJ, sol1), sol2))
fun4 = sorted({str(f) for f in DJ.atoms(sp.Function) if str(f).startswith('c')})
print('D_J(Delta G/4) involves jet functions:', fun4)

S = x * sp.diff(y, L) - y * sp.diff(x, L) + (E + x**2 + y**2) * y
offshell = sp.simplify(sp.together(DJ - (-4 * sp.diff(S, L, 2) + 8 * sp.diff(y * sp.diff(E, L), L))))
print('off-shell: D_J(DG/4) - (-4 S\'\' + 8 (y E\')\') =', offshell)

# on-shell (planar): impose E' = 0 by solving for k''
t1 = sp.solve(sp.Eq(sp.numer(sp.together(sp.diff(E, L))), 0), sp.diff(k, L, 2))
if len(t1) != 1:
    print('could not solve E\'=0 for k\'\'')
    sys.exit(3)
rep = {2: t1[0]}
cur = t1[0]
for j in range(3, 7):
    cur = sp.together(sp.diff(cur, L))
    for jj in range(j - 1, 1, -1):
        cur = cur.subs(sp.diff(k, L, jj), rep[jj])
    rep[j] = sp.together(cur)


def onshell(expr):
    e = expr
    for j in range(6, 1, -1):
        e = e.subs(sp.diff(k, L, j), rep[j])
    return sp.simplify(sp.together(e))


DJs = sp.simplify(DJ)
c13 = sp.Function('c13')(L)  # planar
print('coefficient of c13 and its derivatives in D_J(Delta G/4):',
      [sp.simplify(sp.diff(DJs, sp.diff(c13, L, j)) if j else sp.diff(DJs, c13)) for j in range(3)])
on = onshell(DJ + 4 * sp.diff(S, L, 2))
Spp_on = onshell(sp.diff(S, L, 2))
print('nonvacuous: on-shell S\'\' is', 'nonzero' if Spp_on != 0 else 'ZERO', '; e.g. S\'\' =', sp.count_ops(Spp_on), 'ops')
print('off-shell difference vanishes on-shell:', onshell(offshell) == 0)
print(('PASS' if on == 0 else 'FAIL'), 'on-shell D_J(Delta G/4) = -4 S\'\'  (difference:', on, ')')
print(('PASS' if offshell == 0 else 'INFO'), 'off-shell form with 8 (y E\')\'')
sys.exit(0 if on == 0 else 1)
