"""Exact-mod pressure screw-incidence curvature with all cubic terms retained.

Six coefficients (h degree<=2, epsilon degree<=1), independent polynomial
substitution. Only X22 outputs. Finite-stage evidence, not an analytic theorem.
"""
import argparse,json,time,hashlib,sys
from pathlib import Path
import numpy as np
from flint import nmod_mat
from pressure_modular_ad import translation_seed,ad_fields,jacobian,ns

def rank(A,p):return nmod_mat(A.tolist(),p).rank()

def solve(A,b,p):
    rr,r=nmod_mat(np.column_stack((A,b)).tolist(),p).rref();n=A.shape[1]
    x=np.zeros(n,dtype=np.int64)
    for i in range(r):
        j=next(k for k in range(n+1) if rr[i,k])
        assert j<n,'inconsistent first mode correction'
        x[j]=int(rr[i,n])
    assert not np.any((A@x-b)%p)
    return x

def symmetric_curve(S,X):
    R,p=S.R,S.p;n=R.n
    red=lambda a:np.asarray(a,dtype=np.int64)%p
    mul=R.mul;zero=R.zero;one=zero();one[0]=1
    x=zero();x[R.idx[(1,0,0)]]=1
    y=zero();y[R.idx[(0,1,0)]]=1
    z=zero();z[R.idx[(0,0,1)]]=1
    rad2=red(mul(x,x)+mul(y,y));z2=mul(z,z)
    # At mu=1, Bz=1+s; this avoids reassembling inverse-Gaussian coefficients.
    _,B,_,_=S.unpack(X);s=red(B[2]-one)
    # B has degree L-1; recover the missing degree-L scalar s directly.
    sys.path.insert(0,'swarm/X17')
    from gaussian import series,holpoly
    w,_,_=series(S.L);wp=holpoly(w)
    from pressure_scan import scalar
    s=one.copy()
    for m,coef in wp.items():
        if m in R.idx:s[R.idx[m]]=(s[R.idx[m]]-scalar(coef[1],p))%p
    rot=lambda a:red(-mul(y,R.d(a,0))+mul(x,R.d(a,1)))
    Ts=rot(s);T2s=rot(Ts);I=red(one+s)
    rhs=red(-T2s+2*(mul(x,R.d(s,0))+mul(y,R.d(s,1)))+mul(rad2,I))
    f2=zero()
    for b in range(S.L-1):
        for a in range(S.L-b-1):
            v=(int(rhs[R.idx[(a,b,0)]])-(a+2)*(a+1)*int(f2[R.idx[(a+2,b,0)]]))%p
            f2[R.idx[(a,b+2,0)]]=v*pow((b+2)*(b+1),-1,p)%p
    low=[i for i,m in enumerate(R.mons) if sum(m)<=S.L-2]
    assert not np.any(red(R.d(R.d(f2,0),0)+R.d(R.d(f2,1),1)-rhs)[low])
    inv2=pow(2,-1,p)
    psi=[s,red(-mul(z,Ts)),red(f2+inv2*mul(z2,T2s))]
    def hm(a,b):return [red(sum((mul(a[j],b[k-j]) for j in range(k+1)),zero())) for k in range(3)]
    def ha(a,b):return [red(a[i]+b[i]) for i in range(3)]
    K=[[zero(),red(-y),zero()],[zero(),x,zero()],[one,zero(),zero()]]
    psig=[[R.d(psi[j],i) for j in range(3)] for i in range(3)]
    Is=psi.copy();Is[0]=red(Is[0]+one)
    ellinv=[one,zero(),red(-rad2)]
    Bs=[]
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        cross=[red(a-b) for a,b in zip(hm(K[j],psig[k]),hm(K[k],psig[j]))]
        Bs.append(hm(ellinv,ha(cross,hm(Is,K[i]))))
    Ps=hm([one,2*one,zero()],[red((one if j==0 else zero())-a)*inv2%p for j,a in enumerate(hm(Is,Is))])
    coeff=[]
    for j in range(3):
        assert Ps[j][0]==0
        cv=np.zeros(S.L+1,dtype=np.int64);dv=cv.copy()
        if j==0:cv[0]=p-1;cv[1]=2;dv[0]=1
        if j==1:cv[0]=p-2
        coeff.append(S.pack(Ps[j],[b[j] for b in Bs],cv,dv))
    assert not np.any(red(coeff[0]-X))
    return coeff[1],coeff[2]

