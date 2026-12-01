"""Verify the polynomial identities in result.md by formal differentiation.

Run from this directory using the interpreter specified in BRIEF.md.
"""
from pathlib import Path

import sympy as sp


x = sp.symbols("x0:5", real=True)
y = sp.symbols("y0:5", real=True)
w, m, C = sp.symbols("w m C", real=True)
aF, aG, dFG, dGG, eta, aFF, aFFF = constants = sp.symbols(
    "aF aG dFG dGG eta aFF aFFF", real=True
)


def D(f):
    result = 2*x[0]*w*f.diff(w) + 2*y[0]/w*f.diff(m)
    for jets in (x, y):
        for jet, next_jet in zip(jets, jets[1:]):
            result += next_jet*f.diff(jet)
    return result.expand()


def read_polynomial():
    source = Path(__file__).with_name("BRIEF.md").read_text()
    expression = "(" + source.split("Phat = (", 1)[1].split("```", 1)[0].strip()
    data = {str(a): a for a in constants}
    data.update(I=sp.I, u=1/w, m=m)
    p = sp.symbols("p0:5")
    q = sp.symbols("q0:5")
    data.update({str(jet): jet for jet in p + q})
    phat = eval(expression, {"__builtins__": {}}, data)
    # Check the jet structure used in the periodic derivative estimate.
    assert phat.diff(p[4]).expand() == 8*q[0]/w**2
    assert phat.diff(q[4]) == 0
    high = phat.subs(dict.fromkeys(p[:3]+q[:3], 0)) - 2*p[3]/w
    assert not high.expand().has(*p, *q)
    replacements = {p[j]: x[j]+sp.I*y[j] for j in range(5)}
    replacements.update({q[j]: x[j]-sp.I*y[j] for j in range(5)})
    return phat.xreplace(replacements)


phat = read_polynomial()
X, Y = x[0], y[0]
R = X**2 + Y**2
E = R + w/4
Z = X*y[1] - Y*x[1]
S = Z + (E+R)*Y
V = C + aF*m
H = D(E) - w*V
J = (D(D(S))/w - 3*V*(y[1]+2*X*Y)
     + aF/w*(3*x[1]+(X**2-11*Y**2)/2)
     + dFG*m + dGG*(m**2+1/w**2)/2)
error = (-16*Y*D(D(H)) + 32*(X*Y-y[1])*D(H) + (16*Z-24*y[2])*H)/w
assert (w*sp.im(phat.subs(aG, 0).expand()) - 8*D(J) - error).expand() == 0
print("Jet structure and imaginary-part conservation identity verified.")

# Under arclength reflection, x,y are odd and the j-th jets have
# parity (-1)**(j+1). Check the even imaginary terms for any constants.
weighted_imag = w*sp.im(phat.expand())
reflection = {jet: (-1)**(j+1)*jet
              for jets in (x, y) for j, jet in enumerate(jets)}
even = (weighted_imag + weighted_imag.xreplace(reflection))/2
base = weighted_imag.subs(dict.fromkeys(constants, 0))
position = 4*aG*(aFF-2*aF*eta+aF*(3*m**2-1/w**2)+2*aG*m*(m**2+1/w**2))
assert (even-base-position).expand() == 0
print("Reflection identity verified.")

# Constant hyperbolic speed. The derivation below gives the jets on the
# round orbit. The average on its two sides uses x**2 = Q - y**2.
beta, c = sp.symbols("beta c", real=True, nonzero=True)
Q, m0 = sp.symbols("Q m0", real=True)
height = (c-Y)/beta


def circle_derivative(f):
    return (2*(c-Y)*(X*f.diff(Y)-Y*f.diff(X))).expand()


def average_on_circle(f):
    result = 0
    for (power,), coefficient in sp.Poly(f.expand(), X).terms():
        if power % 2 == 0:
            result += coefficient*(Q-Y**2)**(power//2)
    return result.expand()


d = beta**2*(2*c**2+Q/4)/c
sub = {w: 1/height, m: m0-X/beta, aF: -beta/2, aG: 0,
       dFG: -m0*d, dGG: d}
xjet, yjet = X, Y
for j in range(1, 5):
    xjet = circle_derivative(xjet)
    yjet = circle_derivative(yjet)
    sub.update({x[j]: xjet, y[j]: yjet})
# Test the nonconstant part of the flux before fitting dFG and dGG.
circle_s = 2*Q*c + Y/(4*height)
circle_flux = (height*circle_derivative(circle_derivative(circle_s))
               - 3*X/2*(sub[y[1]]+2*X*Y)
               - beta*height/2*(3*sub[x[1]]+(X**2-11*Y**2)/2))
flux_difference = (circle_flux-(2*c**2+Q/4)*Y).cancel().expand()
assert flux_difference.xreplace({X: -X}) == flux_difference
assert average_on_circle(flux_difference).diff(Y) == 0
q = average_on_circle(sp.re(phat.xreplace(sub).expand()))
assert sp.degree(q, Y) <= 4
assert sp.expand(q.coeff(Y, 4) + 192*(c*beta-2*c**2*Q+Q**2)/beta**2) == 0
coefficient = q.coeff(Y, 2).subs(beta, Q*(2*c**2-Q)/c)
expected = 2*(32*c**4-38*c**2*Q+7*Q**2)/(Q*(2*c**2-Q))
assert sp.cancel(coefficient-expected) == 0
print("Constant-speed coefficient identities verified.")

# Period average of the real part when aG=0, with variable E.
# e=0 is the energy equation and jerr=0 is the imaginary first integral.
u = 1/w
qnorm = m**2+u**2
cJ = sp.symbols("cJ", real=True)
Hreg = 2*E**2+w**2/16-(x[1]-2*Y**2)**2-(y[1]+2*X*Y)**2
energy_error = D(E)-w*V
jerr = J-cJ
base_flux = u**2*(D(Hreg)-2*X*Hreg-2*Y*D(S))
position_flux = u**2*(dFG+dGG*m)/2-3*cJ*m+3*dFG*m**2/2+dGG*m**3/2
variable_flux = (V*u*(2*x[1]-4*X**2+2*Y**2+6*E)
                 + aF*u**2*(2*y[1]-6*X*Y)-25*aF*m/8)
balance = -6*V**2+3*aF*m*V-3*aF**2*qnorm/2-3*aF*u**2*(S+2*E*Y)
coefficient1 = -41*w/4-8*X**2+3*x[1]+16*Y**2
coefficient0 = x[2]+(35*w*X+24*X**3-44*X*x[1]-24*X*Y**2+44*Y*y[1])/2
error_flux = (u**2*(D(D(D(energy_error)))/2-X*D(D(energy_error))
                     + coefficient1*D(energy_error)+coefficient0*energy_error)
              - 3*u*(2*C+aF*m)*energy_error-6*u*Y*jerr)
real_part = sp.re(phat.subs(aG, 0).expand())
assert (real_part/8-aFFF/2-D(base_flux+position_flux+variable_flux)
        -balance-error_flux).expand() == 0
print("Real-part period balance for aG=0 verified.")
