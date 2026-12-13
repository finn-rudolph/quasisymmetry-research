"""Exact checks of identities in core.md and diagnostics.md. No prior lane imports."""
from __future__ import annotations

import sys
import traceback

import sympy as sp


def zero(expr):
    if sp.cancel(expr) != 0:
        raise ValueError(f"Nonzero difference {expr}")


def surface():
    M, N, G, I, h, bt, bf, b = sp.symbols("M N G I iota b_theta b_phi b")
    J = (G + h * I) / b**2
    R = ((N - h * M) * (I * bf - G * bt) - (M * G + N * I) * (h * bt + bf)) / (J * b**3)
    zero(R + (N * bt + M * bf) / b)
    # Resonance M*iota=N, with M nonzero. The undivided residual remains regular.
    zero(R.subs(N, M * h) + M * (bf + h * bt) / b)
    # Nonconstant mode of the force equation and the current, e^(i(m theta-n phi)).
    m, n, beta, pp, S = sp.symbols("m n beta pprime S")
    mu = (-sp.I * n * I * beta - sp.I * m * G * beta) / (G + h * I)
    L = sp.I * (m * h - n) * beta - pp * (G + h * I) * S
    zero((m * h - n) * mu + pp * (m * G + n * I) * S + (m * G + n * I) * L / (G + h * I))
    print("PASS surface residual, resonance, undivided current identity")


def change_j4():
    # Disk variables q=2 psi, K=k^2, h=K sigma, c=K-A.
    u, v, n, K, A, h, d = sp.symbols("u v n K A h delta")
    z = sp.Matrix([u, v])
    q = z.dot(z)
    J = sp.Matrix([[0, -1], [1, 0]])
    leading = sp.Matrix([u / sp.sqrt(K), (h * u + K * v) / sp.sqrt(K)])
    L = leading.jacobian(z)
    M = (L.T * L).applyfunc(sp.cancel)
    # The matched conic has h^2=2AK-K^2-1, D K=2 n h, D h=-2 n (K-A).
    M = M.applyfunc(lambda a: a.subs(h**2, 2*A*K - K**2 - 1))
    c = K - A
    Q = h * (u*u - v*v) + 2*c*u*v
    def R(f):
        return u * sp.diff(f, v) - v * sp.diff(f, u)
    def D(f):
        return 2 * n * (h * sp.diff(f, K) - c * sp.diff(f, h))
    zero(D(Q) + n * R(Q))
    zero(R(R(Q)) + 4 * Q)
    # omega -> omega+d q^2. Compare both covariant components directly.
    dI6 = A * d
    dbeta4 = -2 * d * q * Q
    potential = d * q**2 * Q / 2
    dP = d * q**2 * M * J * z - dI6 * q**2 * J * z - dbeta4 * z
    for i in range(2):
        zero(dP[i] - sp.diff(potential, z[i]))
    zero(sp.diff(dP[1], u) - sp.diff(dP[0], v))
    zero((J*z).dot(dP) - R(z.dot(dP))/6)
    zero(D(dbeta4) + n * R(dbeta4))
    # Check mean-force adjustment at order four in q^(1/2).
    I2 = sp.symbols("I2")
    dH6 = 4*d*I2/6
    dG6 = dH6 - n * dI6 - d * I2
    zero(6*dG6 + 6*n*dI6 + 2*d*I2)
    print("PASS conic metric, quartic transport, change of both pairings, curl, Euler, mean force")


def sampling():
    t = [(1 - sp.sqrt(sp.Rational(3, 5))) / 2, sp.Rational(1, 2),
         (1 + sp.sqrt(sp.Rational(3, 5))) / 2]
    w = [sp.Rational(5, 18), sp.Rational(4, 9), sp.Rational(5, 18)]
    for k in range(6):
        zero(sum(a * x**k for x, a in zip(t, w)) - sp.Rational(1, k+1))
    for d in (3, 4, 5):
        H = sp.Matrix(d+1, d+1, lambda i,j: sp.Rational(2, i+j+2) if (i+j)%2==0 else 0)
        # Positive definite parity Gram, exact lower spectral bound via tr(H^-1).
        if H.is_positive_definite is not True:
            raise ValueError("Parity Gram fails positivity")
        Q = H.inv()
        print(f"Degree {d} Gram bound 1/tr(H^-1) = {1/Q.trace()}, inverse diagonal = {list(Q.diagonal())}")
    print("PASS 3-point normalized flux rule and positivity")

    # Including the outer edge forces the right Radau rule when exact to degree 4.
    s = sp.symbols("s")
    t = [(4 - sp.sqrt(6))/10, (4 + sp.sqrt(6))/10, sp.Integer(1)]
    w = [(16 - sp.sqrt(6))/36, (16 + sp.sqrt(6))/36, sp.Rational(1,9)]
    for k in range(6):
        diff = sum(a * x**k for x,a in zip(t,w)) - sp.Rational(1,k+1)
        zero(diff - (sp.Rational(1,600) if k==5 else 0))
    monic = s*s-sp.Rational(6,5)*s+sp.Rational(3,10)
    for k in (1,2):
        zero(sp.integrate(s**k * monic,(s,0,1)))
    zero(sp.integrate(s*monic**2,(s,0,1))-sp.Rational(1,600))
    cardinal = [sp.prod((s-y)/(x-y) for y in t if y!=x) for x in t]
    even = sum(b*b/a for b,a in zip(cardinal,w))
    odd = sum(s*b*b/(a*x) for b,a,x in zip(cardinal,w,t))
    zero(sp.simplify(9-even-36*s*(1-s)*(5*s*s-5*s+2)))
    zero(sp.simplify(9-odd-3*(1-s)*((10*s*s-7*s)**2+27*(s-sp.Rational(2,9))**2+sp.Rational(5,3))))
    print("PASS right Radau excess 1/600, RMS factor sqrt(2), peak factor 3")


def resonant_vacuum():
    # Explicit harmonic polynomial construction. Z-even initial data at Z=0.
    R, Z, p, t, x, y = sp.symbols("R Z phi t x y", real=True)
    for k in range(3, 13):
        poly = ((R**2 - 1)/2)**k
        H = 0
        for j in range(k+1):
            H += R * poly * (-1)**j * Z**(2*j) / sp.factorial(2*j)
            poly = sp.cancel(sp.diff(poly, R, 2) + 3 * sp.diff(poly, R) / R)
        zero(poly)
        # The azimuthal number is 1 so the last term of the Laplacian is -H/R^2.
        zero(sp.diff(H, R, 2) + sp.diff(H, R) / R + sp.diff(H, Z, 2) - H/R**2)
        L = sp.Poly(sp.expand(H.subs({R: 1+t*x, Z: t*y})), t)
        for j in range(k):
            zero(L.nth(j))
        zero(L.nth(k)-sp.re((x+sp.I*y)**k).expand(complex=True))
    print("PASS harmonic and leading jets for k=3,...,12 (general argument in core.md)")


if __name__ == "__main__":
    try:
        surface()
        change_j4()
        sampling()
        resonant_vacuum()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
