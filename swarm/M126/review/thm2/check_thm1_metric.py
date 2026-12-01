# Referee check of M126 Theorem 1.5, formula (M): inverse of [[F,0,1],[0,p,q],[1,q,r]] with F(pr-q^2)-p=1
import sympy as sp
F, p, q = sp.symbols('F p q', positive=True)
r = (1 + p + F*q**2)/(F*p)
ginv = sp.Matrix([[F,0,1],[0,p,q],[1,q,r]])
print('det ginv =', sp.simplify(ginv.det()))
# g from (M): coefficients in (dchi, dpsi, dt)
th = sp.Matrix([1, F*q/p, -F])          # dchi - F dt + (F q/p) dpsi in basis (dchi, dpsi, dt)
g = sp.Matrix([[1/F,0,0],[0,0,0],[0,0,0]]) + (p/F)*th*th.T + sp.Matrix([[0,0,0],[0,1/p,0],[0,0,0]])
print('g*ginv - I =', sp.simplify(g*ginv - sp.eye(3)))
# induced metric on psi = const: (chi,t) block
print('flux-surface metric:', sp.simplify(g.extract([0,2],[0,2]) - (sp.Matrix([[1,0],[0,0]]) + p*sp.Matrix([1,-F])*sp.Matrix([1,-F]).T)/F))
