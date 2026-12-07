"""M143 referee: Link 3 of Q1's composition (constant level-2 data => S = 0 on the axis), re-derived in the vacuum
bundle chart (chi, F, G), without Frenet tube coordinates (X80's route) and without M126's commuting fields (M126
Thm 3(c)).

Chart (M126 (S2); statement dictionary): u = d_chi; inverse metric g^{ij} has first row (F, G, h(F, G)) and
det g^{ij} = w(F, G)^2. On the core F = 1, G = 0, h = 0, so there
    g^{-1} = [[1, 0, 0], [0, A, Bc], [0, Bc, C]],  A = |dF|^2, Bc = <dF, dG>, C = (w0^2 + Bc^2)/A,
with A, Bc functions of chi (= arclength on the core, since B = d_chi is a unit vector there). S = (1/2) L_u g =
(1/2) d_chi g_ij: on the core it involves only chi-derivatives of core values.

Checks (exact, sympy, general functions):
 1. S(B, .) = 0 and tr S = 0 on the core (consistency).
 2. S on the core vanishes iff A' = Bc' = 0 (the 2x2 block is linear in A', Bc', and its kernel is A' = Bc' = 0).
 3. With A = 4 kappa^2, Bc = 4 sigma kappa^2, w0 = 4 kappa^2 nu (X80 (3), M126 (L2)): in the orthonormal normal frame
    N = grad F/|grad F|, L (unit, normal, orthogonal to N): S_NN = -kappa'/kappa, S_NL = -sigma'/(2 nu),
    S_LL = kappa'/kappa (X80 (3)/verdict 3; M126 Thm 3(c) under the dictionary).
 4. Dictionary from M126 Thm 3(a) (grad F <-> 2K, grad G <-> 2g in a Bishop frame): A = 4|K|^2, Bc = 4 Re(conj(K) g),
    and det = A C - Bc^2 = w0^2 holds with w0 = 4 Im(conj(K) g) exactly when C = |2 g|^2 (consistency of (L2) with
    the chart); sigma = Bc/A = Re(g/K) and nu = w0/(4 kappa^2) = Im(g/K), i.e. g/K = sigma + i nu.
Run: swarm/sw run M143 swarm/M143/review/axis_strain_chart.py   (prints PASS per item; exit 1 on failure)
"""
import sys
import sympy as sp

ok = True


def check(name, expr):
    global ok
    e = sp.simplify(expr)
    res = (e == 0)
    ok &= bool(res)
    print(('PASS ' if res else 'FAIL ') + name + ('' if res else f'   residual: {e}'))


chi = sp.symbols('chi', real=True)
w0 = sp.symbols('w0', nonzero=True, real=True)
A = sp.Function('A')(chi)
Bc = sp.Function('Bc')(chi)
C = (w0**2 + Bc**2) / A
Ginv = sp.Matrix([[1, 0, 0], [0, A, Bc], [0, Bc, C]])      # coordinates (chi, F, G), core values
check('det g^-1 = w0^2 on the core', Ginv.det() - w0**2)
g = sp.simplify(Ginv.inv())
S = (g.diff(chi) / 2).applyfunc(sp.simplify)                # S_ij = (1/2) d_chi g_ij (u = d_chi)

# 1. S(B, .) = 0 (B = d_chi on the core), tr S = g^{ij} S_ij = 0
Bv = sp.Matrix([1, 0, 0])
for j in range(3):
    check(f'S(B, e_{j}) = 0 on the core', (Bv.T * S)[j])
check('tr S = 0 on the core', (Ginv * S).trace())

# 2. S = 0 on the core iff A' = Bc' = 0
a1, b1 = sp.symbols('a1 b1')
Ssub = S.subs({sp.Derivative(A, chi): a1, sp.Derivative(Bc, chi): b1}).applyfunc(sp.simplify)
block = [Ssub[1, 1], Ssub[1, 2], Ssub[2, 2]]
lin = sp.Matrix([[sp.diff(e, a1), sp.diff(e, b1)] for e in block]).applyfunc(sp.simplify)
for i, e in enumerate(sp.Matrix(block) - lin * sp.Matrix([a1, b1])):
    check(f'S block entry {i} is linear in (A\', Bc\')', e)
print('rank of the map (A\', Bc\') -> S on the core:', lin.rank(simplify=True))
ok &= (lin.rank(simplify=True) == 2)

# 3. frame components with A = 4 kappa^2, Bc = 4 sigma kappa^2, w0 = 4 kappa^2 nu
kap = sp.Function('kappa')(chi)
sig = sp.Function('sigma')(chi)
Nflat = sp.Matrix([0, 1, 0]) / sp.sqrt(A)                   # dF/|dF|
Lflat = (sp.sqrt(A) / w0) * (sp.Matrix([0, 0, 1]) - (Bc / A) * sp.Matrix([0, 1, 0]))
Nv, Lv = Ginv * Nflat, Ginv * Lflat
check('|N| = 1', (Nflat.T * Ginv * Nflat)[0] - 1)
check('|L| = 1', (Lflat.T * Ginv * Lflat)[0] - 1)
check('<N, L> = 0', (Nflat.T * Ginv * Lflat)[0])
check('<N, B> = 0', (Nflat.T * Ginv * sp.Matrix([1, 0, 0]))[0])
check('<L, B> = 0', (Lflat.T * Ginv * sp.Matrix([1, 0, 0]))[0])
nu = w0 / (4 * kap**2)
subs = {A: 4 * kap**2, Bc: 4 * sig * kap**2}


def comp(X, Y):
    e = (X.T * S * Y)[0]
    return sp.simplify(e.subs(subs).doit())


check('S_NN = -kappa\'/kappa', comp(Nv, Nv) + kap.diff(chi) / kap)
check('S_NL = -sigma\'/(2 nu)', comp(Nv, Lv) + sig.diff(chi) / (2 * nu))
check('S_LL = kappa\'/kappa', comp(Lv, Lv) - kap.diff(chi) / kap)

# 4. dictionary to M126 Thm 3(a): grad F <-> 2K, grad G <-> 2g (complex coordinates in an orthonormal normal frame)
k1, k2, g1, g2 = sp.symbols('k1 k2 g1 g2', real=True)
K, gg = k1 + sp.I * k2, g1 + sp.I * g2
A_d = 4 * (k1**2 + k2**2)
Bc_d = 4 * (k1 * g1 + k2 * g2)
C_d = 4 * (g1**2 + g2**2)
w0_d = 4 * sp.im(sp.expand(sp.conjugate(K) * gg))
check('A = 4|K|^2', A_d - 4 * sp.expand(K * sp.conjugate(K)))
check('Bc = 4 Re(conj(K) g)', Bc_d - 4 * sp.re(sp.expand(sp.conjugate(K) * gg)))
check('A C - Bc^2 = w0^2 with w0 = 4 Im(conj(K) g)', sp.expand(A_d * C_d - Bc_d**2 - w0_d**2))
ratio = sp.expand(gg * sp.conjugate(K)) / (k1**2 + k2**2)   # g/K
check('sigma = Bc/A = Re(g/K)', Bc_d / A_d - sp.re(ratio))
check('nu = w0/(4 kappa^2) = Im(g/K)', w0_d / A_d - sp.im(ratio))

print('ALL PASS' if ok else 'SOME FAILED')
sys.exit(0 if ok else 1)
