"""(copied setup of M301 order2.py) M301: second-order freedom of the (W*) system in rank two (reduction.md §5, system (I)-(III)).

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


# ---- referee addition: the gauge-invariant (E) quantity C/(2 Psi') = X_t.(R X)/rho, R = nu^{-1} d_t - d_theta,
# d_theta = i (xi d_xi - xic d_xic).  (E) <=> it is radial; its linear part Q1 is the first test.
nu = sp.symbols('nu', positive=True)
Xxi = Pxi; Xxic = Pxic
Xth = [sp.I*(xi*Xxi[k] - xic*Xxic[k]) for k in range(3)]
RX = [Xt[k]/nu - Xth[k] for k in range(3)]
A = dot(Xt, RX)
ok = True
A0 = sp.simplify(part(A, 0)); A1 = part(A, 1)
allsecond = f + fc + h
dep = [str(g) for g in allsecond if A1.has(g)]
print("X_t.(R X): degree 0 =", A0, "; degree 1 depends on second-order coefficients:", dep or "none")
ok &= (not dep) and sp.simplify(A0 - 1/nu) == 0
rho0 = part(III, 0); rho1 = part(III, 1)
Q1 = sp.expand(A1/rho0 - A0*rho1/rho0**2)
cB = sp.simplify(sp.diff(sp.Poly(Q1, xi, xic).coeff_monomial(xi), f[2]))
print("d Q1[xi] / d f_B =", cB, " (nonzero: ecN != 0 at first order)")
ok &= sp.simplify(cB - 2*ec[1]/(nu*rho0**2)) == 0   # = -A0 * (d rho1/d f_B = -2 ecN) / rho0^2
print("So at fixed first-order data the linear part of C moves with f_B, h_B, which enter no other equation of order <= 2"
      " (order2.py): (E) is not forced through second order, now for the gauge-invariant quantity.")
print("ALL OK" if ok else "FAILURE")
raise SystemExit(0 if ok else 3)
