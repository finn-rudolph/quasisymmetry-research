"""M245: closed form of R20 for b = 0 from the expansions of the two coefficients (M225's calculus),
compared with -2K fd2 (M232's generated data) in L with e != 0 (h = 1, d3 = j = 0)."""
import sympy as sp

l = sp.symbols('l')
k = sp.Function('k')(l)
tau = sp.Function('tau')(l)
s = sp.Function('s')(l)
h, d3, e, j, a3, P, I = sp.symbols('h d3 e j a3 P I')

K = k**2
L0 = sp.diff(k, l)/k
tilt = -h - 2*(tau - I)/K          # Ds for b = 0

def D(expr):
    r = sp.diff(expr, l)
    return r.subs(sp.Derivative(s, l), tilt)

Ds = tilt
W20 = -sp.Rational(1, 2)*(L0/K)
W11 = sp.Rational(1, 2)*(K*(h + Ds))
W02 = sp.Rational(1, 2)*(K*L0)
N20 = sp.Rational(1, 2)*(L0**2/K + K*(h + Ds + tau/K)**2 - 2 + P*h) - D(W20) - (h + Ds)*W11
N11 = L0*tau + K*(h + Ds + tau/K)*L0 - D(W11) - 2*(h + Ds)*W02
N02 = sp.Rational(1, 2)*(K*tau**2) + sp.Rational(1, 2)*(K*L0**2) - D(W02)

E2_20 = (-(N20*tau) - tau + K*a3/2 - sp.Rational(3, 2)*K*d3*s + sp.Rational(3, 2)*K*s**2*e
         - sp.Rational(1, 2)*K*s**3*j - 2*K*h - 4*K*h*N20 - 2*K*Ds - 4*K*Ds*N20 - L0*N11/K + W11
         - sp.Rational(2, 3)*P + 2*I)
E1_11 = (-(2*tau*N20) - W11 - K*h - 2*K*h*N20 - K*Ds - 2*K*Ds*N20 - 0 + D(N11)/K - e/K
         + j*s/K + 2*h*N02/K + 2*Ds*N02/K - 2*L0*N11/K + W11 + sp.Rational(2, 3)*P - 2*I)
R20init = sp.simplify(2*E2_20 - E1_11)

# state jets: x = L0, y = tau - I, w = K, iw = 1/K, m = -s
X0, X1, Y0, Y1, Y2, W, M = sp.symbols('x0 x1 y0 y1 y2 w m')
def fd2(c):
    iw = 1/W
    return (-sp.Rational(1, 2)*a3 - sp.Rational(3, 2)*e*M**2 + P*iw - 2*I*iw + 5*iw*Y0 - 3*P*iw*Y0
            - sp.Rational(1, 2)*e*iw**2 + sp.Rational(1, 2)*iw**2*Y2 - 4*I**2*iw**2*Y0
            + 4*I*iw**2*Y0**2 + 8*iw**2*Y0**3 + I*iw**2*X1 - iw**2*X1*Y0 + iw**2*X0*Y1
            + 4*iw**2*X0**2*Y0)
sub = {X0: L0, X1: sp.diff(L0, l), Y0: tau - I, Y1: sp.diff(tau, l), Y2: sp.diff(tau, l, 2),
       W: K, M: -s}
target = -2*K*fd2(None).subs(sub)
diffL = sp.simplify((R20init - target).subs({h: 1, d3: 0, j: 0}))
print("R20init + 2K fd2 in L (h=1, d3=j=0):", diffL)

# general b = 0 closed form in state jets
x0, x1, y0, y1, y2 = sp.symbols('x0 x1 y0 y1 y2')
k0, k1, k2, k3, t0, t1, t2, s0 = sp.symbols('k0 k1 k2 k3 t0 t1 t2 s0', positive=True)
rep = {sp.Derivative(k, (l, 3)): k3, sp.Derivative(k, (l, 2)): k2, sp.Derivative(k, l): k1,
       sp.Derivative(tau, (l, 2)): t2, sp.Derivative(tau, l): t1}
expr = R20init.subs(rep).subs({k: k0, tau: t0, s: s0})
print("free of k3:", sp.simplify(sp.diff(expr, k3)) == 0)
# rewrite through x0 = k1/k0, x1 = k2/k0 - k1^2/k0^2, y0 = t0 - I
expr2 = expr.subs({k2: (x1 + x0**2)*k0, k1: x0*k0, t0: y0 + I, t1: y1, t2: y2})
expr2 = sp.expand(sp.simplify(expr2))
print("closed form (b = 0):")
print(sp.collect(expr2, [k0], evaluate=True))
