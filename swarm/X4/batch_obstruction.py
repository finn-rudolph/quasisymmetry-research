"""Full quadratic obstruction on the tangent, including every high-jet lift choice.

Exact finite-field certificate, not a characteristic-zero proof. One row reduction
handles all Hessian products. The obstruction map is the cokernel of the FULL
linearized system, computed by eliminating F1 first and the amplitude equations next.
"""
import sys,time,json
import numpy as np
from mhs_tangent import (OUT,P,S3,Jet,base,MHS,Cols,Rows,jacobian,rank,kernel,rref,
                         monos,mdot,lie_field,inv_mod)
from second_order import quadratic

def solve_many_numpy(A,B):
    """Particular solutions of pivot rows and all residual compatibility rows.
    Only A columns may pivot; B may have many independent forcing columns.
    """
    m,n=A.shape
    aug=np.hstack([A%P,B%P])
    row=0;piv=[]
    for col in range(n):
        candidates=np.flatnonzero(aug[row:,col])
        if not len(candidates):continue
        at=row+int(candidates[0])
        if at!=row:aug[[row,at]]=aug[[at,row]]
        aug[row]=(aug[row]*inv_mod(aug[row,col]))%P
        others=np.flatnonzero(aug[:,col]);others=others[others!=row]
        if len(others):
            aug[others]=(aug[others]-aug[others,col,None]*aug[row][None,:])%P
        piv.append(col);row+=1
        if row==m:break
    X=np.zeros((n,B.shape[1]),dtype=np.int64)
    X[piv]=aug[:row,n:]
    return X,aug[row:,n:],row

from finite_linalg import solve_many

def support(v):
    nz=np.argwhere(v.a)
    return int(np.min(nz.sum(axis=1))) if len(nz) else 999

