"""Seven trigonometric coefficient rows used in ellipse.md, exact polynomial arithmetic."""
from sympy import symbols, Poly, rem, expand, Matrix, factor
x,y,u,v,A,B=symbols('x y u v A B')
F=-A*u*y+B*v*x+(B-A)*x*y
S=A*y**2+B*x**2
def drv(p): return p.diff(y)*x-p.diff(x)*y
def col(p):
    q=Poly(rem(expand(p),x*x+y*y-1,y),x,y)
    if q.total_degree()>3: raise ValueError(q)
    return [q.coeff_monomial(e) for e in (1,x,x*x,x**3,y,y*x,y*x*x)]
M=Matrix([col(N*drv(F)-F*drv(N)) for N in (x**0,x,y,x*x)]+[col(S*i) for i in (1,x,y)]).T
print('coefficient matrix',M)
det=factor(M.minor_submatrix(5,3).det(method='domain-ge'))
print('minor, removing xy row and x^2 input',det)
p=col((1+u*x+v*y)**3)[5]
print('pressure coefficient in xy',p)
if list(M[5,:])!=[0]*7 or p!=6*u*v or expand(det+A*B*(A-B)**3*(A*u**2-A+B*v**2-B))!=0:
    raise ValueError("trigonometric identity")
