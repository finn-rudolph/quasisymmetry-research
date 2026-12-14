"""M212: check X156 §2 identities (4) and the differentiated relation (*) used in Lean.

State: w, x, y, m, h with u = h' and the rules
  w' = 2wx, x' = (2y-h)y - w/4, y' = (h-2y)x, m' = 2y/w, h' = u,  r = x^2+y^2 = E - w/4.
S = r h + w y/2, S' = r u, G = g - (h+lam) S, T = G/w - C y - m S'.
Rows: (r u)' = Phi, T' = w(p0 + 2p1 m + p2(m^2+w^-2)) - be.
"""
import sympy as sp
w,x,y,m,h,u,du,E,g,lam,C,al,be,p0,p1,p2,p3 = sp.symbols('w x y m h u du E g lam C al be p0 p1 p2 p3')
nu = 1/w
r = x**2+y**2
def D(f):
    return (sp.diff(f,w)*2*w*x + sp.diff(f,x)*((2*y-h)*y-w/4) + sp.diff(f,y)*(h-2*y)*x
            + sp.diff(f,m)*2*y/w + sp.diff(f,h)*u + sp.diff(f,u)*du)
S = r*h + w*y/2
# check S formula against definition xy'-yx'+(E+r)y using energy
Sdef = x*((h-2*y)*x) - y*((2*y-h)*y-w/4) + (E+r)*y
print('S check (mod energy):', sp.simplify((Sdef - S).subs(E, r + w/4)))
print("S' check:", sp.simplify((D(S) - r*u).subs(E, r+w/4)))
G = g - (h+lam)*S
T = G/w - C*y - m*(r*u)
Phi = w*(p1+2*p2*m+p3*(m**2+nu**2)) - al
row2 = w*(p0+2*p1*m+p2*(m**2+nu**2)) - be
# row1: D(r u) = Phi  -> du = (Phi - D(r)*u)/r
du_sol = sp.solve(sp.Eq(D(r*u), Phi), du)[0]
Dst = r*h + E*y + lam*r/2
A1 = x*(lam*r + w*y/2 - C*w/2)
A0 = x*(lam*w*y/2 - g + C*w*y)
Pm = p0 + 3*p1*m + 3*p2*m**2 + p3*m**3
Rr = (w**2*Pm + p2 + p3*m - w*be - w*al*m)/2
L = r*x*h**2 + A1*h + A0 - Rr
# (4): from row 2:  D(T) - row2 = 0  <=>  Dst*u - L = 0 (times a factor)
e2 = sp.together((D(T) - row2).subs(du, du_sol))
num = sp.numer(e2)
q = sp.cancel(sp.expand(num.subs(E, r + w/4)) / sp.expand((Dst*u - L).subs(E, r+w/4)))
print('row2 / (Dst u - L) =', sp.factor(q))
# (*): r * D(Dst u - L) - Dst*(D(r u) - Phi) , with du free; should be free of du
star = sp.expand(r*D(Dst*u - L) - Dst*(D(r*u) - Phi))
print('du in (*):', star.has(du))
# Psi := r^2 u^2 + r^2 y h^3 - star  (so star = 0  <=>  r^2u^2 + r^2 y h^3 = Psi)
Psi = sp.expand(r**2*u**2 + r**2*y*h**3 - star)
# claimed Psi:
Dr = -w*x/2
B2 = -w*x**2/2 + r*(2*y**2 - w/4)
DA1 = sp.expand(D(A1)); DA0 = sp.expand(D(A0))
DR = sp.expand(D(Rr))
Psi_claim = (r*(B2*h**2 + 2*r*x*h*u + DA1*h + A1*u + DA0 - DR)
             - r*(h*Dr + E*(h-2*y)*x + lam*Dr/2)*u - Dst*Phi - Dst*(w*x/2)*u)
print('Psi claim diff (mod energy):', sp.simplify(sp.expand((Psi - Psi_claim).subs(E, r+w/4))))
print('Psi claim diff (exact):', sp.simplify(sp.expand(Psi - Psi_claim)))
print('D(A1) h-coeff:', sp.factor(sp.diff(DA1,h)), '| D(A0) h-coeff:', sp.factor(sp.diff(DA0,h)))
print('D(A1) has h^2:', sp.degree(DA1,h), sp.degree(DA0,h))
