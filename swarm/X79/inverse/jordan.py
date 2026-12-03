"""Zero-angular Jordan source with axial rotation, alpha=1, fixed normalized geometry.

R0=1, w=W/d, ell=w_xx, b=w_xy, w_yy=1, g=d^2. The variables A,Z
are shifted components as in axis.md. A single polynomial system retains
all free profiles and Cauchy coefficients on this slice. No ansatz on w
or on the meridional mode. Run via swarm/sw run X79.
"""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
from math import comb

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"axis"))
from design import Poly, mon, compose, inverse_radius
from higher import setup

def poisson(m, source):
    """Delta inverse with zero radial Cauchy data, for source of degree m-2."""
    top=Poly()
    for j in range(m-1):
        i=m-2-j
        top+=mon(Poly.scalar(source.get((i,j),0)-(i+2)*(i+1)*top.get((i+2,j),0))/((j+2)*(j+1)),
                 i,j+2)
    return top

def power(poly,k):
    result=mon(1)
    for _ in range(k):result=result*poly
    return result

def frame(m,ell,b,h):
    Poly.scalar=staticmethod(Q)
    Poly.degree=m
    w=mon(ell/2,2)+mon(b,1,1)+mon(Q(1,2),0,2)
    x=mon(1,1)
    k=(m-2)//2
    source=-power(w,k)
    if m%2:source=2*x*source
    wh=[Poly({(m-j,j): Q((-1)**(j//2)*comb(m,j)) for j in range(0,m+1,2)}),
        Poly({(m-j,j): Q((-1)**(j//2)*comb(m,j),m) for j in range(1,m+1,2)}),
        Poly(),poisson(m,source)]
    def op(w):
        return 2*(w.dy().dy()-w.dx().dx()+h*w.dx().dy())
    col=[op(poly) for poly in wh]
    col[2]=mon((m-1)*m*b,m-2)+mon((m-1)*(m-2),m-3,1)
    # Echelon with identity block tracks row combinations over the rationals.
    K=m-1
    mat=[[p.get((m-2-i,i),Q(0)) for p in col]+[Q(i==j) for j in range(K)] for i in range(K)]
    piv=[]
    for j in range(4):
        i=len(piv)
        z=next((r for r in range(i,K) if mat[r][j]),None)
        if z is None:continue
        mat[i],mat[z]=mat[z],mat[i]
        v=mat[i][j]
        mat[i]=[q/v for q in mat[i]]
        for r in range(K):
            if r!=i and mat[r][j]:
                v=mat[r][j]
                mat[r]=[q-v*p for q,p in zip(mat[r],mat[i])]
        piv.append(j)
    return wh,mat,piv


def make(n,ell,b,h,prime,output=None):
    data={m:frame(m,ell,b,h) for m in range(3,n+1)}
    labels=['f','e','h','p']
    free=[(m,j) for m in data for j in range(4) if j not in data[m][2]]
    names=['g']+[labels[j]+str(m) for m,j in free]
    cast,gens=setup(names,prime)
    Poly.scalar=staticmethod(cast)
    G=gens[0]
    controls=dict(zip(free,gens[1:]))
    w=mon(ell/2,2)+mon(b,1,1)+mon(Q(1,2),0,2)
    A=Poly()
    Z=mon(h,1)
    beta=cast(h*b+1-ell)
    S=[cast(0)]*(n+1); V=S.copy()
    S[0]=cast(-ell-1)
    polynomials=[]
    print(json.dumps(dict(ell=str(ell),b=str(b),h=str(h),characteristic=prime,names=names)),flush=True)
    for m,(wh,rows,piv) in data.items():
        Poly.degree=m
        R=mon(1)+mon(1,1)
        Ri=inverse_radius()
        q,r=w.dx(),w.dy()
        slope=(q*q+r*r)*G
        source=(Ri*q-compose(S,w)*(1+slope)-compose(V,w)*(R*R-1-slope)).hom(m-2)
        w+=poisson(m,source)
        q,r=w.dx(),w.dy()
        A+=(R*(r*r*(A.dx()-1)-q*r*(A.dy()+Z.dx())+q*q*(Z.dy()+1))*G).hom(m-1)
        Z+=(-A.dx()-Ri*A).hom(m-2).int_y()
        def closure():
            q,r=w.dx(),w.dy()
            tx=Ri*(q*(A.dy()+Z.dx())-2*r*(A.dx()-1))
            ty=Ri*(-r*(A.dy()+Z.dx())+2*q*(Z.dy()+1))-Ri*Ri*beta
            return (tx.dy()-ty.dx()).hom(m-2)
        before=closure()
        res=[before.get((m-2-j,j),cast(0)) for j in range(m-1)]
        ans=[controls.get((m,j),cast(0)) for j in range(4)]
        row_rhs=[]
        for row in rows:
            row_rhs.append(-sum((v*cast(c) for v,c in zip(res,row[4:]) if c),cast(0)))
        for i,j in enumerate(piv):
            ans[j]=row_rhs[i]-sum((ans[k]*cast(rows[i][k]) for k in range(4)
                                  if k not in piv and rows[i][k]),cast(0))
        for j in (0,1,3):
            for (i,k),v in wh[j].items():w+=mon(ans[j]*cast(v),i,k)
        Z+=mon(ans[2],m-1)
        k=(m-2)//2
        (V if m%2 else S)[k]=ans[3]
        after=closure()
        res=[after.get((m-2-j,j),cast(0)) for j in range(m-1)]
        defects=[]
        for i,row in enumerate(rows):
            v=sum((v*cast(c) for v,c in zip(res,row[4:]) if c),cast(0))
            if i<len(piv):assert not v
            else:
                assert v==-row_rhs[i]
                if v: defects.append(v)
        polynomials.extend(defects)
        print(json.dumps(dict(m=m,pivots=[labels[i] for i in piv],defects=[
            dict(terms=len(v),degree=int(v.total_degree()),factor=str(v.factor()) if m<=4 else None)
            for v in defects])),flush=True)
    if output:
        from qslib.msolve import write_input
        assert prime
        # V0 is an explicit nonzero condition. The first two Taylor slots fix
        # both new harmonic data at m=3, so V0 remains a free parameter.
        guard=G*controls[3,3]
        write_input(Path(output),polynomials,prime,variables=names,guards=[guard],guard_weight=4)
    print('PASS',flush=True)
    return names,polynomials

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--n',type=int,default=10)
    ap.add_argument('--ell',type=Q,default=Q(1))
    ap.add_argument('--b',type=Q,default=Q(0))
    ap.add_argument('--h',type=Q,default=Q(0))
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--output')
    arg=ap.parse_args()
    make(arg.n,arg.ell,arg.b,arg.h,arg.prime,arg.output)
