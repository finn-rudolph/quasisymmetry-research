"""M186 check 5: geometry of the outer phase on an isodynamic join (line.md, 'Geometry of the outer phase').
Unit-strength model shell (Phi = 1), x = rho^2, G^2 = x - a, a = A^2, U0 = K - x P/2,
    omega + C = (A + zeta x)/(rho G),   X x = 2 x U0/G^2,   k/G = a U0/G^4 + x P/G^2,
    J_c = X(omega + C) - (k/G)(omega + C).
(a) rho G^5 J_c is a cubic polynomial N(x); its coefficients; when can it vanish identically?
(b) g_c formula and monotonicity; (c) the zeta = 0 formula of line.md.
Exact sympy; then numerics on the closed family (mpmath) for the zero-mean condition.
"""
import sympy as sp, mpmath as mp
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
x, psi = sp.symbols('x psi')
Af = sp.Function('A')(psi); zf = sp.Function('zeta')(psi); Kf = sp.Function('K')(psi); Pf = sp.Function('P')(psi)
G2 = x - Af**2
F = (Af + zf*x)/sp.sqrt(x*G2)
U0 = Kf - x*Pf/2
Xx = 2*x*U0/G2
kG = Af**2*U0/G2**2 + x*Pf/G2
Jc = sp.diff(F, psi) + sp.diff(F, x)*Xx - kG*F
A, Ap, z, zp, K, P = sp.symbols('A Ap zeta zetap K P')
rep = {sp.Derivative(Af, psi): Ap, sp.Derivative(zf, psi): zp}
Nx = sp.simplify((Jc*sp.sqrt(x*G2)*G2**2).subs(rep).subs({Af: A, zf: z, Kf: K, Pf: P}))
Nx = sp.Poly(sp.expand(Nx), x)
say("(a) rho G^5 J_c = N(x), degree", Nx.degree())
cs = Nx.all_coeffs()[::-1]
for i, cf in enumerate(cs):
    say("    [x^%d] =" % i, sp.factor(cf))
# zeta = 0 formula of line.md
line = Ap + zp*x - A*(2*x*U0.subs({Kf: K, Pf: P})/(x - A**2)**2 + (x*P - A*Ap)/(x - A**2))
say("(c) zeta=0: N(x)/G^4 - line.md formula =", sp.simplify(Nx.as_expr().subs(z, 0)/(x - A**2)**2 - line))
# identically zero?  use the profile ODE a' = (4K^2 - 8KPa + 3P^2a^2 - 4)/(Pa - 2K), A' = a'/(2A)
a = A**2
Aprime = (4*K**2 - 8*K*P*a + 3*P**2*a**2 - 4)/(P*a - 2*K)/(2*A)
eqs = [sp.numer(sp.together(cf.subs(Ap, Aprime))) for cf in cs]
sol = sp.solve(eqs[1:], [z, zp], dict=True)
say("    J_c == 0 on the join iff coefficients x^1,x^2,x^3 vanish (x^0 vanishes identically:", sp.simplify(cs[0]) == 0, ")")
say("    solutions (zeta, zeta') of the three equations with the profile ODE for A':", sol)
gb = sp.groebner(eqs[1:], z, zp, order='lex')
say("    Groebner basis (lex zeta > zeta') over Q(A,K,P):", [sp.factor(g_) for g_ in gb.exprs])
# (b) g_c
gc = (1/x + F.subs({Af: A, zf: z})**2)/(G2.subs(Af, A)/x)   # c^2 (rho^-2 + (omega+C)^2), c^2 = 1/G^2... c = -1/(b rho) = -1/G
gc = (1/x + ((A + z*x)**2/(x*(x - A**2))))/(x - A**2)
say("(b) g_c - (1 + 2 A zeta + zeta^2 x)/G^4 =", sp.simplify(gc - (1 + 2*A*z + z**2*x)/(x - A**2)**2),
    "| d g_c/dx =", sp.factor(sp.diff((1 + 2*A*z + z**2*x)/(x - A**2)**2, x)))
open(__file__.replace('.py', '.txt'), 'w').write("\n".join(out) + "\n")
