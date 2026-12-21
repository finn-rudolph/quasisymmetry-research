"""M287 referee: independent check of the frame formulas of proof.md G1-G3 (lane: lemma1_check.py F1-F4).

Independent of the lane's script: Cartesian coordinates (x, y, z), the field written through a flux
function, B = (e_phi x grad psi)/rho + (A/rho) e_phi with psi(rho, z), A(rho, z) explicit random
polynomials (not an equilibrium; the identities are kinematic).  Frame: N = grad psi/|grad psi|,
T = e_phi x N, b = |grad psi|/rho, k = <DT[T], N>, t = T(rho)/rho, n = N(rho)/rho, g = T(b)/b,
eta = A^2/(b^2 rho^2), Lam = |B|^2, force = curl B x B.  Exact evaluation at rational points y = 0.
  G1/F1: force.T = -(A/rho^2) T(A)
  G2/F2: force.N = b (k b - N b) - (A/rho^2) N(A)
  G2/F3: force.N + N(Lam)/2 = b^2 (k - eta n)
  G3/F4: T(Lam) = 2 b^2 (g - eta t) + 2 (A/rho^2) T(A)
  control: F2 without the A term must fail.
Run: SW_CORES=10-11 swarm/sw run M287 swarm/M287/review/frame_cartesian.py
"""
import random, sys
import sympy as sp

x, y, z = sp.symbols('x y z', real=True)
rho = sp.sqrt(x**2 + y**2)
X = sp.Matrix([x, y, z])

def grad(f): return sp.Matrix([sp.diff(f, v) for v in (x, y, z)])
def curl(F): return sp.Matrix([sp.diff(F[2], y) - sp.diff(F[1], z),
                               sp.diff(F[0], z) - sp.diff(F[2], x),
                               sp.diff(F[1], x) - sp.diff(F[0], y)])
def along(V, f): return (V.T * grad(f))[0]
def dvec(V, W): return sp.Matrix([along(V, W[i]) for i in range(3)])

ok = True
for seed in (1, 2, 3):
    rng = random.Random(seed)
    P, Zs = sp.symbols('P Zs')
    def rpoly(deg):
        return sum(sp.Rational(rng.randint(-5, 5), rng.randint(1, 4)) * P**i * Zs**k
                   for i in range(deg+1) for k in range(deg+1-i))
    psi0, A0 = rpoly(3) + P**2, rpoly(2) + 2
    psi = psi0.subs({P: rho, Zs: z}); A = A0.subs({P: rho, Zs: z})
    ephi = sp.Matrix([-y, x, 0]) / rho
    gp = grad(psi)
    B = ephi.cross(gp) / rho + (A / rho) * ephi
    force = curl(B).cross(B)
    gn = sp.sqrt((gp.T * gp)[0])
    N = gp / gn
    T = ephi.cross(N)
    b = gn / rho
    k = (dvec(T, T).T * N)[0]
    t = along(T, rho) / rho
    n = along(N, rho) / rho
    g = along(T, b) / b
    eta = A**2 / (b**2 * rho**2)
    Lam = (B.T * B)[0]
    exprs = {
        'F1 force.T + (A/rho^2) T(A)': (force.T * T)[0] + A / rho**2 * along(T, A),
        'F2 force.N - b(kb - Nb) + (A/rho^2) N(A)': (force.T * N)[0] - (b*(k*b - along(N, b)) - A/rho**2*along(N, A)),
        'F3 force.N + N(Lam)/2 - b^2(k - eta n)': (force.T * N)[0] + along(N, Lam)/2 - b**2*(k - eta*n),
        'F4 T(Lam) - 2b^2(g - eta t) - 2(A/rho^2)T(A)': along(T, Lam) - 2*b**2*(g - eta*t) - 2*A/rho**2*along(T, A),
        'control: force.N - b(kb - Nb)': (force.T * N)[0] - b*(k*b - along(N, b)),
    }
    for pt in [(sp.Rational(3, 2), 0, sp.Rational(1, 3)), (sp.Rational(7, 5), 0, sp.Rational(-2, 7))]:
        sub = {x: pt[0], y: pt[1], z: pt[2]}
        for name, e in exprs.items():
            v = sp.nsimplify(sp.simplify(e.subs(sub)))
            zero = (v == 0)
            want_zero = not name.startswith('control')
            good = zero == want_zero
            ok &= good
            print(f'seed {seed} point {pt}: {name} = {"0" if zero else sp.N(v, 8)}: {"PASS" if good else "FAIL"}')
print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
sys.exit(0 if ok else 1)
