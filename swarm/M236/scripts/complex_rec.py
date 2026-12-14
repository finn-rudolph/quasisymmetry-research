"""Check the coefficient recurrence of the planar label in the basis zeta^a zetabar^b
(zeta = x + i y) against a direct series solution of
(1+x)(Psi_xx + Psi_yy) - Psi_x = 16 (1+x)^3 v,  Psi = v^2,  v = x^2 + y^2 + O_3.
Exact rational arithmetic."""
import sys
from fractions import Fraction as Fr
import sympy as sp

N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
G = {(0,0):16,(1,0):24,(0,1):24,(2,0):12,(0,2):12,(1,1):24,(3,0):2,(0,3):2,(2,1):6,(1,2):6}

def get(c, a, b):
    return c.get((a, b), Fr(0)) if a >= 0 and b >= 0 else Fr(0)

def sq(c, a, b):
    return sum(get(c, i, j) * get(c, a - i, b - j) for i in range(a + 1) for j in range(b + 1))

def src(c, a, b):
    return sum(g * get(c, a - al, b - be) for (al, be), g in G.items())

def resid(c, a, b):
    return (4*(a+1)*(b+1)*sq(c, a+1, b+1) + (2*a-1)*(b+1)*sq(c, a, b+1)
            + (a+1)*(2*b-1)*sq(c, a+1, b) - src(c, a, b))

c = {(1, 1): Fr(1)}
for m in range(3, N + 1):
    for a in range(m + 1):
        b = m - a
        r = resid(c, a, b)          # c(a,b) still 0 here
        c[(a, b)] = -r / (8*(a*b + m - 1))
# formal identity up to degree N
bad = [(a, b) for a in range(N+1) for b in range(N+1-a) if resid(c, a, b) != 0]
print("residual nonzero at", bad)
print("symmetric:", all(c.get((a,b),0) == c.get((b,a),0) for (a,b) in c))
# compare with the real series
x, y = sp.symbols('x y')
z, zb = x + sp.I*y, x - sp.I*y
v = sp.expand(sum(sp.Rational(val.numerator, val.denominator) * z**a * zb**b for (a,b), val in c.items()))
print("imag part zero:", sp.simplify(sp.im(v.subs({x: sp.Symbol('X', real=True), y: sp.Symbol('Y', real=True)}))) == 0)
Psi = sp.expand(v**2)
E = sp.expand((1+x)*(sp.diff(Psi,x,2)+sp.diff(Psi,y,2)) - sp.diff(Psi,x) - 16*(1+x)**3*v)
low = [m for m, co in sp.Poly(E, x, y).terms() if sum(m) <= N]
print("PDE residual low-degree monomials:", low)
for m in range(3, 6):
    print(m, {k: str(val) for k, val in c.items() if sum(k) == m})
