"""Check of NOTES R35: the second-order source at a theta-pinch is S2 = -2 f^2 det Hess(sigma).
S2 = f^2 div(f^-2 N) + d_z N_z with N = (B1.grad)B1, B1 = (f s, -z s.grad f), s = grad(sigma) x e_z."""
import sympy as sp
x, y, z = sp.symbols('x y z')
f = sp.Function('f')(x, y); sg = sp.Function('sigma')(x, y)
s = sp.Matrix([sp.diff(sg, y), -sp.diff(sg, x)])
B1 = sp.Matrix([f*s[0], f*s[1], -z*(s[0]*sp.diff(f, x) + s[1]*sp.diff(f, y))])
X = (x, y, z)
N = sp.Matrix([sum(B1[j]*sp.diff(B1[i], X[j]) for j in range(3)) for i in range(3)])
assert sp.simplify(sum(sp.diff(B1[i], X[i]) for i in range(3))) == 0          # div B1 = 0
S2 = f**2*(sp.diff(N[0]/f**2, x) + sp.diff(N[1]/f**2, y)) + sp.diff(N[2], z)
detH = sp.diff(sg, x, 2)*sp.diff(sg, y, 2) - sp.diff(sg, x, y)**2
print("S2 + 2 f^2 det Hess(sigma) =", sp.simplify(sp.expand(S2 + 2*f**2*detH)))
# first-order equations: f d_z b_perp = grad_perp dP (dP = 0), d_z dp = b_perp.grad f with dp = -f b_z
dp = -f*B1[2]
print("first-order check:", sp.simplify(sp.diff(dp, z) - (B1[0]*sp.diff(f, x) + B1[1]*sp.diff(f, y))), sp.diff(B1[0], z), sp.diff(B1[1], z))
