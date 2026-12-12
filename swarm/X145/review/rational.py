"""Local algebra for rational.md. Conjugate variables are independent symbols."""
import sympy as s


def zero(expr):
    if s.cancel(expr) != 0:
        raise AssertionError(s.factor(expr))


h, hb, hp, hbp, g, gb, gp, gbp, xi = s.symbols("h hb hp hbp g gb gp gbp xi")
I = s.I
L = 1+h*hb
N = s.Matrix([1-h*h, I*(1+h*h), 2*h])
Nb = s.Matrix([1-hb*hb, -I*(1+hb*hb), 2*hb])
n = s.Matrix([h+hb, (h-hb)/I, h*hb-1])/L
X0 = (g*Nb + gb*N)/(2*L**2)
zero(n.dot(n)-1)
zero(n.dot(N))
zero(N.dot(X0)-g)
zero(n.dot(X0))
zero(N.diff(h).dot(X0+xi*n)-(2*hb*g/L-2*xi))
kappa_t = -I*X0.dot(n.diff(h)*hp-n.diff(hb)*hbp)
zero(kappa_t - I*(g*hbp-gb*hp)/L**2)
print("Root, foot, drift and derivative of N checked")

E = gp/hp-2*hb*g/L
Eb = gbp/hbp-2*h*gb/L
E_wbar = E.diff(hb)*hbp
Eb_w = Eb.diff(h)*hp
zero((E_wbar-Eb_w)/(2*I)-kappa_t)
B, C = (E+Eb)/4, (E-Eb)/(4*I)
zero(4*hp*hbp*((xi+B)**2+C**2)
     - (gp-hp*N.diff(h).dot(X0+xi*n))*(gbp-hbp*Nb.diff(hb).dot(X0+xi*n)))
print("H factorization and kappa_t = Im E_wbar, hence B_t = -C_u")

# Model non-radial rational normal h=1+z. The pole inside the unit
# circle varies in modulus. Verify the cleared spherical factor.
r, y = s.symbols("r y")
R = 1+(1+r*y)*(1+r/y)
zero(y*R-(r*y**2+(2+r**2)*y+r))
zero((2+r**2)**2-4*r**2-(4+r**4))
print("Example denominator and discriminant checked")
print("PASS")
