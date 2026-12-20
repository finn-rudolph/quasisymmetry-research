"""M296: the brief's form of R20 as a second-order equation for G, linearised at the even circle K=2, X=0, I=1/4.
Brief formula (checked in brief/vq_form.txt), x=X, d=2-4 b20:
 R20 = 4/3 G'' - (8/3 p + 2/3 x) G' + G [8/(3K^2) - 4Y/K - 8I/(3K) - 4/3 x p] - 4/(3K) (p Y' - Y p')
       + d/3 F + 2/3 K (p' - 3 x p) + 4/3 I^2 (Y/K + x p) - 4 b11 (p/K - x Y) + (16/3 b20 - 4) Y + 4/3 I - 2/3 pp.
Prints the operator acting on G at the circle and the first-order source terms along K=2(1+eps B T), X=eps Cx T,
DT = i w T (sympy, exact)."""
import sympy as sp
K0=sp.Integer(2); I0=sp.Rational(1,4)
eps,T,B,Cx,w,b20,b11,pp,lam=sp.symbols('eps T B Cx w b20 b11 pp lam')
D=lambda f: sp.expand(sp.I*w*T*sp.diff(f,T))
lin=lambda f:(lambda g: g.coeff(eps,0)+eps*g.coeff(eps,1))(sp.expand(f))
K=K0*(1+eps*B*T); X=eps*Cx*T; r=(1-eps*B*T)/K0
p=lin(X+D(K)*r/2); Y=lin((K*(D(X)-X**2)+r)/2)
G=lin(p**2+Y**2); F=lin(r+K*X**2)
print('circle: p =',p.coeff(eps,0),' Y =',Y.coeff(eps,0),' G =',G.coeff(eps,0),' F =',F.coeff(eps,0))
cG=sp.Rational(8,3)/K0**2-4*Y.coeff(eps,0)/K0-sp.Rational(8,3)*I0/K0
print('coefficient of G at the circle:',cG,' so the G-operator is 4/3 (D^2 - (',-cG*sp.Rational(3,4),')), characteristic polynomial lam^2 -',-cG*sp.Rational(3,4))
d=2-4*b20
Gop=lin(sp.Rational(4,3)*D(D(G))-(sp.Rational(8,3)*p+sp.Rational(2,3)*X)*D(G)+G*(sp.Rational(8,3)*r*r-4*Y*r-sp.Rational(8,3)*I0*r-sp.Rational(4,3)*X*p))
src=lin(-sp.Rational(4,3)*r*(p*D(Y)-Y*D(p))+d/3*F+sp.Rational(2,3)*K*(D(p)-3*X*p)+sp.Rational(4,3)*I0**2*(Y*r+X*p)-4*b11*(p*r-X*Y)+(sp.Rational(16,3)*b20-4)*Y+sp.Rational(4,3)*I0-sp.Rational(2,3)*pp)
g1=sp.factor(Gop.coeff(eps,1).coeff(T,1)); s1=sp.factor(src.coeff(eps,1).coeff(T,1))
print('first harmonic of the G-operator part:',g1)
print('first harmonic of the source part    :',s1)
G1=sp.factor(G.coeff(eps,1).coeff(T,1)); F1=sp.factor(F.coeff(eps,1).coeff(T,1))
print('first harmonics: G1 =',G1,'  F1 =',F1)
print('G-operator part equals 4/3(-w^2 - 1/8) G1 + (variation of the G coefficient) G0:',
      sp.simplify(g1-(sp.Rational(4,3)*(-w**2)+cG)*G1-G.coeff(eps,0)*sp.expand(sp.Rational(8,3)*r*r-4*Y*r-sp.Rational(8,3)*I0*r).coeff(eps,1).coeff(T,1))==0)
chi=lam**2-sp.Rational(1,8)
print('characteristic polynomial at lam = i w:',chi.subs(lam,sp.I*w),' (never zero for real w)')
