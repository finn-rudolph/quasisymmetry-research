"""M301 referee: the waveform chart depends on the choice of section, and only alpha(R)/rho is invariant.

Setting of reduction.md par. 5: coordinates (t, xi) with t the circle time from a transverse disc D and xi = z the
waveform chart on D, B = c(|xi|) d_t, R = nu^{-1} d_t - d_arg(xi), rho = det(X_t, X_x, X_y) (Euclidean volume density),
u = (2 Psi'/(c rho)) R, C = B.u = 2 Psi' X_t.(R X)/rho.

Changing the section by a Y-time tau(xi) gives the new chart t' = t - tau(xi), xi' = exp(i nu tau(xi)) xi, and the
new embedding X'(t', xi') = X(t' + tau(xi), xi).  (b = Phi(e^{i nu t} xi) keeps its form, |xi'| = |xi|.)

Checked here, for an arbitrary smooth embedding X (no field equations are used; the statements are coordinate algebra):
 (1) rho'(t', xi') = rho(t, xi) / (1 + nu tau_theta)          (the angular part of rho changes)
 (2) X'_t.(R' X') = X_t.(R X) / (1 + nu tau_theta)            (alpha(R) changes by the same factor)
 (3) hence X_t.(R X)/rho, i.e. C/(2 Psi'), is invariant;  u = (2Psi'/(c rho)) R is invariant.
 (4) a linear tau shifts the linear coefficient of rho arbitrarily (the "free delta_0" of order2.py is gauge-dependent).
Exact at sample points with rational data (sympy), plus the symbolic identity R' = R/(1 + nu tau_theta).
"""
import sympy as sp

ok = True
t, x, y, nu = sp.symbols('t x y nu', real=True)

# ---------- symbolic: R' = R / (1 + nu tau_theta) in polar form
r, th = sp.symbols('r theta', positive=True)
tau = sp.Function('tau')(r, th)
tp, rp, thp = sp.symbols('tp rp thp')
# old coords as functions of new: we verify on the pushforward of the old basis
# new coords: T = t - tau(r,th), RR = r, TH = th + nu tau(r,th)
Jac = sp.Matrix([[1, -sp.diff(tau, r), -sp.diff(tau, th)],
                 [0, 1, 0],
                 [0, nu*sp.diff(tau, r), 1 + nu*sp.diff(tau, th)]])   # d(T,RR,TH)/d(t,r,th)
R_old = sp.Matrix([1/nu, 0, -1])            # components in (t, r, th)
R_new_in_new = Jac*R_old                    # components of R in the new coordinates
Rprime_in_new = sp.Matrix([1/nu, 0, -1])                 # R' in its own coordinates
r1 = sp.simplify(R_new_in_new - (1 + nu*sp.diff(tau, th))*Rprime_in_new) == sp.zeros(3, 1)
r2 = sp.simplify(Jac.det() - (1 + nu*sp.diff(tau, th))) == 0
print("(sym) R = (1 + nu tau_th) R'  :", r1, "  det d(t',r',th')/d(t,r,th) = 1 + nu tau_th :", r2)
ok &= r1 and r2

# ---------- exact sample check with an arbitrary embedding
X = sp.Matrix([sp.cos(t)*(3 + x) + y**2*sp.sin(2*t)/5 + x*y/7,
               sp.sin(t)*(3 + x) + x**2*sp.cos(t)/3 - y*sp.sin(t)/4,
               y + x*sp.sin(t)/2 + x*y*sp.cos(3*t)/6])
tauf = sp.Rational(1, 3)*x - sp.Rational(2, 5)*y + x*y/4 + x**2/7       # arbitrary section change
nuv = sp.Integer(2)

def RX(Xv):
    # R = nu^{-1} d_t - d_theta, d_theta = x d_y - y d_x
    return Xv.diff(t)/nuv - (x*Xv.diff(y) - y*Xv.diff(x))

