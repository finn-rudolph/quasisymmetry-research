"""Initial constraints to quadratic order at a generic H1 point."""
from hnormal import *
def h1(N=9,pt=1,full=0):
 q=Normal();q.prepare(1,2,bool(full))
 F=list(q.iterate(N))
 M=q.matrix(F,pt)
 piv=[0,1,2,3,5]
 cols=[4]+([6] if full else [])
 Z=M[:,piv]
 print('det',Z[:5,:].det(method='domain-ge'),flush=True)
 X=-(Z[:5,:].inv(method='DM')*M[:5,cols]).applyfunc(sp.expand)
 if full:
    c=sp.Symbol('c');V=X*sp.Matrix([1,c])
 else:
    c=0;V=X
 assert (Z*X+M[:,cols]).applyfunc(sp.expand).is_zero_matrix
 print('velocity',V,flush=True)
 env=dict(J=sp.I,u=pt,z=sp.Rational(1,1+4*pt),c=c,y=1,ni=1/sp.Symbol('n'))
 env.update({q.cols[j]:V[i] for i,j in enumerate(piv)})
 rhs=[]
 for f in F:
    h=expr(q,q.parts(f)[2],env)
    rhs.append(sp.expand(h))
    print('count',len(sp.Add.make_args(rhs[-1])),flush=True)
 h=-(Z[:5,:].inv(method='DM')*sp.Matrix(rhs[:5])).applyfunc(sp.expand)
 rem=(Z*h+sp.Matrix(rhs)).applyfunc(sp.expand)
 print('w coeff',sp.factor(h[-1]),flush=True)
 for i,f in enumerate(rem[5:]):
    print("resid",i,sp.factor(f),flush=True)
 return q,V,h,rem
if __name__=='__main__':h1(*map(int,sys.argv[1:]))