def evaluate(S,coeff):
    """coeff[h-degree,epsilon-degree,unknown]; E coefficients same axes."""
    R,p=S.R,S.p
    def zero():return np.zeros((3,2,R.n),dtype=np.int64)
    def add(a,b):return (a+b)%p
    def sub(a,b):return (a-b)%p
    def mul(a,b):
        out=zero()
        for i in range(3):
            for j in range(2):
                for k in range(i+1):
                    for l in range(j+1):out[i,j]=(out[i,j]+R.mul(a[k,l],b[i-k,j-l]))%p
        return out
    def der(a,k):return np.asarray([[R.d(a[i,j],k) for j in range(2)] for i in range(3)])
    def dot(a,b):
        out=zero()
        for k in range(3):out=add(out,mul(a[k],b[k]))
        return out
    def var(name,comp=0,profile=None):
        out=zero();ii,mm=S._csel[(name,comp)]
        if profile is None:out[:,:,mm]=coeff[:,:,ii]
        else:
            col=ii[np.flatnonzero(mm==profile)[0]];out[:,:,0]=coeff[:,:,col]
        return out
    pp=var('p');B=[var('B',k) for k in range(3)]
    C=zero();D=zero();pw=zero();pw[0,0,0]=1
    for k in range(S.L):
        C=add(C,mul(var('c',profile=k),pw))
        if k<S.L-1:D=add(D,mul(var('d',profile=k),pw))
        pw=mul(pw,pp)
    gp=[der(pp,k) for k in range(3)];F=dot(B,B)
    H=[add(mul(C,B[k]),sub(mul(gp[(k+1)%3],B[(k+2)%3]),mul(gp[(k+2)%3],B[(k+1)%3]))) for k in range(3)]
    J=[sub(der(B[(k+2)%3],(k+1)%3),der(B[(k+1)%3],(k+2)%3)) for k in range(3)]
    E1=[add(mul(F,add(J[k],mul(D,B[k]))),H[k]) for k in range(3)]
    E2=add(add(der(B[0],0),der(B[1],1)),der(B[2],2));E3=dot(B,gp);Q=dot(H,[der(F,k) for k in range(3)])
    out=np.zeros((3,2,S.neq),dtype=np.int64)
    for name,comp,val in [('E1',k,E1[k]) for k in range(3)]+[('E2',0,E2),('E3',0,E3),('Q',0,Q)]:
        ii,mm=S._rsel[(name,comp)];out[:,:,ii]=val[:,:,mm]
    return out

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--level',type=int,default=11);ap.add_argument('--primes',default='32003,32009');args=ap.parse_args();records=[]
    for p in map(int,args.primes.split(',')):
        start=time.time();S,X=translation_seed(args.level,p);t,s2=symmetric_curve(S,X)
        cc=np.zeros((3,2,S.nunk),dtype=np.int64);cc[:,0]=np.asarray([X,t,s2])
        base=evaluate(S,cc);assert not np.any(base),'symmetric screw curve does not solve to order2'
        print('symmetric curve all equations verified',args.level,p,round(time.time()-start,3),flush=True)
        A=jacobian(S,X,cleared=True);N=ns(A,p);rankA=S.nunk-N.shape[1]
        out,strain,_=ad_fields(S,X,N);assert not np.any(out[0]) and not np.any(out[1])
        assert rank(strain,p)==1
        T=N@ns(strain,p)%p;k=next(j for j in range(N.shape[1]) if np.any(strain[:,j]));e=N[:,k]
        out2,_,_=ad_fields(S,X,np.column_stack((T,e,t)),e)
        mixed=out2[3][:,:T.shape[1]];pure=out2[3][:,T.shape[1]]*pow(2,-1,p)%p;Het=out2[3][:,-1]
        e1=solve(A,(-Het)%p,p)
        cc[0,1]=e;cc[1,1]=e1;allcoef=evaluate(S,cc)
        assert not np.any(allcoef[:,0]);assert not np.any(allcoef[:2,1]);Rcol=allcoef[2,1]
        M=np.column_stack((A,mixed));M1=np.column_stack((M,pure));M2=np.column_stack((M1,Rcol))
        rec=dict(case='translation',L=args.level,prime=p,arithmetic='exact mod p',jacobian_rank=rankA,
                 tangent_dimension=T.shape[1],mixed_total_rank=rank(M,p),mixed_pure_total_rank=rank(M1,p),
                 mixed_pure_curvature_total_rank=rank(M2,p),symmetric_curve_order2_verified=True,
                 first_mode_correction_verified=True,all_cubic_terms_included=True,
                 seconds=round(time.time()-start,3))
        records.append(rec);print(json.dumps(rec),flush=True)
        Path(f'swarm/X22/runs/pressure_screw_curvature_L{args.level}.json').write_text(json.dumps(records,indent=2)+'\n')
        np.savez_compressed(f'swarm/X22/runs/pressure_screw_curvature_L{args.level}_p{p}.npz',t=t,s2=s2,e=e,e1=e1,curvature=Rcol)

if __name__=='__main__':main()
