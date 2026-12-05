"""X85 brief, first test, step 5: the stratum S = 0 identically (T = e i P, e = +-1, complex), where the reduction
of M141 (division by S) is not valid. Constant curvature: P' = P^2 + C(T). On T = e i P, Q2 (in the form
T*T'' = T*T2cc, which is Q2 times a nonzero factor) becomes a polynomial identity in P; print its coefficients.
Exact (sympy, Q(i)).
"""
import sympy as sp

src = open('swarm/X85/brief/cc_faces.py').read()
exec(src.split('# (i) algebraicity')[0])
e = sp.Symbol('e')
Cs = to_sp(C)
for ev in (1, -1):
    Tt = ev * sp.I * P
    Pp = P ** 2 + Cs.subs(T, Tt)                  # P'
    T1v = ev * sp.I * Pp                          # T'
    T2v = ev * sp.I * sp.diff(Pp, P) * Pp         # T''
    ident = sp.expand(Tt * T2v - to_sp(T2p).subs({U: T1v}).subs(T, Tt))
    ident = sp.expand(ident.subs(syms['L'], 1 / k))
    poly = sp.Poly(ident, P)
    print('(vii) T = %si P: T*T\'\' - T*T2cc as a polynomial in P, degree %d; coefficients:' % ('+' if ev > 0 else '-', poly.degree()))
    for (d,), c in zip(poly.monoms(), poly.coeffs()):
        print('   P^%d: %s' % (d, sp.factor(c)))
