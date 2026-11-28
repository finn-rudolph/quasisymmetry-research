# Last updated 2026-11-28 02:04 by M115 (Claude Opus 5.5)
"""M115: PROOF.md Sec. 2's C_*(q) > 0 for q >= 0 (exact: sympy real-root isolation over Q), and its complex roots in g
(q = g^2): the stage-9 residual factor (4 a2 - g) C_*(g^2) leaves 10 complex g on h = s = d2 = 0, none real.
usage: swarm/sw run M115 swarm/M115/review/cstar.py"""
import sympy as sp
q, g = sp.symbols('q g')
c = [12113533971, 3415486800807, 138198043643760, -284621823707648, 1181821871160320, 5930762943995904]
C = sum(ci * q**i for i, ci in enumerate(c))
print('C_*(q) =', C)
print('squarefree:', sp.gcd(C, sp.diff(C, q)) == 1, '; factors over Q:', [(sp.degree(f, q), m) for f, m in sp.factor_list(C)[1]])
rr = sp.Poly(C, q).real_roots()
print('real roots of C_*(q):', [sp.N(r, 12) for r in rr], '; any >= 0:', any(r >= 0 for r in rr))
print('discriminant test of PROOF (c3^2 < 4 c2 c4):', c[3]**2 < 4 * c[2] * c[4])
Cg = sp.expand(C.subs(q, g**2))
print('real roots of C_*(g^2) in g:', sp.Poly(Cg, g).real_roots())
print('complex roots g (10):', [sp.N(r, 8) for r in sp.Poly(Cg, g).nroots()])
