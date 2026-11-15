"""Exact finite-field tangent calculation at Lemma E's MHS point.

First impose M14's F1 on (n,u), then add a completely general amplitude beta:
div(beta*n)=0, u(beta)=0, curl(curl B cross B)=0, u.(curl B cross B)=0.
The last two conditions give a local pressure constant on the QS surfaces.
No C,D profiles are fixed. Degree cutoffs are documented in tangent.md.
All artifacts are inside swarm/X4/runs. Usage: mhs_tangent.py M [L=5].
Prime selected through M8_PRIME, inherited by the imported arithmetic.
"""
import json
import os
import sys
import time
from fractions import Fraction
from pathlib import Path
import numpy as np

sys.path.insert(0, 'swarm/M14')
from tj import S3, Jet, Rows, Cols, P, inv_mod, jacobian, residual, kernel, rank, rref
from zj import monos, q
from finite_linalg import kernel,rank,rref

OUT = Path('swarm/X4/runs')

def dot(a,b):
    return sum((x*y for x,y in zip(a,b)), 0)

def cross(a,b):
    return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]

def curl(a):
    return [a[(i+2)%3].d((i+1)%3)-a[(i+1)%3].d((i+2)%3) for i in range(3)]

def div(a):
    return sum((a[i].d(i) for i in range(3)),0)

def grad(a):
    return [a.d(i) for i in range(3)]

def series_log_unit(a):
    assert a.a[0,0,0]==1
    w=a-1
    out=S3.const(0,a.n)
    term=S3.const(1,a.n)
    for i in range(1,a.n+1):
        term=term*w
        out=out+term*((1 if i%2 else -1)*inv_mod(i))
    return out

def series_atan_zero(a):
    assert a.a[0,0,0]==0
    out=S3.const(0,a.n)
    term=a
    square=a*a
    for i in range(1,a.n+1,2):
        out=out+term*((1 if i%4==1 else -1)*inv_mod(i))
        term=term*square
    return out

def base(N):
    x=S3.var(0,N)+1
    y=S3.var(1,N)
    z=S3.var(2,N)
    r=(x*x+y*y).sqrt(1)
    ri=r.inv()
    phi=series_atan_zero(y*x.inv())
    lr=series_log_unit(r)
    L=phi+lr+q(Fraction(-3,4))
    B=[-y*ri,x*ri,r*L]
    # Closed expression avoids losing a degree through curl of a truncated B.
    J=[x*ri+y*ri*(L+1),y*ri-x*ri*(L+1),ri]
    beta=(dot(B,B)).sqrt(q(Fraction(5,4)))
    bi=beta.inv()
    pair=Jet(N)
    pair.u=[-a for a in J]
    pair.n=[a*bi for a in B]
    pressure=z-lr-r*r*L*L*inv_mod(2)+q(Fraction(9,32))
    return pair,beta,B,J,pressure

def mdot(A,B):
    """Exact matrix product without int64 overflow, including at the larger prime."""
    shape=(A.shape[0],)+B.shape[1:]
    out=np.zeros(shape,dtype=np.int64)
    for k in range(0,A.shape[1],256):
        out=(out+A[:,k:k+256]@B[k:k+256])%P
    return out

class MHS:
    def __init__(self,M,pair,beta,B,J,p):
        self.M=M
        self.pair,self.beta,self.B,self.J=pair,beta,B,J
        self.gb=grad(beta)
        self.force=cross(J,B)
        self.mi=monos(M-1)
        self.mc=monos(M-2)
        self.ix=tuple(np.array(self.mi).T)
        self.ic=tuple(np.array(self.mc).T)
        # Order: divB, u(beta), 3 curl-force components, u(force).
        self.nrow=3*len(self.mi)+3*len(self.mc)

    def extract(self,di,ub,cf,uf):
        return np.concatenate([di.a[self.ix],ub.a[self.ix]]+
                              [v.a[self.ic] for v in cf]+[uf.a[self.ix]])%P

    def linear(self,dpair,dbeta):
        # Put the z-independent base coefficient on the left of each product.
        dB=[self.beta*dpair.n[i]+self.pair.n[i]*dbeta for i in range(3)]
        dJ=curl(dB)
        dforce=[a+b for a,b in zip(cross(self.J,dB),[-v for v in cross(self.B,dJ)])]
        dub=dot(self.pair.u,grad(dbeta))+dot(self.gb,dpair.u)
        duf=dot(self.pair.u,dforce)+dot(self.force,dpair.u)
        return self.extract(div(dB),dub,curl(dforce),duf),dB

    def full(self,pair,beta):
        B=[beta*n for n in pair.n]
        force=cross(curl(B),B)
        return self.extract(div(B),dot(pair.u,grad(beta)),curl(force),dot(pair.u,force))

def lie_field(v,a,w,N):
    x=[S3.var(i,N) for i in range(3)]
    eta=[S3.const(a[i],N)+x[(i+2)%3]*w[(i+1)%3]-x[(i+1)%3]*w[(i+2)%3] for i in range(3)]
    return [dot(eta,grad(v[i]))-v[(i+2)%3]*w[(i+1)%3]+v[(i+1)%3]*w[(i+2)%3] for i in range(3)]

