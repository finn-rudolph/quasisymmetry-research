import sympy as s
from pathlib import Path
c=s.symbols('c');ss=1-c*c;E,Y=s.symbols('E Y')
a=(3*c*c-1)*ss;b=-2*c*(1+c*c);d=c*(3-c*c)
f=a*Y+b*E-d
fp=s.diff(a,c)*Y+a*(-2*E-1-2/ss)/ss+s.diff(b,c)*E+b*Y-s.diff(d,c)
sol=s.solve([f,fp],(E,Y), simplify=True)
print('E=',s.factor(sol[E]));print('Eprime_forced=',s.factor(sol[Y]))
res=s.factor(s.diff(sol[E],c)-sol[Y]);print('dE minus forced Eprime=',res)
assert res!=0
out='E='+str(s.factor(sol[E]))+'\nEprime_forced='+str(s.factor(sol[Y]))+'\nconsistency_residual='+str(res)+'\n'
Path('swarm/X19/runs/profiles_screw_fixed_h.txt').write_text(out)