def rho_of(Xv):
    return sp.Matrix.hstack(Xv.diff(t), Xv.diff(x), Xv.diff(y)).det()

def inv_of(Xv):
    return (Xv.diff(t).dot(RX(Xv)))/rho_of(Xv)

# new embedding X'(t', x', y') with x'+iy' = e^{i nu tau(x,y)} (x+iy): we need the inverse map xi(xi').  Instead of
# inverting, compute everything in the old chart through the chain rule: for a function f on the new chart,
# d/dt' = d/dt, and the new frame vectors are expressed through the Jacobian.
tn = t - tauf
xn = sp.cos(nuv*tauf)*x - sp.sin(nuv*tauf)*y
yn = sp.sin(nuv*tauf)*x + sp.cos(nuv*tauf)*y
J = sp.Matrix([[sp.diff(q, v) for v in (t, x, y)] for q in (tn, xn, yn)])     # d(new)/d(old)
Jinv = J.inv()                                                                # d(old)/d(new)
DX = sp.Matrix.hstack(X.diff(t), X.diff(x), X.diff(y))                        # dX/d(old)
DXn = DX*Jinv                                                                  # dX/d(new): columns X_t', X_x', X_y'
Xt_n, Xx_n, Xy_n = DXn[:, 0], DXn[:, 1], DXn[:, 2]
rho_n = sp.Matrix.hstack(Xt_n, Xx_n, Xy_n).det()
RX_n = Xt_n/nuv - (xn*Xy_n - yn*Xx_n)
pts = [(sp.Rational(1, 3), sp.Rational(1, 5), sp.Rational(-1, 7)), (sp.Rational(2, 1), sp.Rational(-1, 4), sp.Rational(1, 6)),
       (sp.Rational(-1, 2), sp.Rational(1, 9), sp.Rational(1, 8))]
tau_th = (x*sp.diff(tauf, y) - y*sp.diff(tauf, x))
for p in pts:
    sub = {t: p[0], x: p[1], y: p[2]}
    ev = lambda e: sp.N(e.subs(sub), 60)
    fac = ev(1 + nuv*tau_th)
    rho_o = ev(rho_of(X)); rho_nn = ev(rho_n)
    a_o = ev(X.diff(t).dot(RX(X))); a_n = ev(Xt_n.dot(RX_n))
    c1 = abs(rho_nn - rho_o/fac) < 1e-50
    c2 = abs(a_n - a_o/fac) < 1e-50
    c3 = abs(a_n/rho_nn - a_o/rho_o) < 1e-50
    print(f"(pt {p}) rho' = rho/(1+nu tau_th): {c1}   alpha(R)' = alpha(R)/(1+nu tau_th): {c2}   "
          f"alpha(R)/rho invariant: {c3}   (rho={sp.N(rho_o, 8)}, rho'={sp.N(rho_nn, 8)}, factor={sp.N(fac, 8)})")
    ok &= bool(c1 and c2 and c3)

# ---------- (4) a linear gauge moves the linear part of rho: to first order rho'(xi') = rho(xi) - rho0 nu tau_theta
rho0 = sp.symbols('rho0', positive=True)
dr, di, gr, gi = sp.symbols('dr di gr gi', real=True)
tl = gr*x + gi*y                                           # tau = Re(conj(gamma) xi), gamma = gr + i gi
tl_th = x*sp.diff(tl, y) - y*sp.diff(tl, x)
lin_new = sp.expand(dr*x + di*y - rho0*nu*tl_th)           # linear part of rho' (xi' = xi + O(|xi|^2))
sol = sp.solve([sp.Poly(lin_new, x, y).coeff_monomial(x), sp.Poly(lin_new, x, y).coeff_monomial(y)], [gr, gi], dict=True)
print("(4) linear part of rho after tau = gr x + gi y:", sp.collect(lin_new, [x, y]), "  set to zero by", sol)
ok &= len(sol) == 1
print("ALL OK" if ok else "FAILURE")
raise SystemExit(0 if ok else 3)
