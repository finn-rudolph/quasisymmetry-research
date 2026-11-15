"""Second-order formal integrability at the full-MHS tangent, exact mod p.

Uses the two-stage linear solver and permits all unknown corrections at second
order. A negative result for a fixed tangent lift is not asserted to exclude other
high-degree lifts. A positive result is a directly checked epsilon^2 solution.
"""
import sys,time,json
import numpy as np
from mhs_tangent import (OUT,P,S3,Jet,base,MHS,Cols,Rows,jacobian,rank,kernel,
                         monos,mdot,lie_field,curl,cross,dot,div,grad,inv_mod)
from finite_linalg import solve_affine

def quadratic(pair,beta,dp,db,op,rows):
    ea,eb,ec,ed=dp.equations()
    f2=rows.extract(ea+1,eb,S3.const(0,pair.N),ed)
    b1=[beta*dp.n[i]+pair.n[i]*db for i in range(3)]
    b2=[db*dp.n[i] for i in range(3)]
    j1=curl(b1);j2=curl(b2)
    force1=[x+y for x,y in zip(cross(op.J,b1),[-w for w in cross(op.B,j1)])]
    force2=[x+y+z for x,y,z in zip(cross(op.J,b2),[-w for w in cross(op.B,j2)],cross(j1,b1))]
    m2=op.extract(div(b2),dot(dp.u,grad(db)),curl(force2),dot(pair.u,force2)+dot(dp.u,force1))
    return f2,m2

def main():
    M=int(sys.argv[1]);L=int(sys.argv[2]) if len(sys.argv)>2 else 5
    mode=sys.argv[3] if len(sys.argv)>3 else 'breaking'
    N=M+3;t0=time.monotonic()
    pair,beta,B,J,p=base(N)
    rows=Rows(range(M+1));cols=Cols([-1]+list(range(M+1)))
    op=MHS(M,pair,beta,B,J,p)
    K=np.load(OUT/f'f1_kernel_M{M}_p{P}.npz')['K']
    data=np.load(OUT/f'mhs_kernel_M{M}_p{P}.npz')
    Q,Tb=data['Q'],data['Tb']
    bm=monos(M);bl=monos(L);lower=monos(L-1)
    if 'H' in data:
        H=data['H']
    else:
        H=np.zeros((op.nrow,Q.shape[0]),dtype=np.int64)
        for j in range(H.shape[1]):
            dp=Jet(N);db=S3.const(0,N)
            if j<K.shape[1]: cols.write(dp,K[:,j])
            else: db.a[bm[j-K.shape[1]]]=1
            H[:,j]=op.linear(dp,db)[0]
        print('rebuilt MHS Jacobian',H.shape,flush=True)
    bindex={m:i for i,m in enumerate(bl)}
    D=np.zeros((3*len(lower),Q.shape[1]),dtype=np.int64)
    for c in range(3):
        for i,m in enumerate(lower):
            mm=(m[0],m[1],m[2]+1)
            D[c*len(lower)+i]=Tb[c*len(bl)+bindex[mm]]*(m[2]+1)%P
    ilower=tuple(np.array(lower).T)
    E=[]
    for j in range(6):
        a=[0]*3;w=[0]*3
        (a if j<3 else w)[j%3]=1
        E.append(np.concatenate([s.a[ilower] for s in lie_field(B,a,w,N)]))
    E=np.array(E,dtype=np.int64).T
    erank=rank(E)
    if mode=='breaking':
        chosen=next(j for j in range(Q.shape[1]) if rank(np.column_stack([E,D[:,j]]))>erank)
        v=Q[:,chosen]
    elif mode=='random':
        chosen=-1
        v=mdot(Q,np.random.default_rng(72).integers(0,P,size=Q.shape[1],dtype=np.int64))
    else:
        raise ValueError(mode)
    dp=Jet(N);cols.write(dp,mdot(K,v[:K.shape[1]]))
    db=S3.const(0,N)
    for m,c in zip(bm,v[K.shape[1]:]): db.a[m]=c
    print('prime',P,'M',M,'chosen',chosen,'mode',mode,flush=True)
    assert not np.any(mdot(H,v))
    f2,m2=quadratic(pair,beta,dp,db,op,rows)
    print('quadratic forcing nonzero F1/MHS',np.count_nonzero(f2),np.count_nonzero(m2),flush=True)
    Jm=jacobian(pair,rows,cols)
    wp,r,nf=solve_affine(Jm,(-f2)%P,np.random.default_rng(0),particular_only=True)
    print('F1 second-order solvable',wp is not None,'rank',r,'elapsed',round(time.monotonic()-t0,2),flush=True)
    ans=dict(prime=P,M=M,L=L,mode=mode,chosen=chosen,F1_solvable=wp is not None)
    if wp is None:
        ans['full_solvable']=False
    else:
        d2=Jet(N);cols.write(d2,wp)
        target=(-m2-op.linear(d2,S3.const(0,N))[0])%P
        sol,rh,nfh=solve_affine(H,target,np.random.default_rng(0),particular_only=True)
        print('full MHS second-order solvable',sol is not None,'rank',rh,'elapsed',round(time.monotonic()-t0,2),flush=True)
        ans['full_solvable']=sol is not None
        if sol is not None:
            correction=(wp+mdot(K,sol[:K.shape[1]]))%P
            cb=sol[K.shape[1]:]
            cols.write(d2,correction)
            d2b=S3.const(0,N)
            for m,c in zip(bm,cb): d2b.a[m]=c
            assert not np.any((mdot(Jm,correction)+f2)%P)
            assert not np.any((op.linear(d2,d2b)[0]+m2)%P)
            np.savez_compressed(OUT/f'second_M{M}_p{P}_{mode}.npz',v_pair=cols.read(dp),v_beta=v[K.shape[1]:],w_pair=correction,w_beta=cb)
            print('epsilon^0, epsilon^1, epsilon^2 coefficients all verified zero',flush=True)
    ans['elapsed']=time.monotonic()-t0
    print(json.dumps(ans),flush=True)
    (OUT/f'second_M{M}_p{P}_{mode}.json').write_text(json.dumps(ans,indent=2)+'\n')

if __name__=='__main__': main()
