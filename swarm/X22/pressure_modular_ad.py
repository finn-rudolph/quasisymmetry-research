"""Exact modular mixed Hessians, using independent second-order AD.

Polynomial equations F*E1,E2,E3,F*Q are equivalent on F0!=0.
Modular strict mixed/pure ranks are not silently promoted to Q conclusions.
"""
import argparse,hashlib,json,time
from pathlib import Path
import sys
sys.path.insert(0, 'swarm/X20')
import numpy as np
from scipy.sparse import csr_matrix
from flint import nmod_mat
from exceptional_seeds import rotation_seed,translation_seed
from pressure_scan import jacobian,diagnostics,pivots


def ns(A,p):
    M=nmod_mat(A.tolist(),p);V,k=M.nullspace()
    return np.array([[int(V[i,j]) for j in range(k)] for i in range(M.ncols())],dtype=np.int64)


def ad_fields(S,X,W,e=None,full_gradient=False):
    """Fields as (value, gradient[W], direction[e], mixed Hessian[e,W])."""
    R,p=S.R,S.p;n=R.n;q=W.shape[1]
    if e is None:e=np.zeros_like(X)
    def zero():return (R.zero(),np.zeros((n,q),dtype=np.int64),R.zero(),np.zeros((n,q),dtype=np.int64))
    def plus(a,b):return tuple((x+y)%p for x,y in zip(a,b))
    def minus(a,b):return tuple((x-y)%p for x,y in zip(a,b))
    def matmul(a,V):
        nz=a[R.I]!=0
        return np.asarray(csr_matrix((a[R.I[nz]],(R.K[nz],R.J[nz])),shape=(n,n))@V)%p
    def mul(a,b):
        return (R.mul(a[0],b[0]),(matmul(a[0],b[1])+matmul(b[0],a[1]))%p,
                (R.mul(a[2],b[0])+R.mul(a[0],b[2]))%p,
                (matmul(a[0],b[3])+matmul(b[0],a[3])+matmul(a[2],b[1])+matmul(b[2],a[1]))%p)
    def der(a,k):
        def dmat(V):
            out=np.zeros_like(V);out[R.ddst[k]]=V[R.dsrc[k]]*R.dfac[k][:,None]
            return out%p
        return R.d(a[0],k),dmat(a[1]),R.d(a[2],k),dmat(a[3])
    def dot(a,b):
        out=zero()
        for k in range(3):out=plus(out,mul(a[k],b[k]))
        return out
    def cross(a,b):return [minus(mul(a[(k+1)%3],b[(k+2)%3]),mul(a[(k+2)%3],b[(k+1)%3])) for k in range(3)]
    def var(name,comp=0,profile=None):
        out=zero();ii,mm=S._csel[(name,comp)]
        if profile is not None:
            col=ii[np.flatnonzero(mm==profile)[0]]
            out[0][0]=X[col];out[1][0]=W[col];out[2][0]=e[col]
        else:
            out[0][mm]=X[ii];out[1][mm]=W[ii];out[2][mm]=e[ii]
        return out
    pp=var('p');B=[var('B',k) for k in range(3)]
    one=zero();one[0][0]=1
    C=zero();D=zero();Cp=zero();pw=one
    for k in range(S.L):
        c=var('c',profile=k);C=plus(C,mul(c,pw))
        if k<S.L-1:D=plus(D,mul(var('d',profile=k),pw))
        if k<S.L-1:
            cnext=var('c',profile=k+1);cnext=tuple((k+1)*v%p for v in cnext)
            Cp=plus(Cp,mul(cnext,pw))
        pw=mul(pw,pp)
    gp=[der(pp,k) for k in range(3)];F=dot(B,B)
    H=[plus(mul(C,B[k]),cross(gp,B)[k]) for k in range(3)]
    J=[minus(der(B[(k+2)%3],(k+1)%3),der(B[(k+1)%3],(k+2)%3)) for k in range(3)]
    E1=[plus(mul(F,plus(J[k],mul(D,B[k]))),H[k]) for k in range(3)]
    E2=plus(plus(der(B[0],0),der(B[1],1)),der(B[2],2))
    E3=dot(B,gp);Q=dot(H,[der(F,k) for k in range(3)])
    out=[np.zeros((S.neq,)+(q,) if k in (1,3) else (S.neq,),dtype=np.int64) for k in range(4)]
    for k in range(3):
        ii,mm=S._rsel[('E1',k)]
        for j in range(4):out[j][ii]=E1[k][j][mm]
    for name,v in [('E2',E2),('E3',E3),('Q',Q)]:
        ii,mm=S._rsel[(name,0)]
        for j in range(4):out[j][ii]=v[j][mm]
    # At a solution use polynomial tensor C F*(2Su-beta(u⊗gp+gp⊗u)).
    # u=H/F: 2C F^2 Su = C F*(DH+DH^T)-C*(H⊗dF+dF⊗H).
    # subtract F*(Cp-D)*(H⊗gp+gp⊗H). Only its derivative on tangent is needed.
    strain=[];gF=[der(F,k) for k in range(3)]
    if full_gradient:
        for i in range(3):
            for j in range(3):
                first=mul(mul(C,F),der(H[i],j))
                second=mul(C,mul(H[i],gF[j]))
                third=mul(mul(F,minus(Cp,D)),mul(H[i],gp[j]))
                strain.append(minus(minus(first,second),third))
        return out,np.asarray([a[1][0] for a in strain]),dict(F=F,H=H)
    for i,j in [(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]:
        first=mul(mul(C,F),plus(der(H[i],j),der(H[j],i)))
        second=mul(C,plus(mul(H[i],gF[j]),mul(H[j],gF[i])))
        third=mul(mul(F,minus(Cp,D)),plus(mul(H[i],gp[j]),mul(H[j],gp[i])))
        strain.append(minus(minus(first,second),third))
    return out,np.asarray([a[1][0] for a in strain]),dict(F=F,H=H)


def cert(A,p):
    cols=pivots(nmod_mat(A.tolist(),p));rows=pivots(nmod_mat(A[:,cols].T.tolist(),p))
    det=int(nmod_mat(A[np.ix_(rows,cols)].tolist(),p).det());assert det
    return dict(rank=len(cols),rows=rows,columns=cols,determinant_residue=det,
                matrix_sha256=hashlib.sha256(A.astype('<i8').tobytes()).hexdigest())


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--level',type=int,default=10)
    ap.add_argument('--primes',default='32003,32009');ap.add_argument('--cases',default='rotation,translation')
    args=ap.parse_args();records=[]
    for name in args.cases.split(','):
        for p in map(int,args.primes.split(',')):
            start=time.time();S,X=(rotation_seed if name=='rotation' else translation_seed)(args.level,p)
            A=jacobian(S,X,cleared=True);N=ns(A,p)
            out,strain,_=ad_fields(S,X,N)
            assert not np.any(out[0]) and not np.any(out[1])
            sn=nmod_mat(strain.tolist(),p).rank();assert sn==1,sn
            T=(N@ns(strain,p))%p
            k=next(i for i in range(N.shape[1]) if np.any(strain[:,i]));e=N[:,k]
            out2,_,_=ad_fields(S,X,np.column_stack((T,e)),e)
            assert not np.any(out2[0]) and not np.any(out2[1]) and not np.any(out2[2])
            mixed=out2[3][:,:-1];pure=out2[3][:,-1:]
            rank=nmod_mat(A.tolist(),p).rank()
            r1=nmod_mat(np.column_stack((A,pure)).tolist(),p).rank()
            rm=nmod_mat(np.column_stack((A,mixed)).tolist(),p).rank()
            allmat=np.column_stack((A,mixed,pure));ra=cert(allmat,p)
            rec=dict(case=name,L=args.level,prime=p,rank=rank,nullity=N.shape[1],
                     normalized_base_strain_rank=sn,tangent_dimension=T.shape[1],
                     pure_augmented_rank=r1,mixed_augmented_rank=rm,
                     mixed_pure_augmented_rank=ra['rank'],certificate=ra,
                     mode_column=k,mode=[int(x) for x in e],
                     seconds=round(time.time()-start,3))
            records.append(rec)
            print(json.dumps({k:v for k,v in rec.items() if k not in ('certificate','mode')}),flush=True)
            Path(f'swarm/X22/runs/quadratic_modular_L{args.level}.json').write_text(json.dumps(records,indent=2)+'\n')

if __name__=='__main__':main()
