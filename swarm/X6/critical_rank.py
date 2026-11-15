import pickle
import sympy as s
from reduced_top import *
obj=pickle.load(open('swarm/X6/runs/top_N6.pkl','rb')); T=obj['T'].subs({a:0,b:0});N=6
# harmonic chi vectors, with the chi basis ordering from reduced_top.
w=s.Poly((x+s.I*y)**(N+1),x,y)
for fn in (s.re,s.im):
    ch=s.expand(sum(fn(v)*x**i*y**j for (i,j),v in w.terms()))
    coeff=s.Matrix([s.Poly(ch,x,y).coeff_monomial(x**j*y**(N+1-j)) for j in range(N+2)]+[0,0]+[0]*(N+5))
    out=T*coeff
    h=sum(out[N-1+i]*x**m[0]*y**m[1]*z**m[2] for i,m in enumerate(obj['lowerexp']))
    print('harmonic chi compatibility z powers',s.Poly(h,z).degree(),'Laplacian',s.factor(lap(h)),flush=True)
    assert s.diff(h,z)==0 and lap(h)==0
print('PASS: two harmonic-chi leading modes lift when curvature=0 and shear!=0; kernel>=11',flush=True)
