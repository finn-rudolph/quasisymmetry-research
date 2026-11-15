"""Exact moving-frame prolongation of exponential translation QS."""
import time
from pathlib import Path
import sympy as s

start=time.monotonic()
out=Path('swarm/X16/runs')
p,a,b,v,k=s.symbols('p a b v k', real=True)
variables=[p,a,b,v]
R=1+p*p
K=R+k*b
c=-R-a
A=s.cancel(k*a*v/K+a*((p*p-2)*a-R*K)/(p*K))
D=s.cancel(-2*p*a+(2*b*b+c*c-c*a)/p)
Ta=v-R*b/p
Tb=s.cancel(D-A)
Ap,Aa,Ab,Av=[s.diff(A,x) for x in variables]
L=s.cancel(2*a*b+R*v/p-R*b*a/p**2+Ap*b+Aa*Ta+Ab*Tb-b*A/p-c*Ta/p)
M=s.cancel(s.diff(D,p)*a+s.diff(D,a)*A+s.diff(D,b)*v-Ap*a-Aa*A-Ab*v+b*v/p+c*Tb/p)
Nv=s.factor(s.cancel((L+Av*M)/(1+Av**2)))
Tv=s.factor(s.cancel((M-Av*L)/(1+Av**2)))
N=[a,A,v,Nv]
T=[b,Ta,Tb,Tv]
def derivative(P,V):
    return s.cancel(sum(s.diff(P,x)*y for x,y in zip(variables,V)))
def report(label,P):
    n,d=s.fraction(P)
    print(label,'seconds',round(time.monotonic()-start,2),
          'numerator_terms',len(s.Poly(n,*variables,k).terms()),
          'denominator',s.factor(d),flush=True)
    (out/f'translation_frame_{label}.txt').write_text(str(P)+'\n')

report('A',A)
report('Nv',Nv)
report('Tv',Tv)
for i in range(3):
    residual=s.cancel(derivative(T[i],N)-derivative(N[i],T)+b*N[i]/p+c*T[i]/p)
    print('lower bracket',i,residual,flush=True)
    assert residual==0
bracket=s.cancel(derivative(Tv,N)-derivative(Nv,T)+b*Nv/p+c*Tv/p)
report('bracket',bracket)
fac=s.factor(bracket)
report('bracket_factor',fac)
print('factorization=',fac,flush=True)
for kval in [0,1]:
    spec=s.factor(fac.subs(k,kval))
    print('k=',kval,'specialization=',spec,flush=True)
    (out/f'translation_frame_bracket_k{kval}.txt').write_text(str(spec)+'\n')
