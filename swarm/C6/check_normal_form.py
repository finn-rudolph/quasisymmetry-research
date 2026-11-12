"""Check of the C6 normal form on explicit equilibria, 50-digit arithmetic (mpmath via lambdify+cse).
  A. Solov'ev (axisymmetric, F'(psi) != 0)      B. helical family of src/helical.py
Coordinate-free statements checked (equivalent to the metric normal form, see normal_form.md):
  (0) div B = 0, J x B = grad p
  (1) u := (C B + grad p x B)/B^2 satisfies  J = -u - D B   (one-system form)
  (2) div u = 0, [u,B] = 0, u.grad(B^2) = 0
  (3) L_u B^flat = (C'(p) - D) dp     <=>  W_s = C' - D,  d_s g_tt = 0, d_s g_st = 0
  (4) L_B B^flat = d(p + B^2)         <=>  W_t = b_p + 1
"""
import sympy as sp, mpmath as mp, time
mp.mp.dps = 50
x, y, z = sp.symbols('x y z', real=True)
X = sp.Matrix([x, y, z])

def grad(f): return sp.Matrix([sp.diff(f, v) for v in X])
def div(V): return sum(sp.diff(V[i], X[i]) for i in range(3))
def curl(V):
    return sp.Matrix([sp.diff(V[2], y) - sp.diff(V[1], z),
                      sp.diff(V[0], z) - sp.diff(V[2], x),
                      sp.diff(V[1], x) - sp.diff(V[0], y)])
def jac(V): return V.jacobian(X)
def lie_bracket(U, V): return jac(V) * U - jac(U) * V
def lie_flat(U, V): return jac(V) * U + jac(U).T * V     # L_U V^flat, Cartesian components

def check(name, B, p, C, dCdp, D, pts):
    t0 = time.time()
    J = curl(B); B2 = (B.T * B)[0]; gp = grad(p)
    u = (C * B + gp.cross(B)) / B2
    res = {
        'div B': sp.Matrix([div(B)]),
        'J x B - grad p': J.cross(B) - gp,
        'J + u + D B': J + u + D * B,
        'div u': sp.Matrix([div(u)]),
        '[u,B]': lie_bracket(u, B),
        'u.grad B^2': sp.Matrix([(u.T * grad(B2))[0]]),
        "L_u Bflat - (C'-D)dp": lie_flat(u, B) - (dCdp - D) * gp,
        'L_B Bflat - d(p+B^2)': lie_flat(B, B) - grad(p + B2),
    }
    print(name)
    for k, v in res.items():
        f = sp.lambdify((x, y, z), list(v), 'mpmath', cse=True)
        worst = max(abs(e) for pt in pts for e in f(*[mp.mpf(q[0]) / q[1] for q in pt]))
        print(f'   {k:24s}: max |residual| at {len(pts)} points = {mp.nstr(worst, 3)}')
    print(f'   ({time.time()-t0:.0f} s)')

pts = [((7, 5), (3, 10), (1, 4)), ((-4, 5), (9, 10), (-1, 3)), ((1, 2), (-11, 10), (2, 7))]

# --- A. Solov'ev: psi = a R^4/8 + b Z^2/2 + c (R^2 Z^2 - R^4/4), B = grad psi x grad phi + F grad phi
a, b, c, F0 = sp.Rational(3, 2), sp.Rational(2, 3), sp.Rational(1, 5), sp.Integer(3)
R2 = x**2 + y**2
psi = a * R2**2 / 8 + b * z**2 / 2 + c * (R2 * z**2 - R2**2 / 4)
gphi = sp.Matrix([-y, x, 0]) / R2
F = sp.sqrt(F0**2 - 2 * b * psi)            # F F' = -b
B = grad(psi).cross(gphi) + F * gphi
p = -a * psi                                 # p' = -a   (GS: Delta* psi = -R^2 p' - F F')
C = a * F                                    # C = -p'(psi) F
Fp = -b / F                                  # F'(psi)
check("A. Solov'ev: C = -p'F, D = -F'(psi), dC/dp = -F'(psi)  (=> C' = D, W_s = 0)", B, p, C, -Fp, -Fp, pts)

# --- B. helical
k, Ch, P1, dl, m = sp.Rational(1, 2), sp.Rational(3, 4), sp.Rational(-2, 3), sp.Rational(1, 10), 2
r = sp.sqrt(R2); xi = sp.atan2(y, x) - k * z
rr = sp.Symbol('rr', positive=True)
Ipr = (sp.besseli(m - 1, m * k * rr) + sp.besseli(m + 1, m * k * rr)) / 2    # I_m'(w) at w = m k r
psi_h = -(Ch * k / 2 + P1 / 4) * R2 - P1 * k**2 / 8 * R2**2 + dl * r * Ipr.subs(rr, r) * sp.cos(m * xi)
uh = sp.Matrix([-k * y, k * x, 1])
Bh = (uh.cross(grad(psi_h)) + Ch * uh) / (1 + k**2 * R2)
ph = P1 * psi_h
# C from u || u_h:  C = P1*C_h, u = P1*u_h.  D fitted at one point, then tested at the others.
Jh = curl(Bh); B2h = (Bh.T * Bh)[0]
u_fit = (P1 * Ch * Bh + grad(ph).cross(Bh)) / B2h
fD = sp.lambdify((x, y, z), [-(Jh + u_fit)[0], Bh[0], (u_fit - P1 * uh)[0], (u_fit - P1 * uh)[2]], 'mpmath', cse=True)
v = fD(mp.mpf(3) / 5, mp.mpf(2) / 7, mp.mpf(1) / 3)
print('helical: fitted D =', mp.nstr(v[0] / v[1], 30), ' | u - P1*u_h =', mp.nstr(abs(v[2]) + abs(v[3]), 3))
Dfit = sp.nsimplify(sp.Float(str(v[0] / v[1]), 40), rational=True, tolerance=sp.Rational(1, 10**25))
check(f"B. helical: C = P1*C_h (const, so C' = 0), D = {Dfit}", Bh, ph, P1 * Ch, 0, Dfit, pts)
