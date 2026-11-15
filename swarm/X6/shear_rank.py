import pickle
import sympy as s
from reduced_top import *
obj=pickle.load(open('swarm/X6/runs/top_N6.pkl','rb')); T=obj['T'].subs({b:0,t:p,r:-q});N=6
w=s.Poly((x+s.I*y)**(N+1),x,y)
for fn in (s.re,s.im):
    ch=s.expand(sum(fn(v)*x**i*y**j for (i,j),v in w.terms()))
    coeff=s.Matrix([s.Poly(ch,x,y).coeff_monomial(x**j*y**(N+1-j)) for j in range(N+2)]+[0,0]+[0]*(N+5))
    out=T*coeff
    assert out[:N-1,0]==s.zeros(N-1,1)
    h=s.expand(sum(out[N-1+i]*x**m[0]*y**m[1]*z**m[2] for i,m in enumerate(obj['lowerexp'])))
    print('harmonic chi z-dependent remainder',s.factor(h-h.subs(z,0)),flush=True)
    assert s.diff(h,z)==0
print('PASS: two harmonic chi leading modes lift at shear=0, curvature!=0; kernel>=7',flush=True)
