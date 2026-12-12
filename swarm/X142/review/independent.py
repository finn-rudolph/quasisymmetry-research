"""Independent symbolic and rational checks for the X142 review.

Run from the root with swarm/sw run X142 swarm/X142/review/independent.py
"""
from fractions import Fraction as Q
from itertools import product
from math import factorial
from pathlib import Path
import re
import sys

import sympy as s


def check(name, condition):
    if not condition:
        print("INCOMPLETE", name)
        sys.exit(3)
    print("OK", name)


def zero(expr):
    return s.cancel(expr) == 0


# Compute strength along a field line in geometric azimuth as time. Track
# the cosine at order one and cosine of twice the angle at order two.
R, z, n = s.symbols("R z n", positive=True)
h, g = (s.Function(name)(R, z) for name in ("h", "g"))
point = s.Matrix([R, z])


def grad(u):
    return s.Matrix([u.diff(c) for c in point])


P = R**2 * grad(h)
X = -P/n
# Coefficient of sin(2n phi) in the velocity, then integrate in phi.
Y = -(R**2*grad(g) + (P.jacobian(point)*X - n*h*P)/2)/(2*n)
base = R**-2
lin = 2*n*h/R**2
quad = 4*n*g/R**2 + (n**2*h**2/R**2 - grad(h).dot(grad(h)))/2
first = lin + X.dot(grad(base))
second = (quad + X.dot(grad(lin))/2 + Y.dot(grad(base))
          + X.dot(s.hessian(base, (R, z))*X)/4)
W = n**2*h + R*h.diff(R)
T = n*R**2*grad(h).dot(grad(h)) + R**2*grad(h).dot(grad(W))/(2*n)
W2 = 4*n**2*g + R*g.diff(R)
check("strength along line, first harmonic", zero(first - 2*W/(n*R**2)))
check("strength along line, twice the frequency, including off-trace remainder",
      zero(second - (W2-T)/(n*R**2) - W*(n**2*h+2*R*h.diff(R))/(2*n**2*R**2)))

# Direct chain rule in disk coordinates. Factor out t^j H(ts). The
# logarithmic derivative H'/H at ts=tau^2 is the indeterminate L.
j, tau, u, L, beta = s.symbols("j tau u L beta")
t, b = tau*u, tau/u
trace = ((1-t)**2*(j/t+b*L) + (1-b)**2*t*L)/2 + beta*(1-t)*(1-b)/(1-tau**2)
C, S = (1+tau**2)/(1-tau**2), 2*tau/(1-tau**2)
r = j/S + (1-tau**2)*tau*L
check("all three Fourier entries by the Cayley map",
      zero(trace - (beta*C-S*r) - ((C*r-beta*S)*(u+1/u)+j*(1/u-u)/S)/2))

# Scalar boundary numerator at d_j=0. D=x^2-1, x=cosh Q, M=S*y_q/y.
x, M, p = s.symbols("x M p")
D, beta, ell = x*x-1, p-s.Rational(1, 2), p-s.Rational(1, 4)
Mprime = ell + (j*j-M*M)/D
Nprime = (M+x*Mprime-2*beta*x).subs(M, (beta*D-j)/x)
check("slope at a circular resonance",
      zero(x*Nprime-(j*j+2*(p-1)*j-p+s.Rational(3, 4)-p*(p-1)*D)))

# In the large-n example differentiate in the scaled variables before
# substituting v_x, v_xx and the field equation. R_x=-delta.
d, a, v, vy, A, Ax, Ay = s.symbols("delta a v vy A Ax Ay")
vx = (a*v-d*A)/R
vxx = vx.diff(v)*vx - d*vx.diff(R) + vx.diff(A)*Ax
vxy = vx.diff(v)*vy + vx.diff(A)*Ay
vyy = d*(vx/R+a*v/R**2) - vxx
U = v-s.I*R*vy/a
Ux, Uy = vx-s.I*(R*vxy-d*vy)/a, vy-s.I*R*vyy/a
printed = -a*a*v/R**2 + d*(a+d)*A/R**2 + d*Ax/R
check("v_yy minus second.md line 74 equals delta*v_x/R", zero(vyy-printed-d*vx/R))
check("U_x as printed", zero(Ux-a*U/R-s.I*d*vy/a+d*A/R-s.I*d*Ay/a))
check("corrected U_y", zero(Uy-s.I*a*U/R+s.I*d*((v+A)/R+Ax/a)))
check("coefficient bound for dU-aU dZ",
      2*4*114 + 2 + 2 + 2*(2+1) < 2000)

# Read the input from the proof. Expand exp(a F) by the multinomial
# formula. Keep all mixed terms before projecting to boundary harmonics.
source = (Path(__file__).resolve().parents[1]/"nested.md").read_text()
f = {1: Q(100)}
for index, decimal in re.findall(r"^f_([2-4]) = +([-0-9.]+)", source, re.M):
    f[int(index)] = Q(decimal)


def norm(r, k=0):
    return sum(i**k*abs(c)*r**(i-k) for i, c in f.items())


check("polynomial coefficient norms at all four radii",
      len(f) == 4 and norm(2, 1) < 160 and norm(2) < 260 and norm(Q(1, 100)) < 2
      and norm(100) < 10**7 and norm(1) < 113 and norm(1, 1) < 127)
for scale in (1, 4):
    coeffs = [Q(0)] * 7
    for powers in product(*(range(1+6//k) for k in f)):
        i = sum(k*power for k, power in zip(f, powers))
        if i > 6:
            continue
        coeff = Q(1)
        for c, power in zip(f.values(), powers):
            coeff *= (scale*c)**power / factorial(power)
        coeffs[i] += coeff
    projection = {m: Q(0) for m in range(-2, 3)}
    for i, coeff in enumerate(coeffs):
        for k, c in f.items():
            if i and i-k in projection:
                projection[i-k] -= coeff*c
    constant = projection[0]
    even = projection[1]+projection[-1]
    odd = projection[1]-projection[-1]
    if scale == 1:
        check("fundamental, projected constant, quadratic and first derivatives",
              Q("0.99e-36") < -constant < Q("1.01e-36") and -410 < odd < -400
              and max(abs(even), abs(projection[2]+projection[-2])) < Q("1e-45"))
    else:
        check("doubled frequency, projected constant and first derivatives",
              7*10**6 < constant < 8*10**6
              and 5*10**8 < min(even, odd) <= max(even, odd) < 6*10**8)
print("All independent checks passed.")
