"""Exact-Q pressure screw curvature, including all cubic substitution terms."""
import argparse,json,time
from pathlib import Path
from flint import fmpq,fmpq_mat
from pressure_arithmetic import translation_qseed,QOps,qfields,qnull,hcat,rat

def symmetric_curve(S,X):
    R=S.R;O=QOps(R);zero=O.zero;one=O.const(1);mul=O.mm
    x=zero();x[R.idx[(1,0,0)],0]=1
    y=zero();y[R.idx[(0,1,0)],0]=1
    z=zero();z[R.idx[(0,0,1)],0]=1
    rad2=mul(x,x)+mul(y,y);z2=mul(z,z)
    import sys
    sys.path.insert(0,'swarm/X17')
    from gaussian import series,holpoly
    w,_,_=series(S.L);wp=holpoly(w);s=one+zero()
    for m,c in wp.items():
        if m in R.idx:s[R.idx[m],0]-=rat(c[1])
    rot=lambda a:-mul(y,O.d(a,0))+mul(x,O.d(a,1))
    Ts=rot(s);T2s=rot(Ts);I=one+s
    rhs=-T2s+2*(mul(x,O.d(s,0))+mul(y,O.d(s,1)))+mul(rad2,I)
    f2=zero()
    for b in range(S.L-1):
        for a in range(S.L-b-1):
            v=rhs[R.idx[(a,b,0)],0]-(a+2)*(a+1)*f2[R.idx[(a+2,b,0)],0]
            f2[R.idx[(a,b+2,0)],0]=v/((b+2)*(b+1))
    check=O.d(O.d(f2,0),0)+O.d(O.d(f2,1),1)-rhs
    assert not any(check[i,0] for i,m in enumerate(R.mons) if sum(m)<=S.L-2)
    psi=[s,-mul(z,Ts),f2+mul(z2,T2s)/2]
    def hm(a,b):return [sum((mul(a[j],b[k-j]) for j in range(k+1)),zero()) for k in range(3)]
    def ha(a,b):return [a[i]+b[i] for i in range(3)]
    K=[[zero(),-y,zero()],[zero(),x,zero()],[one,zero(),zero()]]
    psig=[[O.d(psi[j],i) for j in range(3)] for i in range(3)]
    Is=[one+psi[0],psi[1],psi[2]];ellinv=[one,zero(),-rad2];Bs=[]
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        cross=[a-b for a,b in zip(hm(K[j],psig[k]),hm(K[k],psig[j]))]
        Bs.append(hm(ellinv,ha(cross,hm(Is,K[i]))))
    Ps=hm([one,2*one,zero()],[( (one if j==0 else zero())-a)/2 for j,a in enumerate(hm(Is,Is))])
    coeff=[]
    for j in range(3):
        assert Ps[j][0,0]==0
        cc=fmpq_mat(S.nunk,1)
        for k,(name,lev,comp,m) in enumerate(S.cols):
            if name=='p':cc[k,0]=Ps[j][m,0]
            if name=='B':cc[k,0]=Bs[comp][j][m,0]
            if name=='c':cc[k,0]=(-1 if m==0 else 2 if m==1 else 0) if j==0 else -2 if j==1 and m==0 else 0
            if name=='d':cc[k,0]=int(j==0 and m==0)
        coeff.append(cc)
    assert coeff[0]==X
    return coeff[1],coeff[2]

def evaluate(S,coeff):
    R=S.R;O=QOps(R)
    def zero():return [[O.zero() for _ in range(2)] for _ in range(3)]
    def add(a,b):return [[a[i][j]+b[i][j] for j in range(2)] for i in range(3)]
    def sub(a,b):return [[a[i][j]-b[i][j] for j in range(2)] for i in range(3)]
    def mm(a,b):
        if len(O.cache)>20:O.cache.clear()
        return O.mm(a,b)
    def mul(a,b):
        out=zero()
        for i in range(3):
            for j in range(2):
                for k in range(i+1):
                    for l in range(j+1):out[i][j]+=mm(a[k][l],b[i-k][j-l])
        return out
    def der(a,k):return [[O.d(a[i][j],k) for j in range(2)] for i in range(3)]
    def dot(a,b):
        out=zero()
        for k in range(3):out=add(out,mul(a[k],b[k]))
        return out
    def var(name,comp=0,profile=None):
        out=zero();ii,mm=S._csel[(name,comp)]
        for col,m in zip(ii,mm):
            if profile is not None and m!=profile:continue
            if profile is not None:m=0
            for i in range(3):
                for j in range(2):out[i][j][int(m),0]=coeff[i][j][int(col),0]
        return out
    pp=var('p');B=[var('B',k) for k in range(3)]
    C=zero();D=zero();pw=zero();pw[0][0][0,0]=1
    for k in range(S.L):
        C=add(C,mul(var('c',profile=k),pw))
        if k<S.L-1:D=add(D,mul(var('d',profile=k),pw))
        pw=mul(pw,pp)
    gp=[der(pp,k) for k in range(3)];F=dot(B,B)
    H=[add(mul(C,B[k]),sub(mul(gp[(k+1)%3],B[(k+2)%3]),mul(gp[(k+2)%3],B[(k+1)%3]))) for k in range(3)]
    J=[sub(der(B[(k+2)%3],(k+1)%3),der(B[(k+1)%3],(k+2)%3)) for k in range(3)]
    E1=[add(mul(F,add(J[k],mul(D,B[k]))),H[k]) for k in range(3)]
    E2=add(add(der(B[0],0),der(B[1],1)),der(B[2],2));E3=dot(B,gp);Q=dot(H,[der(F,k) for k in range(3)])
    out=[[fmpq_mat(S.neq,1) for _ in range(2)] for _ in range(3)]
    for name,comp,val in [('E1',k,E1[k]) for k in range(3)]+[('E2',0,E2),('E3',0,E3),('Q',0,Q)]:
        ii,mm=S._rsel[(name,comp)]
        for row,m in zip(ii,mm):
            for i in range(3):
                for j in range(2):out[i][j][int(row),0]=val[i][j][int(m),0]
    return out

