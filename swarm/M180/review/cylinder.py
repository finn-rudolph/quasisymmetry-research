"""Independent linearization via acceleration and total pressure. No lane imports."""
import sympy as s

r, m, k, beta, d = s.symbols("r m k beta d", real=True, nonzero=True)
T, Z, xi, u = [s.Function(v)(r) for v in ("T", "Z", "xi", "u")]
I = s.I


def dr(x):
    return s.diff(x, r)


def check(x):
    assert s.cancel(x) == 0, s.factor(x)


def rows(T, Z, k, u, b, c, P):
    # (B.nabla)deltaB + (deltaB.nabla)B = grad P, P=delta(p+|B|^2/2).
    F = m*T/r + k*Z
    return (dr(r*u)/r + I*(m*b/r + k*c),
            I*F*b + (dr(T)+T/r)*u - I*m*P/r,
            I*F*c + dr(Z)*u - I*k*P,
            I*F*u - 2*T*b/r - dr(P))


def coefficients(T, Z, m, k):
    F = m*T/r+k*Z
    L = (m/r)**2+k**2
    pp = -T*(dr(T)+T/r)-Z*dr(Z)
    f = r*F**2/L
    g = 2*k**2*pp/L + (r-1/(L*r))*F**2 + 2*k**2*(k*Z-m*T/r)*F/(r*L**2)
    return f, g, pp


F, L = m*T/r+k*Z, (m/r)**2+k**2
D = ((m*T/r-k*Z)*xi/r-F*dr(xi))/L
b, c, P = m*D/r-(dr(T)+T/r)*xi, k*D-dr(Z)*xi, F*D
f, g, pp = coefficients(T, Z, m, k)
div, az, ax, radial = rows(T, Z, k, I*F*xi, b, c, P)
for eq in (div, az, ax, P-T*b-Z*c+pp*xi, r*radial-dr(f*dr(xi))+g*xi):
    check(eq)
print("General profiles: acceleration and divergence give all rows and the stated f,g.")

Z0 = 1/(1+beta**2*r**2)
T0 = beta*r*Z0
P0 = 2*beta*r*Z0**2*u/(I*m)
b0 = -dr(P0)/(2*beta*Z0)
c0 = (m*b0-I*dr(r*u))/(m*beta*r)
for eq in rows(T0, Z0, -m*beta, u, b0, c0, P0):
    check(eq)
print("Gold-Hoyle with arbitrary radial amplitude: delta p =", s.factor(P0-T0*b0-Z0*c0))

a = s.symbols("a", positive=True)
K = 1+a**2*r**2
_, g1, pp1 = coefficients(r*(d+a)*Z, Z, 1, -a)
check(g1 - 2*a**2*r**2*pp1/K - a**2*r**3*Z**2*d*((a**2*r**2-1)*d-4*a)/K**2)
print("m=1, k=-a, d=mu-a: reduced g identity verified.")
tail = s.exp(-s.Rational(625, 36))
print("At r=1 in flat_match.py the force-free detuning is P*exp(-625/36), about",
      s.N(-s.Rational("14.828180753081")*tail, 12))
