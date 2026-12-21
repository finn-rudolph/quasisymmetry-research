"""M287: exact check (sympy) of the frame formulas behind G1, G2, G3 and the shear of proof.md.

Axisymmetric field in cylindrical coordinates (rho, phi, z), arbitrary smooth b, theta, A of (rho, z):
    T = cos(theta) e_rho + sin(theta) e_z,   E = e_phi,   N = T x E = -sin(theta) e_rho + cos(theta) e_z,
    R = rho e_phi,   B = b T + (A/rho^2) R            (34's `star` with b*pitch = A/rho^2, <B,R> = A).
34's conventions: k = <DT[T], N>, t = T(rho)/rho, n = N(rho)/rho, g = T(b)/b, eta = A^2/(b^2 rho^2).

 (F1) (curl B x B) . T = -(A/rho^2) T(A)                       [G1: T p = 0 when T A = 0]
 (F2) (curl B x B) . N = b (k b - N b) - (A/rho^2) N(A)        [G2, first form, divided by ell]
 (F3) (curl B x B) . N + (1/2) N(Lam) = b^2 (k - eta n),  Lam = |B|^2 = b^2 (1 + eta)   [G2, second form]
 (F4) T(Lam) = 2 b^2 (g - eta t) + 2 (A/rho^2) T(A)            [G3 when T A = 0: 2 b^2 H = rho T(Lam), H = rho (g - eta t)]
 (F5) with q = -g - t and g = eta t:  (1+eta)(q - t) + eta q = -2 (1+eta)^2 t     [shear on an isodynamic join]
 (F6) meridian identities used for Lemma 3 at zero pairing (proof.md section 5):
      T(T rho) = -k T(z),  T(T z) = k T(rho),  N(rho) = -T(z);
      if k = c0 rho and T z = (c0/2)(rho^2 - rb^2) then w = T rho + c0 rb z has T w = -(c0^2/2)(rho - rb)^2 (rho + rb).
Run: swarm/sw run M287 swarm/M287/lemma1_check.py
"""
import sympy as sp

rho, z = sp.symbols('rho z', positive=True)
b = sp.Function('b')(rho, z)
th = sp.Function('theta')(rho, z)
A = sp.Function('A')(rho, z)

c, s = sp.cos(th), sp.sin(th)
# components in the orthonormal basis (e_rho, e_phi, e_z)
T = sp.Matrix([c, 0, s])
N = sp.Matrix([-s, 0, c])
E = sp.Matrix([0, 1, 0])
assert sp.simplify(T.cross(E) - N) == sp.zeros(3, 1)
B = b*T + (A/rho)*E


def curl(F):  # axisymmetric (no phi dependence)
    Fr, Fp, Fz = F
    return sp.Matrix([-sp.diff(Fp, z), sp.diff(Fr, z) - sp.diff(Fz, rho), sp.diff(rho*Fp, rho)/rho])


def along(V, u):  # derivative of an axisymmetric scalar along a meridional vector V
    return V[0]*sp.diff(u, rho) + V[2]*sp.diff(u, z)


force = curl(B).cross(B)
k = along(T, th)          # DT[T] = T(theta) N, so k = <DT[T], N> = T(theta)
t = along(T, rho)/rho
n = along(N, rho)/rho
g = along(T, b)/b
eta = A**2/(b**2*rho**2)
Lam = sp.simplify(B.dot(B))

ok = True


def report(name, expr):
    global ok
    good = sp.simplify(expr) == 0
    ok &= good
    print(f'{name}: {"PASS" if good else "FAIL"}')


report('(F0) |B|^2 = b^2 (1 + eta)', Lam - b**2*(1 + eta))
report('(F1) force.T = -(A/rho^2) T(A)', force.dot(T) + (A/rho**2)*along(T, A))
report('(F2) force.N = b (k b - N b) - (A/rho^2) N(A)', force.dot(N) - (b*(k*b - along(N, b)) - (A/rho**2)*along(N, A)))
report('(F3) force.N + N(Lam)/2 = b^2 (k - eta n)', force.dot(N) + along(N, Lam)/2 - b**2*(k - eta*n))
report('(F4) T(Lam) = 2 b^2 (g - eta t) + 2 (A/rho^2) T(A)', along(T, Lam) - (2*b**2*(g - eta*t) + 2*(A/rho**2)*along(T, A)))

e, tt = sp.symbols('eta_ t_')
gg = e*tt
qq = -gg - tt
report('(F5) shear bracket on an isodynamic join = -2 (1+eta)^2 t', (1 + e)*(qq - tt) + e*qq + 2*(1 + e)**2*tt)

# (F6) Lemma 3 identities
rp, zp = along(T, rho), along(T, z)          # T rho = cos(theta), T z = sin(theta)
report('(F6a) T(T rho) = -k T(z)', along(T, rp) + k*zp)
report('(F6b) T(T z) = k T(rho)', along(T, zp) - k*rp)
report('(F6c) N(rho) = -T(z)', along(N, rho) + zp)
c0, rb, R_, zp_ = sp.symbols('c0 rb R_ zp_')
# with k = c0 R_ and T z = zp_:  T w = T(T rho) + c0 rb T z = -c0 R_ zp_ + c0 rb zp_
Tw = (-c0*R_*zp_ + c0*rb*zp_).subs(zp_, c0/2*(R_**2 - rb**2))
report('(F6d) T w = -(c0^2/2)(rho - rb)^2 (rho + rb)', Tw + c0**2/2*(R_ - rb)**2*(R_ + rb))

# negative control: the zero-pairing form of (F2) must fail for A != 0
bad = sp.simplify(force.dot(N) - b*(k*b - along(N, b))) == 0
print(f'(control) force.N = b (k b - N b) without the A term: {"holds (unexpected)" if bad else "fails, as it should"}')
ok &= not bad
print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
