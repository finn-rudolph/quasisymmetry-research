"""M191: exact sympy check of the closed form of X155's first factor and size of the direct expansion.

Columns (y, d, u, e). Rows act on the right: C -> C M.  M = M_f of X155/determinant.md (17):
  y' = beta d + a u,  d' = e,  u' = B y,  e' = a B d + J u     (a = A chi, B = B_0).
L = (0, x, z, 0).  Claims:
  det M = -B Delta, Delta = beta J - a^2 B
  K(L) = det[L; LM; LM^2; LM^3] = B Q^2,  Q = J x^2 - beta B z^2
  F1(L) = det[LM^3; LM^4; LM^5; LM^6] = (det M)^3 K = -B^4 Delta^3 Q^2
  L_f = -4 (p (beta, a) + m (a B, J)), p = f B Shat  =>  Q(L_f) = 16 Delta B (beta B f^2 Shat^2 - J m^2)
"""
import sys, time
import sympy as sp

beta, a, B, J, x, z, f, S, m = sp.symbols('beta a B J x z f Shat m')
M = sp.Matrix([[0, beta, a, 0], [0, 0, 0, 1], [B, 0, 0, 0], [0, a*B, J, 0]])
L = sp.Matrix([[0, x, z, 0]])
Delta = beta*J - a**2*B
Q = J*x**2 - beta*B*z**2
t0 = time.time()
rows = [L]
for k in range(6):
    rows.append((rows[-1]*M).applyfunc(sp.expand))
assert sp.expand(M.det() + B*Delta) == 0
K = sp.Matrix.vstack(*rows[0:4]).det(method='berkowitz')
assert sp.expand(K - B*Q**2) == 0
F1 = sp.expand(sp.Matrix.vstack(*rows[3:7]).det(method='berkowitz'))
assert sp.expand(F1 + B**4*Delta**3*Q**2) == 0
P = sp.Poly(F1, beta, a, B, J, x, z)
print("rows L M^k, k=0..6: terms per entry", [[len(sp.Add.make_args(e)) if e != 0 else 0 for e in r] for r in rows])
print("F1 expanded: %d terms, total degree %d, max |coeff| %d" % (len(P.terms()), P.total_degree(), max(abs(c) for c in P.coeffs())))
p = f*B*S
xf, zf = -4*(p*beta + m*a*B), -4*(p*a + m*J)
assert sp.expand(Q.subs({x: xf, z: zf}, simultaneous=True) - 16*Delta*B*(beta*B*f**2*S**2 - J*m**2)) == 0
F1f = -B**4*Delta**3*(16*Delta*B*(beta*B*f**2*S**2 - J*m**2))**2
assert sp.expand(F1f + 256*B**6*Delta**5*(beta*B*f**2*S**2 - J*m**2)**2) == 0
Pf = sp.Poly(sp.expand(F1.subs({x: xf, z: zf}, simultaneous=True)), beta, a, B, J, f, S, m)
print("F1 at L_f expanded: %d terms, total degree %d, max |coeff| %d" % (len(Pf.terms()), Pf.total_degree(), max(abs(c) for c in Pf.coeffs())))
assert sp.expand(Pf.as_expr() - F1f) == 0
# negative control: the wrong sign must fail
assert sp.expand(F1 - B**4*Delta**3*Q**2) != 0
print("all exact checks passed (%.1f s)" % (time.time() - t0))
