"""Small transverse jets of d/ds divided by x at the transported tilt."""
from unstable import Tilt
from flint import fmpq
import sympy as sy
from itertools import chain
def as_sy(q,f,env=None):
    env=env or {}
    vals=[env.get(j,sy.Symbol(j)) for j in q.names]
    return sy.Add(*(sy.Rational(int(c.p),int(c.q))*sy.Mul(*(v**int(e) for v,e in zip(vals,m) if e)) for m,c in f.to_dict().items()))
def jets(q,degree=2,N=6,fn=None):
    q.wt=dict(u=1,v=1,c=1,y=1,b=1,s=1,a=1,m=1)
    wc=q.wt.copy();wc['m']=1
    f=q.R if fn is None else fn
    f=q.cut(f,degree)
    fields={j:q.cut(f,degree) for j,f in q.field.items()}
    out=[f]
    for i in range(N):
        f=q.cut(q.D(f,fields),degree)
        out.append(f)
    return out
def transverse(N=6,Z=1,allb=False):
    q=Tilt()
    q.modes()
    F=jets(q,2,N)
    z=sy.Rational(Z) if Z else sy.Symbol('z')
    A,B,H,C,n=sy.symbols('A B H C n')
    u=(1-z*z)*A/z-2*B;v=(1-z*z)*B/z+2*A
    b=-2*A+2*z*B+((1+z*z)*H/z**2 if allb else 0)
    a=-u-2*z*v-z*b;s=-10*z*u-2*z**2*v-(1+z**2)*b
    c=(1+z*z)*C/z;y=c*n/z
    env=dict(z=z,u=u,v=v,b=b,s=s,a=a,c=c,y=y,ni=1/n)
    if 'noC' in __import__('sys').argv:env.update(c=0,y=0)
    linear=[];rhs=[]
    for f in F:
        parts=q.parts(f)
        row=[as_sy(q,parts[1].derivative(q.idx[j]),env) for j in ['a','s']]
        assert sy.expand(as_sy(q,parts[1],env))==0
        linear.append(row)
        rhs.append(as_sy(q,parts[2],env))
    M=sy.Matrix(linear)
    print('matrix',M[:3,:],flush=True)
    Y=sy.Matrix(rhs)
    for i,h in enumerate(M.T.nullspace()):
        rem=sy.factor(h.dot(Y))
        print("eq",i,rem,flush=True)
if __name__=='__main__':
 import sys
 transverse(*[int(z) for z in sys.argv[1:] if z!='noC'])
