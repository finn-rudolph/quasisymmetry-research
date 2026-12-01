"""Check the real-part first integral from the polynomial in the brief."""
from pathlib import Path

import sympy as sp


x, y, w, m = sp.symbols("x y w m", real=True)
b = sp.symbols("b0:4", real=True)
d, g, f, c = sp.symbols("d g f c", real=True)
u = 1/w
R = x**2 + y**2
E = R + w/4


def derivative(expr):
    value = (expr.diff(x)*((2*y-b[0])*y-w/4)
             + expr.diff(y)*(b[0]-2*y)*x
             + expr.diff(w)*2*x*w + expr.diff(m)*2*u*y)
    for jet, next_jet in zip(b, b[1:]):
        value += expr.diff(jet)*next_jet
    return value.expand()


source = Path(__file__).with_name("BRIEF.md").read_text()
polynomial = "(" + source.split("Phat = (", 1)[1].split("```", 1)[0].strip()
data = dict(I=sp.I, u=u, m=m, aF=0, aG=0, dFG=d, dGG=g, aFFF=f, eta=0, aFF=0)
jet = x+sp.I*y
for j in range(5):
    data[f"p{j}"] = jet
    data[f"q{j}"] = sp.conjugate(jet)
    if j < 4:
        jet = derivative(jet)
real_part = sp.re(eval(polynomial, {"__builtins__": {}}, data).expand())

S = R*b[0]+w*y/2
H = 2*E**2-b[0]*S
acceleration = data["p1"] + 2*sp.I*y*data["p0"]
assert (H-(2*E**2+w**2/16-acceleration*sp.conjugate(acceleration))).expand() == 0
F = w*(c-d*m-g*(m**2+u**2)/2)
T = u*H-m*derivative(S)
K = u*derivative(T)-2*c*m+d*(m**2+u**2)/2
error = derivative(derivative(S))-F
# K + u*m*error has no second derivative of b. Its derivative is the
# real equation up to a multiple of the imaginary first integral.
assert (real_part/8-f/2-derivative((K+u*m*error).expand())
        + 6*y*u**2*error).expand() == 0
print("Real-part first integral and regular expression for H verified.")

# Combine the two force components as a polarized real cubic.
k, variable = sp.symbols("k variable", real=True)
position = m + sp.I*u
P = k + 3*c*variable - 3*d*variable**2/2 - g*variable**3/2
psi = w*(k + 2*c*m - d*(m**2 + u**2)/2)
polarized = P.subs(variable, position)/u - 2*sp.I*P.diff(variable).subs(variable, position)/3
assert (polarized - psi - position*F).expand() == 0
print("Cubic force identity verified.")

# Compare the two leading force coefficients at a higher pole of ds.
v, Y, root = sp.symbols("v Y root", nonzero=True)
C = -4*Y**2
w_lead = C*v**4
y_lead = Y*v**2
S_lead = -w_lead*y_lead/4
H_lead = -3*w_lead**2/16
m_lead = root - 2*Y/(C*v)
phi_ratio = sp.cancel(S_lead.diff(v, 2)/w_lead)
force_ratio = sp.cancel(((H_lead/w_lead).diff(v) - m_lead.diff(v)*S_lead.diff(v))/w_lead)
assert phi_ratio == -15*Y/2
assert sp.cancel(3*phi_ratio*(m_lead-root)*v) == -sp.Rational(45, 4)
assert sp.cancel(force_ratio*v) == -sp.Rational(3, 2)
print("Leading coefficients in the algebraic-trajectory obstruction verified.")
