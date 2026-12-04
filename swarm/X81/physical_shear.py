"""Physical-flux version of the inverse invariant-shear recursion, including a Jacobi check."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import sys

from round_shear import NAMES
from higher import setup,columns
from design import Poly,mon,compose,inverse_radius

def extend(W,A,Z,C,V,m,f,p,g,cast,check=False):
    n=m+1
    Poly.degree=n
    C,V=list(C),list(V)
    if m%2:C[(m-1)//2]=p
    else:V[(m-2)//2]=p
    R=mon(1)+mon(1,1)
    ri=inverse_radius()
    deltaR=mon(2,1)+mon(1,2)
    force=(ri*W.dx()-compose(C,W)-deltaR*compose(V,W)).hom(n-2)
    top=mon(f,n)
    for j in range(0,n-1,2):
        i=n-2-j
        val=force.get((i,j),cast(0))-(i+2)*(i+1)*top.get((i+2,j),cast(0))
        top+=mon(val/((j+2)*(j+1)),i,j+2)
    W+=top
    J=[cast(0)]+[2*(c-v)/(k+1) for k,(c,v) in enumerate(zip(C,V))]
    q,r=W.dx(),W.dy()
    Qm=r*r*A.dx()-q*r*(A.dy()+Z.dx())+q*q*Z.dy()
    A+=((R*Qm-compose(J,W)*A)*g).hom(m)
    Z+=(-A.dx()-ri*A).hom(m-1).int_y()
    twistR=q*(A.dy()+Z.dx())-2*r*A.dx()
    twistZ=-r*(A.dy()+Z.dx())+2*q*Z.dy()
    cur=(twistR.dy()-twistZ.dx()+ri*(twistZ+2*compose([c-v for c,v in zip(C,V)],W)*A)).hom(m-1)
    if check:
        # This projection checks the independent GS Jacobi equation, not a
        # second differentiation of the twist equation.
        h=A*q+Z*r
        cj=[i*C[i] for i in range(1,len(C))]
        vj=[i*V[i] for i in range(1,len(V))]
        jac=(h.dx().dx()+h.dy().dy()-ri*h.dx()+
            (compose(cj,W)+deltaR*compose(vj,W))*h).hom(m-1)
        assert not (cur-jac),(m,cur-jac)
    return W,A,Z,C,V,cur

def make(n,p,ell=Q(1),fixed=None,report=True,check=False,data=None):
    fixed=fixed or {}
    if data is None:
        names=[v for v in NAMES if v not in fixed]
        cast,gens=setup(names,p)
        par=dict(zip(names,gens))
        par.update((v,cast(k)) for v,k in fixed.items())
    else:
        names,cast,par=data
    g=par['g']
    init=dict(zip([(2,'f'),(2,'p'),(3,'f'),(3,'p'),(4,'p'),(5,'p')],
                  [par[x] for x in NAMES[:5]]+[g*par['c']]))
    Poly.scalar=staticmethod(cast)
    W=mon(Q(ell)/2,2)+mon(Q(1,2),0,2)
    A,Z=Poly(),mon(1,1)
    C,V=[cast(-ell-1)]+[cast(0)]*(n//2+1),[cast(0)]*(n//2+2)
    zero=cast(0)
    rows=[]
    for m in range(2,n):
        W,A,Z,C,V,cur=extend(W,A,Z,C,V,m,init.get((m,'f'),zero),init.get((m,'p'),zero),g,cast,check)
        wh,wp,h,b=columns(m,Q(ell),Q(1))
        slots={j:cur.get((m-1-j,j),zero) for j in range(1,m,2)}
        f,k=zero,zero
        if m in (4,5):f=-slots[3]*cast(1/h[3])
        if m>=6:
            det=h[3]*b[5]-h[5]*b[3]
            f=(-slots[3]*cast(b[5])+slots[5]*cast(b[3]))*cast(1/det)
            k=(slots[3]*cast(h[5])-slots[5]*cast(h[3]))*cast(1/det)
        for ww,v in ((wh,f),(wp,k)):
            for (i,j),c in ww.items():W+=mon(cast(c)*v,i,j)
        if m%2:C[(m-1)//2]+=k
        else:V[(m-2)//2]+=k
        def res(j):return slots[j]+f*cast(h.get(j,0))+k*cast(b.get(j,0))
        Z+=mon(-res(1)*cast(Q(1,m*(m-1))),m)
        info=[]
        for j in range(3,m,2):
            row=res(j)
            if j<=5:assert not row
            else:
                v=row//g
                assert v*g==row,(m,j,'g is not a factor')
                rows.append(v)
                info.append((j,len(v),int(v.total_degree()),tuple(map(int,v.degrees()))))
        if info and report:print('W',m+1,info,flush=True)
    return names,rows,par

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('n',type=int)
    ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--ell',default='1')
    ap.add_argument('--check',action='store_true')
    a=ap.parse_args()
    make(a.n,a.prime,Q(a.ell),check=a.check)
    print('PASS',flush=True)
