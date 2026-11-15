"""Differential polynomial reduction of the exponential translation ansatz."""
import json
from pathlib import Path
import sympy as s

out=Path('swarm/X16/runs')
# c[k]=d_x^k f; d[k]=d_x^k d_y f.  Helmholtz eliminates >=2 y derivatives.
c=s.symbols('c0:8'); d=s.symbols('d0:8')
def Dx(P):
    return s.expand(sum(s.diff(P,c[k])*c[k+1]+s.diff(P,d[k])*d[k+1] for k in range(7)))
def Dy(P):
    return s.expand(sum(s.diff(P,c[k])*d[k]-s.diff(P,d[k])*(c[k]+c[k+2]) for k in range(6)))
def jac(P,Q):
    return s.expand(Dx(P)*Dy(Q)-Dy(P)*Dx(Q))
h=c[1]**2+d[0]**2+c[0]**2
g=s.expand(c[1]*Dx(h)+d[0]*Dy(h)+2*c[0]*h)
j=s.expand(c[1]*Dx(g)+d[0]*Dy(g)+3*c[0]*g)
w=s.expand(c[0]*jac(h,g)-3*g*jac(h,c[0])+2*h*jac(g,c[0]))
T=s.expand(4*j*jac(h,g)+2*h*jac(g,j)+3*g*jac(j,h))
Q=s.expand(6*w*jac(h,g)+2*h*jac(g,w)+3*g*jac(w,h))
top=[c[4],d[3]]
A=s.Matrix([[s.diff(P,t) for t in top] for P in [T,Q]])
assert not any(set(top)&P.free_symbols for P in A)
rhs=s.Matrix([-P.subs({t:0 for t in top}) for P in [T,Q]])
det=s.factor(A.det())
print('terms T,Q,w:',*[len(s.Poly(P).terms()) for P in [T,Q,w]],flush=True)
print('det full=',det,flush=True)
norm={c[0]:1,d[0]:0}
print('w normalized=',s.factor(w.subs(norm)),flush=True)
print('A normalized=',A.subs(norm).applyfunc(s.factor),flush=True)
print('det normalized=',s.factor(det.subs(norm)),flush=True)
for name,P in [('h',h),('g',g),('j',j),('w',w),('T',T),('Q',Q),('det',det)]:
    (out/f'translation_{name}.txt').write_text(str(P)+'\n')
solnum=A.adjugate()*rhs
for i,P in enumerate(solnum):
    R=s.factor(P.subs(norm))
    print('solution numerator',i,'terms',len(s.Poly(s.expand(R)).terms()),flush=True)
    (out/f'translation_top{i}_normalized.txt').write_text(str(R)+'\n')
