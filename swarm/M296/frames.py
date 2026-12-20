"""M296: exact checks (sympy) of the frame identities used in result.md, gauge V (h=0,b=1).
K>0, r=1/K, X, p, Y free; D K = 2K(p-X), D X = X^2+2Y/K-1/K^2."""
import sympy as sp
K,X,p,Y=sp.symbols('K X p Y',real=True)
r=1/K
DK=2*K*(p-X); DX=X**2+2*Y*r-r**2
D=lambda f: sp.diff(f,K)*DK+sp.diff(f,X)*DX
z=K*X; F=r+K*X**2; a=F-2*r
w=X+sp.I*r; zeta=p+sp.I*Y
print('Dw = w^2 - 2i Im(w) zeta :',sp.simplify(D(w)-(w**2-2*sp.I*r*zeta))==0)
print('F = |w|^2/Im w           :',sp.simplify(F-(X**2+r**2)/r)==0)
print('DF/2 = a p + 2XY         :',sp.simplify(D(F)/2-(a*p+2*X*Y))==0)
print('Dz = 2zp+2Y-F            :',sp.simplify(D(z)-(2*z*p+2*Y-F))==0)
B=D(F)/(2*F); A=(D(z)+F)/2-z*B
u=(2*X-sp.I*a)/F
print('|u| = 1                  :',sp.simplify(sp.expand(u*sp.conjugate(u))-1)==0)
print('u = -i(z+i)/(z-i)        :',sp.simplify(u+sp.I*(z+sp.I)/(z-sp.I))==0)
print('zeta = u (A+iB)          :',sp.simplify(sp.expand(zeta-u*(A+sp.I*B)))==0)
print('G = A^2+B^2              :',sp.simplify(A**2+B**2-p**2-Y**2)==0)
Lam=D(z)**2-DK*D(F)
print('Lambda:=(Dz)^2-DK DF = 4G - 4F A + F^2 :',sp.simplify(Lam-(4*(p**2+Y**2)-4*F*A+F**2))==0)
print('constant state p=X, Y=-a/2: A = F/2, B = 0 :',sp.simplify(A.subs({p:X,Y:-a/2})-F/2)==0,sp.simplify(B.subs({p:X,Y:-a/2}))==0)