def main():
    M=int(sys.argv[1]);L=int(sys.argv[2]) if len(sys.argv)>2 else 5
    N=M+3;t0=time.monotonic()
    pair,beta,B,J,p=base(N)
    rows=Rows(range(M+1));cols=Cols([-1]+list(range(M+1)))
    op=MHS(M,pair,beta,B,J,p)
    K=np.load(OUT/f'f1_kernel_M{M}_p{P}.npz')['K']
    data=np.load(OUT/f'mhs_kernel_M{M}_p{P}.npz')
    Q,T,Tb=data['Q'],data['T'],data['Tb']
    nr,piv,_=rref(T.copy());piv=piv[:nr]
    junk=kernel(T)
    Qlow=Q[:,piv]
    Qjunk=mdot(Q,junk)
    V=np.hstack([Qlow,Qjunk]);nv=V.shape[1]
    bm=monos(M);bl=monos(L);lower=monos(L-1)
    print('prime',P,'M',M,'low',nr,'junk',junk.shape[1],flush=True)
    if 'H' in data:
        H=data['H']
    else:
        H=np.zeros((op.nrow,Q.shape[0]),dtype=np.int64)
        for j in range(H.shape[1]):
            dp=Jet(N);db=S3.const(0,N)
            if j<K.shape[1]:cols.write(dp,K[:,j])
            else:db.a[bm[j-K.shape[1]]]=1
            H[:,j]=op.linear(dp,db)[0]
        print('rebuilt amplitude Jacobian',H.shape,flush=True)
    vp=mdot(K,V[:K.shape[1]])
    pairs=[];amps=[];qfs=[];qms=[]
    min_u=min_n=min_b=999
    for j in range(nv):
        dp=Jet(N);cols.write(dp,vp[:,j])
        db=S3.const(0,N)
        for m,c in zip(bm,V[K.shape[1]:,j]):db.a[m]=c
        pairs.append(dp);amps.append(db)
        f,m=quadratic(pair,beta,dp,db,op,rows)
        qfs.append(f);qms.append(m)
        if j>=nr:
            min_u=min(min_u,min(support(x) for x in dp.u))
            min_n=min(min_n,min(support(x) for x in dp.n))
            min_b=min(min_b,support(db))
    h=min(min_n,min_b)
    junk_zero=(2*min_n>M and min_u+min_n-1>M and 2*h>M and min_u+h>M)
    print('junk minimum degrees u,n,beta',min_u,min_n,min_b,
          'all junk-junk products zero by degree:',junk_zero,flush=True)
    if junk_zero:
        assert all(not np.any(qfs[j]) and not np.any(qms[j]) for j in range(nr,nv))
    labels=[];F=[];G=[]
    for i in range(nv):
        for j in range(i,nv):
            if i>=nr and junk_zero:continue
            if i==j:
                f,m=qfs[i],qms[i]
            else:
                dp=Jet(N)
                dp.u=[a+b for a,b in zip(pairs[i].u,pairs[j].u)]
                dp.n=[a+b for a,b in zip(pairs[i].n,pairs[j].n)]
                f,m=quadratic(pair,beta,dp,amps[i]+amps[j],op,rows)
                f=(f-qfs[i]-qfs[j])%P;m=(m-qms[i]-qms[j])%P
            labels.append((i,j));F.append(f);G.append(m)
        if i<nr:
            print('Hessian block',i+1,'of',nr,'elapsed',round(time.monotonic()-t0,1),flush=True)
    F=np.array(F).T;G=np.array(G).T
    print('all forcing columns',F.shape[1],'elapsed',round(time.monotonic()-t0,1),flush=True)
    Jm=jacobian(pair,rows,cols)
    X,RF,rankF=solve_many(Jm,(-F)%P)
    del Jm
    print('F1 eliminated rank',rankF,'compatibility rank',rank(RF),'elapsed',round(time.monotonic()-t0,1),flush=True)
    target=(-G)%P
    for j in range(X.shape[1]):
        dp=Jet(N);cols.write(dp,X[:,j])
        target[:,j]=(target[:,j]-op.linear(dp,S3.const(0,N))[0])%P
    _,RG,rankG=solve_many(H,target)
    O=np.vstack([RF,RG])
    ro,_,ob=rref(O.copy());ob=ob[:ro]
    print('full obstruction rowspace rank',ro,'elapsed',round(time.monotonic()-t0,1),flush=True)
    high=[j for j,(a,b) in enumerate(labels) if b>=nr]
    high_zero=not np.any(ob[:,high])
    print('obstruction independent of ALL high-jet lift choices:',high_zero,flush=True)
    # Obtain the unique linear functional measuring failure to retain any Killing symmetry.
    bindex={m:i for i,m in enumerate(bl)}
    D=np.array([Tb[c*len(bl)+bindex[(m[0],m[1],m[2]+1)],piv]*(m[2]+1)%P
                for c in range(3) for m in lower])
    ilow=tuple(np.array(lower).T);E=[]
    for j in range(6):
        a=[0]*3;w=[0]*3
        (a if j<3 else w)[j%3]=1
        E.append(np.concatenate([f.a[ilow] for f in lie_field(B,a,w,N)]))
    E=np.array(E).T
    sym=kernel(np.hstack([D,E]))[:nr]
    ann=kernel(sym.T)
    print('breaking functional dimension',ann.shape[1],flush=True)
    hess=[];square=[]
    for row in ob:
        HH=np.zeros((nr,nr),dtype=np.int64)
        for j,(a,b) in enumerate(labels):
            if b>=nr:continue
            HH[a,b]=HH[b,a]=row[j]*(1 if a==b else inv_mod(2))%P
        hess.append(HH)
        good=False
        if ann.shape[1]==1:
            ell=ann[:,0]
            at=int(np.flatnonzero(ell)[0])
            c=int(HH[at,at])*inv_mod(int(ell[at])**2%P)%P
            good=bool(c!=0 and np.array_equal(HH,c*(ell[:,None]*ell[None,:]%P)%P))
        square.append(good)
        print('low quadratic rank',rank(HH),'is nonzero square of breaking functional',good,flush=True)
    ans=dict(prime=P,M=M,L=L,low_dimension=nr,junk_dimension=junk.shape[1],
             junk_min_degrees=[min_u,min_n,min_b],junk_junk_zero_by_degree=junk_zero,
             forcing_columns=F.shape[1],F1_obstruction_rank=rank(RF),
             obstruction_rank=ro,high_lift_independent=high_zero,
             breaking_functionals=ann.shape[1],pure_breaking_squares=square,
             elapsed=time.monotonic()-t0)
    print(json.dumps(ans),flush=True)
    (OUT/f'quadratic_M{M}_p{P}.json').write_text(json.dumps(ans,indent=2)+'\n')
    np.savez_compressed(OUT/f'quadratic_M{M}_p{P}.npz',obstruction=ob,labels=np.array(labels),
                        breaking=ann,low_pivots=np.array(piv),hessians=np.array(hess))

if __name__=='__main__':main()
