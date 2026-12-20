"""M301 sanity checks (exact, sympy). Not evidence for the theorems; checks of the algebra used in
rank_one.md and reduction.md.

(a) Leading weighted model of rank one: b = 1 + Re(e^{int}(x + i rho y^J)), G = x^2 + rho^2 y^(2J).
    The horizontal Hamiltonian field ubar = G_y d_x - G_x d_y satisfies ubar(b)/b_t = ubar(phi),
    independent of t, equal to -2 J rho y^(J-1)/n.  Its sign pattern on a level decides the parity of J.
(b) Force-free axis Hessian: Hess(F/2) = A^2 + D_B A in the signed Frenet frame at a curvature zero,
    with normal block (-x, -y; lam0 - y, x).  Entries 22 and 12 must be x'+x^2-y^2 and -(y'+2xy),
    independent of lam0.
(c) Linear transport in rank one: v1' = a v1, v2' = (lam0 - 2 tau) v1 - a v2, and (v2/nu)' with
    nu' = -a nu equals (lam0 - 2 tau) v1/nu.
"""
import sympy as sp

ok = True

# (a)
t, x, y, rho = sp.symbols('t x y rho', real=True)
for n in (1, 2, 3):
    for J in (2, 3, 4, 5):
        b = 1 + sp.cos(n*t)*x - sp.sin(n*t)*rho*y**J      # Re(e^{int}(x + i rho y^J))
        G = x**2 + rho**2*y**(2*J)
        ub = lambda f: sp.diff(G, y)*sp.diff(f, x) - sp.diff(G, x)*sp.diff(f, y)
        ratio = sp.simplify(ub(b)/sp.diff(b, t))
        expect = -2*J*rho*y**(J-1)/n      # = ubar(phi), b = f(t + phi), phi = arg(x + i rho y^J)/n
        r1 = sp.simplify(ratio - expect) == 0
        phi = sp.atan2(rho*y**J, x)/n
        r2 = sp.simplify(ub(phi) - expect) == 0   # so u^t = -ubar(b)/b_t = -ubar(phi)
        print(f"(a) n={n} J={J}: ubar(b)/b_t = {ratio}  t-free={not ratio.has(t)}  "
              f"matches={r1}  equals ubar(phi)={r2}")
        ok &= (not ratio.has(t)) and r1 and r2

# (b)
L = sp.symbols('L', real=True)
lam0 = sp.symbols('lam0', real=True)
X = sp.Function('X')(L)      # x = beta'/beta
Y = sp.Function('Y')(L)      # y = tau
ks = sp.Function('k')(L)     # signed curvature
# frame (t, e1, e2): t' = ks e1, e1' = -ks t + tau e2, e2' = -tau e1 ; omega[k][i] = e_k . e_i'
omega = sp.Matrix([[0, -ks, 0],
                   [ks, 0, -Y],
                   [0, Y, 0]])
# A_ij = e_i . D_{e_j} B, unit axis strength, curl B = lam0 B on the axis, rank-one A12 = -tau
A = sp.Matrix([[0, ks, 0],
               [ks, -X, -Y],
               [0, lam0 - Y, X]])
DA = sp.zeros(3, 3)
for i in range(3):
    for j in range(3):
        DA[i, j] = sp.diff(A[i, j], L) - sum(omega[k, i]*A[k, j] for k in range(3)) \
                   - sum(omega[k, j]*A[i, k] for k in range(3))
H = (A*A + DA).subs(ks, 0)
H = H.subs(sp.Derivative(sp.Integer(0), L), 0)
h22 = sp.simplify(H[2, 2]); h12 = sp.simplify(H[1, 2]); h21 = sp.simplify(H[2, 1])
print("(b) Hess22 =", h22, "  Hess12 =", h12, "  Hess21 =", h21)
r = (sp.simplify(h22 - (sp.diff(X, L) + X**2 - Y**2)) == 0 and
     sp.simplify(h12 + sp.diff(Y, L) + 2*X*Y) == 0 and sp.simplify(h12 - h21) == 0 and
     not h22.has(lam0) and not h12.has(lam0))
print("(b) force-free axis tests equal the vacuum (56), lam0-free:", r)
ok &= r
# curl components e1, e2 of the axis data vanish: (curl)_e1 = A_{0,2} - A_{2,0}, (curl)_e2 = A_{1,0} - A_{0,1}
r = sp.simplify(A[0, 2] - A[2, 0]) == 0 and sp.simplify(A[1, 0] - A[0, 1]) == 0 and \
    sp.simplify(A[2, 1] - A[1, 2] - lam0) == 0 and sp.simplify(A.trace()) == 0
print("(b) div = 0 and curl = lam0 t on the axis:", r)
ok &= r

# (c)
a = sp.Function('a')(L); tau = sp.Function('tau')(L)
v1 = sp.Function('v1')(L); v2 = sp.Function('v2')(L); nu = sp.Function('nu')(L)
v = sp.Matrix([0, v1, v2])    # transported vector with zero tangential part at the instant
# D_t v = A v in components (normal part), with A12 = -tau (rank one), A11 = a
An = sp.Matrix([[a, -tau], [lam0 - tau, -a]])
lhs = sp.Matrix([sp.diff(v1, L) - tau*v2, sp.diff(v2, L) + tau*v1])   # frame rotation e2' = -tau e1
rhs = An*sp.Matrix([v1, v2])
sol = sp.solve(list(lhs - rhs), [sp.diff(v1, L), sp.diff(v2, L)], dict=True)[0]
r1 = sp.simplify(sol[sp.diff(v1, L)] - a*v1) == 0
r2 = sp.simplify(sol[sp.diff(v2, L)] - ((lam0 - 2*tau)*v1 - a*v2)) == 0
q = sp.diff(v2/nu, L).subs({sp.diff(v2, L): sol[sp.diff(v2, L)], sp.diff(nu, L): -a*nu})
r3 = sp.simplify(q - (lam0 - 2*tau)*v1/nu) == 0
print("(c) v1' = a v1:", r1, "  v2' = (lam0-2tau)v1 - a v2:", r2, "  (v2/nu)' = (lam0-2tau)v1/nu:", r3)
ok &= r1 and r2 and r3

print("ALL OK" if ok else "FAILURE")
raise SystemExit(0 if ok else 3)
