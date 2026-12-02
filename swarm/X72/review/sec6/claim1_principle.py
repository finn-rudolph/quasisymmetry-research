"""Claim 1 of the X72 Section 6 review: the Fourier-power principle (11) and the role of the magnetic-time angle.

Part A (exact, sympy): the algebra of (11).  In coordinates (l1, l2, zeta), B = omega d_zeta, u = u^a d_a + u^z d_zeta.
  [u, omega d_zeta] = omega [u, d_zeta] + u(omega) d_zeta and [u, d_zeta] = -(d_zeta u^i) d_i.
  If omega is constant along each line, the zeta-component equation reads d_zeta u^z = D(omega)/omega, whose
  right side is zeta-independent; periodicity of u^z forces D(omega) = 0.  With d_zeta u^i = 0, uH = 0 gives
  D hat H_j + i j v hat H_j = 0 and D |hat H_j|^2 = 0 (checked below for a generic trigonometric polynomial).
Part B (exact closed form + mpmath at 30 significant digits): a counterexample showing that the angle must be the
  magnetic time up to a line-wise affine change.  Take labels (x, y), B = d_zeta, H = cos(zeta) (so u = d_y is an
  exact symmetry: D = d_y, v = 0).  Reparametrize each line by zeta = s + y sin(s) (|y| < 1, a diffeomorphism of
  the circle).  Then B = (1 + y cos s)^{-1} d_s is not of the form omega d_s, and the first Fourier coefficient of
  H in s is (1/2pi) int cos(s + y sin s) e^{-is} ds = (J_0(y) + J_2(y))/2 = J_1(y)/y, which depends on y:
  D |hat H_1|^2 != 0 although u is a genuine symmetry.
"""
import sys
import sympy as sp
import mpmath as mp

FAIL = []

# ---- Part A: D|hat H_j|^2 = 0 from D hat H_j = -i j v hat H_j, for a generic finite Fourier series
l1, l2, z = sp.symbols('l1 l2 zeta', real=True)
J = 3
Dl1, Dl2, vv = [sp.Function(n)(l1, l2) for n in ('D1', 'D2', 'v')]
# H = sum_j h_j(l) e^{i j zeta}, real: h_{-j} = conj(h_j); write h_j = p_j + i q_j
pj = [sp.Function(f'p{j}')(l1, l2) for j in range(J + 1)]
qj = [sp.Function(f'q{j}')(l1, l2) for j in range(J + 1)]
Hhat = {0: pj[0]}
for j in range(1, J + 1):
    Hhat[j] = pj[j] + sp.I * qj[j]
    Hhat[-j] = pj[j] - sp.I * qj[j]


def D(f):
    return Dl1 * sp.diff(f, l1) + Dl2 * sp.diff(f, l2)


# impose D hat H_j = -i j v hat H_j by solving for D p_j, D q_j:  D(p + i q) = -i j v (p + i q) = j v q - i j v p
ok = True
for j in range(1, J + 1):
    Dp = j * vv * qj[j]
    Dq = -j * vv * pj[j]
    # D |hat H_j|^2 = 2 p D p + 2 q D q
    val = sp.expand(2 * pj[j] * Dp + 2 * qj[j] * Dq)
    ok = ok and (val == 0)
print(f'[{"OK" if ok else "FAIL"}] A1 D hat H_j = -i j v hat H_j (v real) implies D |hat H_j|^2 = 0 for j = 1..{J}')
if not ok:
    FAIL.append('A1')

# the Lie-bracket step: [u, omega d_zeta] with omega = omega(l1, l2) and u^i arbitrary
om = sp.Function('omega')(l1, l2)
ua = [sp.Function(f'u{i}')(l1, l2, z) for i in range(3)]       # components on (l1, l2, zeta)
coords = (l1, l2, z)
Bv = [0, 0, om]


def bracket(X, Y):
    return [sp.expand(sum(X[j] * sp.diff(Y[i], coords[j]) - Y[j] * sp.diff(X[i], coords[j]) for j in range(3))) for i in range(3)]


br = bracket(ua, Bv)
print('   [u, omega d_zeta] components:', [sp.simplify(c) for c in br])
expected = [-om * sp.diff(ua[0], z), -om * sp.diff(ua[1], z), ua[0] * sp.diff(om, l1) + ua[1] * sp.diff(om, l2) - om * sp.diff(ua[2], z)]
ok = all(sp.simplify(br[i] - expected[i]) == 0 for i in range(3))
print(f'[{"OK" if ok else "FAIL"}] A2 [u, omega d_zeta] = -omega d_zeta(u^a) d_a + (D omega - omega d_zeta u^zeta) d_zeta')
if not ok:
    FAIL.append('A2')

# ---- Part B: the reparametrization counterexample
mp.mp.dps = 30
s, y = sp.symbols('s y', real=True)


def H1_numeric(yv):
    f = lambda sv: mp.cos(sv + yv * mp.sin(sv)) * mp.exp(-1j * sv)
    return mp.quad(f, [0, mp.pi / 2, mp.pi, 3 * mp.pi / 2, 2 * mp.pi]) / (2 * mp.pi)


print('   y      hat H_1 (quadrature, 30 digits)          J_1(y)/y (closed form)            |hat H_1|^2')
vals = []
for yv in [mp.mpf('0.1'), mp.mpf('0.3'), mp.mpf('0.5')]:
    h = H1_numeric(yv)
    cf = mp.besselj(1, yv) / yv
    vals.append(abs(h)**2)
    print(f'   {mp.nstr(yv, 3):5s}  {mp.nstr(h, 20):40s}  {mp.nstr(cf, 20):30s}  {mp.nstr(abs(h)**2, 15)}')
    if abs(h - cf) > mp.mpf('1e-25'):
        FAIL.append('B quadrature vs closed form')
if abs(vals[0] - vals[2]) < mp.mpf('1e-3'):
    FAIL.append('B power constant')
print(f'[{"OK" if not FAIL else "FAIL"}] B1 in a non-magnetic-time angle the power |hat H_1|^2 varies along the exact symmetry d_y'
      ' (variation ~ 1e-2 against quadrature error < 1e-25)')
# speed factor in the new angle depends on s: B = d_zeta = (dzeta/ds)^{-1} d_s
print('   B = (1 + y cos s)^{-1} d_s : omega depends on s, so the hypothesis B = omega(p) d_zeta fails, as it must')

print()
if FAIL:
    print('FAILED:', FAIL)
    sys.exit(1)
print('ALL CHECKS PASSED')
