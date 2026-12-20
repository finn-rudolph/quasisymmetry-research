"""M301: second-order freedom of the (W*) system in rank two (reduction.md §5, system (I)-(III)).

Embedding X(t, xi) of circle coordinates (B = c(|xi|) d_t, waveform chart xi = z, b = Phi(e^{i nu t} xi)):
  (I)   X_t . X_t          = Phi^2 / c^2
  (II)  X_tt . d_xi X      = d_xi(Phi^2) / (2 c^2)        (force-free, normal components)
  (III) d_t det(X_t, X_x, X_y) = 0                         (divergence-free)
(E) <=> rho = det(...) radial in xi.  Lowest test: the degree-one part rho_1 (complex coefficient delta).

Expand X = gamma + (e xi + ec xic) + (f xi^2 + fc xic^2 + h xi xic), components in the Frenet frame of the axis
(arclength t).  Claim checked here: the binormal components f_B, h_B of the second-order term enter none of
(I) through degree 2 and (II) through degree 1, and enter the degree-one coefficient delta of det(X_t, d_xi X,
d_xic X) with coefficient -2 ec_N (f_B) resp. e_N (h_B).  Since ec_N = e^{-i nu t}/kappa != 0 at first order, the
constant delta_0 (that is, rho_1) is free at second order: (E) is not forced through second order.
"""
import sympy as sp

t = sp.symbols('t', real=True)
xi, xic = sp.symbols('xi xic')
kap = sp.Function('kappa')(t); tau = sp.Function('tau')(t)

def F(name):
    return sp.Function(name)(t)

e = [F('eT'), F('eN'), F('eB')]; ec = [F('ecT'), F('ecN'), F('ecB')]
f = [F('fT'), F('fN'), F('fB')]; fc = [F('fcT'), F('fcN'), F('fcB')]
h = [F('hT'), F('hN'), F('hB')]

def dt(v):
    vT, vN, vB = v
    return [sp.diff(vT, t) - kap*vN, sp.diff(vN, t) + kap*vT - tau*vB, sp.diff(vB, t) + tau*vN]

def add(*vs):
    return [sp.Add(*[v[i] for v in vs]) for i in range(3)]

def scal(a, v):
    return [a*v[i] for i in range(3)]

def dot(u, v):
    return sp.expand(sum(u[i]*v[i] for i in range(3)))

T = [sp.Integer(1), sp.Integer(0), sp.Integer(0)]
X1 = add(scal(xi, e), scal(xic, ec))
X2 = add(scal(xi**2, f), scal(xic**2, fc), scal(xi*xic, h))
Xt = add(T, dt(X1), dt(X2))
Xtt = add(dt(T), dt(dt(X1)), dt(dt(X2)))
Pxi = add(e, scal(2*xi, f), scal(xic, h))
Pxic = add(ec, scal(2*xic, fc), scal(xi, h))

def part(expr, deg):
    expr = sp.expand(expr)
    poly = sp.Poly(expr, xi, xic)
    return sp.Add(*[c*xi**a*xic**b for (a, b), c in poly.terms() if a + b == deg])

I = dot(Xt, Xt)
II = dot(Xtt, Pxi)
III = sp.expand(sp.Matrix([Xt, Pxi, Pxic]).det())

free = [f[2], fc[2], h[2]]
ok = True
for name, expr, degs in [("(I)", I, (0, 1, 2)), ("(II)", II, (0, 1)), ("(III)", III, (0,))]:
    for d in degs:
        p = part(expr, d)
        dep = [str(g) for g in free if p.has(g)]
        print(f"{name} degree {d}: depends on binormal second-order terms: {dep or 'none'}")
        ok &= not dep
p1 = part(III, 1)
delta = sp.expand(sp.Poly(p1, xi, xic).coeff_monomial(xi))
cfB = sp.simplify(sp.diff(delta, f[2])); chB = sp.simplify(sp.diff(delta, h[2]))
print("(III) degree 1, coefficient of xi: d/d f_B =", cfB, "  d/d h_B =", chB)
ok &= sp.simplify(cfB + 2*ec[1]) == 0 and sp.simplify(chB - e[1]) == 0
# also the xic coefficient is the conjugate structure: it involves fc_B with -2 e_N
deltac = sp.expand(sp.Poly(p1, xi, xic).coeff_monomial(xic))
print("(III) degree 1, coefficient of xic: d/d fc_B =", sp.simplify(sp.diff(deltac, fc[2])),
      "  d/d h_B =", sp.simplify(sp.diff(deltac, h[2])))
print("ALL OK" if ok else "FAILURE")
raise SystemExit(0 if ok else 3)
