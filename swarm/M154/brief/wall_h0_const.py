"""M154 first test, step 4: h_F = 0 wall, constant amplitude b (E b = 0, so p = l/2) and the exceptional amplitudes.
(a) l varying: 2V - U, N, J must vanish identically in l at the constant b: gcd over Q[b] of all l-coefficients.
(b) l constant: fixed points of the scaled field on p = l/2: U + l = V + l/2 = N = J = 0.
(c) b = 1, 4 (the determinant -B(B-1)(B-4) vanishes): X83's wall_exceptional.py at h_F = 0 (dX = -X^2).
"""
from pathlib import Path
import sympy as sp

b, l, p = sp.symbols('b l p')
rows = {}
for ln in Path('swarm/M154/brief/wall_h0_polys.txt').read_text().splitlines():
    k, n, d = ln.split('|')
    rows[k] = sp.sympify(n)/sp.sympify(d)
U = sp.cancel(rows['El'] - l); V = sp.cancel(rows['Ep'] - p)
on = {p: l/2}
def numer(g): return sp.expand(sp.fraction(sp.cancel(g))[0])
T = numer((2*V - U).subs(on)); Nn = numer(rows['N'].subs(on)); Jn = numer(rows['J'].subs(on))
cs = []
for g in (T, Nn, Jn):
    cs += sp.Poly(g, l).all_coeffs()
gc = sp.factor(sp.gcd_list([sp.expand(c) for c in cs]))
print('(a) l varying, constant b: gcd over Q[b] of all l-coefficients of 2V-U, N, J on p = l/2:', gc)
# (b) fixed points
eqs = [numer((U + l).subs(on)), numer((V + l/2).subs(on)), Nn, Jn]
G = sp.groebner(eqs + [sp.Symbol('z')*b*(b-1)*(b-4) - 1], sp.Symbol('z'), b, l, order='lex')
print('(b) fixed points on p = l/2 off the guard: Groebner basis', [sp.factor(g) for g in G.exprs if not g.has(sp.Symbol('z'))][:6])

# (c) exceptional amplitudes, as X83 wall_exceptional.py, at h_F = 0
X, B, L, P, u, v, du, dv = sp.symbols("X B L P u v du dv")
prof = sp.symbols("hFF omF omG hFFF lFF lFG lGG hFFFF mFFF mFFG mFGG mGGG")
faces = {key: sp.sympify(expr) for key, expr in (ln.split('|') for ln in Path('swarm/M154/brief/faces_h0.txt').read_text().splitlines())}
dst = -X**2
def work(bb):
    rws = {key: sp.expand(f.xreplace({B: sp.Integer(bb), P: L/2, v: u/2, dv: du/2})) for key, f in faces.items()}
    w = rws["L4_W11"]
    pivot = w.coeff(u)
    assert pivot.is_Rational and pivot != 0
    Uu = sp.cancel(-w.subs(u, 0)/pivot)
    def D(f): return sp.expand(dst*sp.diff(f, X) + Uu*sp.diff(f, L))
    rws = {key: sp.expand(f.xreplace({u: Uu, du: D(Uu)})) for key, f in rws.items()}
    print('B', bb, 'W pivot', pivot, 'DL', sp.factor(Uu))
    c = sp.expand(rws['C3'].subs(dict.fromkeys(prof, 0)))
    def dx(f): return sp.cancel(D(f)/dst)
    eq = [rws['W30'], rws['W31'], rws['H33'], dx(dx(dx(c)))]
    pol = lambda f: sp.Poly(sp.fraction(sp.cancel(f))[0], L, domain=sp.QQ.frac_field(X))
    g = sp.gcd_list([pol(f).as_expr() for f in eq if sp.cancel(f) != 0], L, domain=sp.QQ.frac_field(X))
    for i in range(4):
        if pol(g).degree() <= 0: break
        g = pol(g).sqf_part().as_expr()
        g = sp.gcd(pol(g), pol(D(g))).monic().as_expr()
    print('  monic common invariant divisor in Q(X)[L]:', sp.factor(g), flush=True)
    if pol(g).degree() <= 0:
        return
    for fac, e in sp.factor_list(sp.Poly(g, L, domain=sp.QQ.frac_field(X)).as_expr(), L)[1]:
        sol = sp.solve(fac, L)
        for s0 in sol:
            Gs = []
            for k, f in rws.items():
                Gs += sp.Poly(sp.numer(sp.together(f.subs(L, s0))), X).all_coeffs()
            gb = sp.groebner(Gs, *prof, order='lex')
            print('  L =', s0, ': reduced profile ideal', list(gb), flush=True)
for bb in (1, 4):
    work(bb)
print('EXIT 0')
