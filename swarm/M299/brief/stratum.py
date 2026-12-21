"""M299 brief: the stratum formulas. K = A + e cos phi, K sigma = -e sin phi, e^2 = A^2 - 1.
Checks p = x + D log k, Y from Riccati (Dx = x^2 + n^2(1-1/K) ... in K = k^2 form), and a^2 + b^2 = e^2."""
import sympy as sp
l, A, n = sp.symbols("l A n", positive=True)
phi = sp.Function("phi")(l)
e = sp.sqrt(A**2 - 1)
K = A + e*sp.cos(phi)
sigma = -e*sp.sin(phi)/K
x = -n*sigma
L = sp.diff(K, l)/(2*K)
p = x + L
Y = sp.simplify(K/(2*n)*(sp.diff(x, l) - x**2 - n**2*(1 - 1/K**2)))   # Riccati, p4lib.axis_jets
u = sp.diff(phi, l)
a, b = -e*sp.sin(phi)/K, A - 1/K
print("p - (u/2-n) a :", sp.simplify(p - (u/2 - n)*a))
print("Y - (u/2-n) b :", sp.simplify(Y - (u/2 - n)*b))
print("a^2+b^2-e^2   :", sp.simplify(sp.expand(a**2 + b**2 - e**2)))
print("trMM^T - 2A   :", sp.simplify(K*(1 + sigma**2) + 1/K - 2*A))