def main():
    M=int(sys.argv[1])
    L=int(sys.argv[2]) if len(sys.argv)>2 else min(5,M-2)
    N=M+3
    OUT.mkdir(exist_ok=True)
    t0=time.monotonic()
    pair,beta,B,J,p=base(N)
    rows=Rows(range(M+1))
    cols=Cols([-1]+list(range(M+1)))
    print('prime',P,'M',M,'L',L,'F1 shape',rows.n,cols.n,flush=True)
    assert not np.any(residual(pair,rows))
    mhs=MHS(M,pair,beta,B,J,p)
    assert not np.any(mhs.full(pair,beta))
    force_res=[a-b for a,b in zip(cross(J,B),grad(p))]
    assert all(not np.any(a.a[S3.mask(N)&(np.indices(a.a.shape).sum(axis=0)<=M)]) for a in force_res)
    print('base F1, MHS, force-gradient residuals zero',flush=True)
    fK=OUT/f'f1_kernel_M{M}_p{P}.npz'
    if fK.exists():
        K=np.load(fK)['K']
    else:
        mat=jacobian(pair,rows,cols)
        K=kernel(mat)
        np.savez_compressed(fK,K=K)
        del mat
    print('F1 kernel',K.shape,'elapsed',round(time.monotonic()-t0,2),flush=True)
    nlow=Cols([-1]+list(range(L+1))).n
    print('F1 low tangent dimension',rank(K[:nlow]),flush=True)
    bm=monos(M)
    count=K.shape[1]+len(bm)
    H=np.zeros((mhs.nrow,count),dtype=np.int64)
    bl=monos(L)
    ibl=tuple(np.array(bl).T)
    out_low=np.zeros((nlow+len(bl),count),dtype=np.int64)
    out_low[:nlow,:K.shape[1]]=K[:nlow]
    # Keep physical B variations for the symmetry test, independently of u/n gauge.
    bphys=np.zeros((3*len(bl),count),dtype=np.int64)
    zero=S3.const(0,N)
    for j in range(count):
        dpair=Jet(N)
        dbeta=S3.const(0,N)
        if j<K.shape[1]:
            cols.write(dpair,K[:,j])
        else:
            m=bm[j-K.shape[1]]
            dbeta.a[m]=1
            if sum(m)<=L:
                out_low[nlow+bl.index(m),j]=1
        H[:,j],dB=mhs.linear(dpair,dbeta)
        bphys[:,j]=np.concatenate([v.a[ibl] for v in dB])
        if j%100==0:
            print('amplitude/force columns',j,'of',count,'elapsed',round(time.monotonic()-t0,1),flush=True)
    print('MHS correction matrix',H.shape,flush=True)
    Q=kernel(H)
    T=mdot(out_low,Q)
    Tb=mdot(bphys,Q)
    dim=rank(T)
    bdim=rank(Tb)
    print('MHS kernel',Q.shape[1],'low full tangent',dim,'low B tangent',bdim,flush=True)
    # A tangent B preserves a deformation of the unique base Killing symmetry iff
    # partial_z(dB)+L_eta B=0 for some Euclidean Killing eta.
    lower=monos(L-1)
    bindex={m:i for i,m in enumerate(bl)}
    D=np.zeros((3*len(lower),count),dtype=np.int64)
    for c in range(3):
        for i,m in enumerate(lower):
            mm=(m[0],m[1],m[2]+1)
            D[c*len(lower)+i]=bphys[c*len(bl)+bindex[mm]]*(m[2]+1)%P
    D=mdot(D,Q)
    ilower=tuple(np.array(lower).T)
    E=[]
    for j in range(6):
        a=[0]*3;w=[0]*3
        (a if j<3 else w)[j%3]=1
        v=lie_field(B,a,w,N)
        E.append(np.concatenate([vi.a[ilower] for vi in v]))
    E=np.array(E,dtype=np.int64).T
    erank=rank(E)
    breaking=rank(np.hstack([E,D]))-erank
    print('Killing image rank',erank,'symmetry-breaking tangent dimension',breaking,flush=True)
    dims=[]
    for d in range(L+1):
        inds=[i for i,(_,_,m) in enumerate(cols.items[:nlow]) if sum(m)<=(d+1 if cols.items[i][0]=='u' else d)]
        inds += [nlow+i for i,m in enumerate(bl) if sum(m)<=d]
        dims.append(rank(T[inds]))
    ans=dict(prime=P,M=M,L=L,F1_kernel=K.shape[1],MHS_kernel=Q.shape[1],
             low_tangent=dim,low_B_tangent=bdim,Killing_image_rank=erank,
             symmetry_breaking=breaking,projected_dimensions=dims,
             elapsed=time.monotonic()-t0)
    print(json.dumps(ans),flush=True)
    (OUT/f'tangent_M{M}_p{P}.json').write_text(json.dumps(ans,indent=2)+'\n')
    np.savez_compressed(OUT/f'mhs_kernel_M{M}_p{P}.npz',Q=Q,T=T,Tb=Tb,H=H)

if __name__=='__main__':
    main()
