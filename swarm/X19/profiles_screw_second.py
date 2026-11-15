import sympy as s
from pathlib import Path
c,T,al,be=s.symbols('c T alpha beta');ss=1-c*c;E,Yp=s.symbols('E Eprime')
D=lambda f:s.diff(f,c)+s.diff(f,T)/ss
Y=al*c+be*(c*T-1)
a=(3*c*c-1)*ss;b=-2*c*(1+c*c);d=c*(3-c*c)-2*c*ss*Y-ss**2*D(Y)
f=a*Yp+b*E-d
fp=s.diff(a,c)*Yp+a*(-2*E-1-2/ss)/ss+s.diff(b,c)*E+b*Yp-D(d)
sol=s.solve([f,fp],(E,Yp), simplify=True)
res=s.factor(D(sol[E])-sol[Yp]);num=s.fraction(res)[0]
print('E=',s.factor(sol[E]));print('compatibility numerator=',s.factor(num))
P=s.Poly(num,c,T)
conds=P.coeffs();print('solutions alpha,beta=',s.solve(conds,(al,be)))
Path('swarm/X19/runs/profiles_screw_second.txt').write_text('E='+str(s.factor(sol[E]))+'\nresidual='+str(res)+'\nsolutions='+str(s.solve(conds,(al,be)))+'\n')
