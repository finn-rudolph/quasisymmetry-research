"""M212: Lean certificates for X156 (4) and the pieces of (*). Prints Lean expressions."""
import sympy as sp
w,x,y,m,h,u,nu,E,g,lam,C,al,be,p0,p1,p2,p3 = sp.symbols('w x y m h u nu E g lam C al be p0 p1 p2 p3')
r = x**2+y**2
consts = {'E':'cE','g':'cg','lam':'cl','C':'cC','al':'ca','be':'cb','p0':'c0','p1':'c1','p2':'c2','p3':'c3'}
def lean(e):
    s = sp.sstr(sp.expand(e), order='lex')
    s = s.replace('**','^')
    for k,v in sorted(consts.items(), key=lambda t:-len(t[0])):
        s = __import__('re').sub(r'\b%s\b' % k, v, s)
    s = __import__('re').sub(r'\bnu\b', 'ν', s)
    return s
# --- (4): h2 as Lean will see it after rewriting
S = r*h + w*y/2
G = g - (h+lam)*S
DG = -u*S - (h+lam)*(r*u)
Phi = w*(p1 + 2*p2*m + p3*(m**2 + nu**2)) - al
h2l = DG*nu + G*(-(2*w*x)*nu**2) - C*((h-2*y)*x) - ((2*y*nu)*(r*u) + m*Phi)
h2r = w*(p0 + 2*p1*m + p2*(m**2+nu**2)) - be
Dst = r*h + E*y + lam*r/2
A1 = x*(lam*r + w*y/2 - C*w/2)
A0 = x*(lam*w*y/2 - g + C*w*y)
Pm = p0 + 3*p1*m + 3*p2*m**2 + p3*m**3
R = (w**2*Pm + p2 + p3*m - be*w - al*w*m)/2
L = r*x*h**2 + A1*h + A0 - R
target = sp.expand(Dst*u - L + (w/2)*(h2l - h2r))
gb = [w*nu - 1, x**2 + y**2 - E + w/4]
Q, rem = sp.reduced(target, gb, nu, x, y, w, m, h, u, E, g, lam, C, al, be, p0, p1, p2, p3, order='lex')
print('rem4 =', rem)
print('q_nu =', lean(Q[0]))
print('q_en =', lean(Q[1]))
# --- pieces of (*) with the chain rule of the state
def Dc(f):  # derivative at fixed h of a polynomial in w,x,y,m (h enters through x', y')
    return sp.expand(sp.diff(f,w)*2*w*x + sp.diff(f,x)*((2*y-h)*y-w/4) + sp.diff(f,y)*(h-2*y)*x + sp.diff(f,m)*2*y*nu)
DA1, DA0 = Dc(A1), Dc(A0)
Rw, Rm = sp.diff(R,w), sp.diff(R,m)
Dr = -w*x/2
B2 = -w*x**2/2 + r*(2*y**2 - w/4)
psi0 = sp.expand(r*(B2*h**2 + DA1*h + DA0))
psi1 = sp.expand(2*r**2*x*h + r*A1 - r*(h*Dr + E*(h-2*y)*x + lam*Dr/2) - Dst*w*x/2)
print('q2 =', lean(psi0.coeff(h,2)))
print('q1 =', lean(psi0.coeff(h,1)))
print('q0 =', lean(psi0.coeff(h,0)))
print('s1 =', lean(psi1.coeff(h,1)))
print('s0 =', lean(psi1.coeff(h,0)))
print('Rw =', lean(Rw))
print('Rm =', lean(Rm))
assert sp.expand(psi0 - sum(psi0.coeff(h,k)*h**k for k in range(3))) == 0
assert sp.expand(psi1 - sum(psi1.coeff(h,k)*h**k for k in range(2))) == 0
# check (*) with these pieces
def D(f, du):
    return (sp.diff(f,w)*2*w*x + sp.diff(f,x)*((2*y-h)*y-w/4) + sp.diff(f,y)*(h-2*y)*x
            + sp.diff(f,m)*2*y*nu + sp.diff(f,h)*u + sp.diff(f,u)*du)
du = sp.Symbol('du')
Psi = psi0 + psi1*u - r*(Rw*2*w*x + Rm*2*y*nu) - Dst*Phi
star = sp.expand(r*(D(Dst*u, du) - D(L, du)) - Dst*(D(r*u, du) - Phi))
print('(*) check:', sp.expand(r**2*u**2 + r**2*y*h**3 - Psi - star))