def solve(A,b):
    rr,r=hcat(A,b).rref();n=A.ncols();x=fmpq_mat(n,1)
    for i in range(r):
        j=next(k for k in range(n+1) if rr[i,k]);assert j<n,'inconsistent first correction'
        x[j,0]=rr[i,n]
    assert A*x==b
    return x

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--level',type=int,default=11);ap.add_argument('--audit-primes',default='32003,32009');args=ap.parse_args();start=time.time()
    S,X=translation_qseed(args.level);t,s2=symmetric_curve(S,X)
    zero=fmpq_mat(S.nunk,1);cc=[[X,zero],[t,zero],[s2,zero]];base=evaluate(S,cc)
    assert all(b==fmpq_mat(S.neq,1) for row in base for b in row)
    print('Q symmetric curve verified',round(time.time()-start,3),flush=True)
    W=fmpq_mat(S.nunk,S.nunk)
    for j in range(S.nunk):W[j,j]=1
    out,strain=qfields(S,X,W,verbose=True);A=out[1]
    assert out[0]==fmpq_mat(S.neq,1)
    N,rJ=qnull(A);SN=strain*N;V,rs=qnull(SN);assert rs==1
    T=N*V;k=next(j for j in range(N.ncols()) if any(SN[i,j] for i in range(6)))
    e=fmpq_mat([[N[i,k]] for i in range(S.nunk)])
    print('Q Jacobian',rJ,'TN',T.ncols(),round(time.time()-start,3),flush=True)
    out2,_=qfields(S,X,hcat(T,e,t),e,compute_strain=False,verbose=True)
    assert out2[0]==fmpq_mat(S.neq,1) and out2[1]==fmpq_mat(S.neq,T.ncols()+2) and out2[2]==fmpq_mat(S.neq,1)
    mixed=fmpq_mat([[out2[3][i,j] for j in range(T.ncols())] for i in range(S.neq)])
    pure=fmpq_mat([[out2[3][i,T.ncols()]/2] for i in range(S.neq)])
    Het=fmpq_mat([[out2[3][i,T.ncols()+1]] for i in range(S.neq)])
    e1=solve(A,-Het);cc[0][1]=e;cc[1][1]=e1;allcoef=evaluate(S,cc)
    assert all(allcoef[i][0]==fmpq_mat(S.neq,1) for i in range(3))
    assert all(allcoef[i][1]==fmpq_mat(S.neq,1) for i in range(2));Rcol=allcoef[2][1]
    print('Q first correction and full cubic curvature verified',round(time.time()-start,3),flush=True)
    M=hcat(A,mixed);rM=M.rref()[1];rQ=hcat(M,pure).rref()[1];rR=hcat(M,pure,Rcol).rref()[1]
    rec=dict(case='translation',L=args.level,arithmetic='exact Q',jacobian_rank=rJ,tangent_dimension=T.ncols(),mixed_total_rank=rM,mixed_pure_total_rank=rQ,mixed_pure_curvature_total_rank=rR,symmetric_curve_order2_verified=True,first_mode_correction_verified=True,all_cubic_terms_included=True,seconds=round(time.time()-start,3))
    print(json.dumps(rec),flush=True)
    Path(f'swarm/X22/runs/pressure_screw_curvature_Q_L{args.level}.json').write_text(json.dumps(rec,indent=2)+'\n')
    if args.audit_primes:
        import numpy as np
        from pressure_screw_curvature import evaluate as meval
        from pressure_modular_ad import translation_seed as mseed,jacobian as mjac,ad_fields as mad
        def modmat(Q,p):return np.asarray([[int(Q[i,j].numerator)%p*pow(int(Q[i,j].denominator),-1,p)%p for j in range(Q.ncols())] for i in range(Q.nrows())],dtype=np.int64)
        audits=[]
        for p in map(int,args.audit_primes.split(',')):
            Sm,Xm=mseed(args.level,p);assert np.array_equal(modmat(X,p)[:,0],Xm)
            Am=mjac(Sm,Xm,cleared=True);assert np.array_equal(modmat(A,p),Am)
            ccm=np.asarray([[modmat(cc[i][j],p)[:,0] for j in range(2)] for i in range(3)])
            result=meval(Sm,ccm)
            assert all(np.array_equal(modmat(allcoef[i][j],p)[:,0],result[i,j]) for i in range(3) for j in range(2))
            outm,_,_=mad(Sm,Xm,modmat(hcat(T,e,t),p),modmat(e,p)[:,0])
            assert np.array_equal(outm[3],modmat(out2[3],p))
            audits.append(dict(prime=p,seed_and_full_jacobian_match=True,all_six_polynomial_coefficients_match=True,all_mixed_hessian_columns_match=True))
            print('independent modular full-column audit passed',p,round(time.time()-start,3),flush=True)
        rec['independent_modular_audits']=audits;rec['seconds']=round(time.time()-start,3)
        Path(f'swarm/X22/runs/pressure_screw_curvature_Q_L{args.level}.json').write_text(json.dumps(rec,indent=2)+'\n')

if __name__=='__main__':main()
