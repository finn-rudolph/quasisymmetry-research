"""Audit the cubic obstruction over all first-order nuisance directions.

Exact equation symmetries remove 8 known family tangent directions. The remaining
first-order freedom at fixed (amplitude,screw) drift is k-variation and the high-jet
kernel. Cubic dependence on k is interpolated at four values. High-jet dependence
is affine by a checked degree bound, and its coefficients are quadratic in k.
"""
import sys,time,json
import numpy as np
import sympy as sp
from mhs_tangent import (OUT,P,S3,Jet,base,MHS,Cols,Rows,jacobian,monos,mdot,
                         curl,dot,grad,lie_field,series_log_unit,inv_mod)
from second_order import quadratic
from higher_order import formal_coefficient
from finite_linalg import solve_many,rank,kernel,rref

def main():
    M=int(sys.argv[1]);mode=sys.argv[2] if len(sys.argv)>2 else 'cone0'
    L=5;N=M+3;t0=time.monotonic()
    pair,beta,B,J,p=base(N);rows=Rows(range(M+1));cols=Cols([-1]+list(range(M+1)))
    op=MHS(M,pair,beta,B,J,p);bm=monos(M);nl=Cols([-1]+list(range(L+1))).n
    bl=monos(L);lowidx=np.r_[np.arange(nl),cols.n+np.arange(len(bl))]
    K=np.load(OUT/f'f1_kernel_M{M}_p{P}.npz')['K']
    data=np.load(OUT/f'mhs_kernel_M{M}_p{P}.npz');Q,H,T=data['Q'],data['H'],data['T']
    V=np.vstack([mdot(K,Q[:K.shape[1]]),Q[K.shape[1]:]])
    junk=kernel(T);Vj=mdot(V,junk)
    nonzero_rows=np.flatnonzero(np.any(Vj,axis=1))
    minima={'u':999,'n':999,'beta':999}
    for i in nonzero_rows:
        if i<cols.n:
            kind,_,mono=cols.items[i]
        else:
            kind,mono='beta',bm[i-cols.n]
        minima[kind]=min(minima[kind],sum(mono))
    assert minima['u']>=M and minima['n']>=M and minima['beta']>=M-1,minima
    ini=np.load(OUT/f'second_M{M}_p{P}_{mode}.npz')
    v=np.r_[ini['v_pair'],ini['v_beta']]
    def unpack(x):
        jp=Jet(N);cols.write(jp,x[:cols.n]);jb=S3.const(0,N)
        for m,c in zip(bm,x[cols.n:]):jb.a[m]=c
        return jp,jb
    def pack(jp,jb):return np.r_[cols.read(jp),[jb.a[m] for m in bm]].astype(np.int64)
    # Five nonzero Euclidean orbit directions, field/space/u scaling, then k.
    family=[];x=[1+S3.var(0,N),S3.var(1,N),S3.var(2,N)]
    for j in [0,1,3,4,5]:
        a=[0]*3;w=[0]*3;(a if j<3 else w)[j%3]=1
        jp=Jet(N);jp.n=lie_field(pair.n,a,w,N);jp.u=lie_field(pair.u,a,w,N)
        local=[S3.var(i,N) for i in range(3)]
        eta=[S3.const(a[i],N)+local[(i+2)%3]*w[(i+1)%3]-local[(i+1)%3]*w[(i+2)%3] for i in range(3)]
        family.append(pack(jp,dot(eta,grad(beta))))
    family.append(pack(Jet(N),beta))
    jp=Jet(N);jp.u=[dot(x,grad(f)) for f in pair.u];jp.n=[dot(x,grad(f)) for f in pair.n]
    family.append(pack(jp,dot(x,grad(beta))))
    jp=Jet(N);jp.u=pair.u;family.append(pack(jp,S3.const(0,N)))
    radius=(x[0]*x[0]+x[1]*x[1]).sqrt(1);zero=S3.const(0,N)
    dB=[zero,zero,radius*series_log_unit(radius)];bi=beta.inv()
    db=dot(B,dB)*bi;jp=Jet(N);jp.u=[-f for f in curl(dB)]
    jp.n=[(dB[i]-pair.n[i]*db)*bi for i in range(3)]
    dk=pack(jp,db);family.append(dk)
    family=np.array(family).T
    fc,fr,_=solve_many(V,family)
    assert not np.any(fr)
    nuisance_rank=rank(np.hstack([fc,junk]))
    assert rank(fc)==9 and nuisance_rank==Q.shape[1]-2
    print('prime',P,'M',M,'mode',mode,'family rank9; exact symmetries8; junk',junk.shape[1],
          'all fixed-drift nuisance directions covered:',nuisance_rank==Q.shape[1]-2,flush=True)
    # c=0,1,2,3 with no junk; then c=0,1,2 plus one unit of every junk direction.
    labels=[(c,-1) for c in range(4)]+[(c,j) for c in range(3) for j in range(junk.shape[1])]
    VV=[];F2=[];G2=[]
    for c,j in labels:
        vv=(v+c*dk+(Vj[:,j] if j>=0 else 0))%P
        jp,jb=unpack(vv);f,g=quadratic(pair,beta,jp,jb,op,rows)
        VV.append(vv);F2.append(f);G2.append(g)
    F2=np.array(F2).T;G2=np.array(G2).T
    Jm=jacobian(pair,rows,cols)
    XP,RF,_=solve_many(Jm,(-F2)%P);assert not np.any(RF)
    effects=[]
    for j in range(XP.shape[1]):
        jp,jb=unpack(np.r_[XP[:,j],np.zeros(len(bm),dtype=np.int64)])
        effects.append(op.linear(jp,jb)[0])
    hs,RG,_=solve_many(H,(-G2-np.array(effects).T)%P)
    assert not np.any(RG),'quadratic cone not independent of family/high nuisance'
    WW=np.vstack([(XP+mdot(K,hs[:K.shape[1]]))%P,hs[K.shape[1]:]])
    # Align second-order low jets for changes in first-order high-only coefficients.
    ids=[i for i,(_,j) in enumerate(labels) if j>=0]
    baseids=[labels[i][0] for i in ids]
    diff=(WW[:,ids]-WW[:,baseids])%P
    coef,rr,_=solve_many(T,diff[lowidx]);assert not np.any(rr)
    WW[:,ids]=(WW[:,ids]-mdot(V,coef))%P
    assert not np.any((WW[:,ids]-WW[:,baseids])[lowidx]%P)
    # First-order high variation starts at beta degree M-1, n M, u M.
    # Aligned second-order differences start at n,beta L+1, u L+2.
    affine_bound=(M-1)+(L+1)-2>M-2 and 2*(M-1)-2>M-2
    assert affine_bound
    print('second-order lifts all exist; aligned low jets; high dependence affine by degree',flush=True)
    F3=[];G3=[]
    for i,(vv,ww) in enumerate(zip(VV,WW.T)):
        vpair,vb=unpack(vv);wpair,wb=unpack(ww)
        f,g=formal_coefficient([pair,vpair,wpair],[beta,vb,wb],3,rows,op)
        F3.append(f);G3.append(g)
        if i%20==0:print('cubic evaluations',i,'of',len(labels),'elapsed',round(time.monotonic()-t0,1),flush=True)
    F3=np.array(F3).T;G3=np.array(G3).T
    vp,vb=unpack(v);qv=quadratic(pair,beta,vp,vb,op,rows);CF=[];CG=[]
    for j in range(V.shape[1]):
        kp,kb=unpack(V[:,j]);qk=quadratic(pair,beta,kp,kb,op,rows)
        sm=Jet(N);sm.n=[a+b for a,b in zip(vp.n,kp.n)];sm.u=[a+b for a,b in zip(vp.u,kp.u)]
        qs=quadratic(pair,beta,sm,vb+kb,op,rows)
        CF.append((qs[0]-qv[0]-qk[0])%P);CG.append((qs[1]-qv[1]-qk[1])%P)
    CF=np.array(CF).T;CG=np.array(CG).T
    ns=len(labels)
    X3,RF,_=solve_many(Jm,np.hstack([(-F3)%P,(-CF)%P]))
    eff=[]
    for j in range(X3.shape[1]):
        jp,jb=unpack(np.r_[X3[:,j],np.zeros(len(bm),dtype=np.int64)])
        eff.append(op.linear(jp,jb)[0])
    eff=np.array(eff).T
    lhs=np.block([[np.zeros((RF.shape[0],H.shape[1]),dtype=np.int64),RF[:,ns:]],
                  [H,(eff[:,ns:]+CG)%P]])
    rhs=np.vstack([(-RF[:,:ns])%P,(-G3-eff[:,:ns])%P])
    keep=np.any(lhs,axis=1)|np.any(rhs,axis=1)
    _,O,rk=solve_many(lhs[keep],rhs[keep])
    # Interpolate the no-junk cubic polynomial in the one genuine family parameter k.
    vand=np.array([[pow(c,j,P) for j in range(4)] for c in range(4)],dtype=np.int64)
    co,rr,_=solve_many(vand,O[:,:4].T);assert not np.any(rr)
    co=co.T
    high_delta=np.column_stack([(O[:,i]-O[:,labels[i][0]])%P for i in ids])
    high_zero=not np.any(high_delta)
    rc,_,basis=rref(co);basis=basis[:rc]
    t=sp.symbols('t');polys=[sp.Poly(sum(int(row[j])*t**j for j in range(4)),t,modulus=P) for row in basis]
    gcd=polys[0] if polys else sp.Poly(0,t,modulus=P)
    for poly in polys[1:]:gcd=sp.gcd(gcd,poly)
    excluded=high_zero and bool(polys) and gcd.degree()==0
    print('cubic quotient rank',rank(O),'high-lift dependence zero:',high_zero,
          'k-polynomial coefficient rank',rc,'gcd degree',gcd.degree(),flush=True)
    print('all first-order nuisance choices excluded at cubic order:',excluded,flush=True)
    ans=dict(prime=P,M=M,mode=mode,family_rank=9,equation_symmetry_rank=8,
             junk_dimension=junk.shape[1],nuisance_span_rank=nuisance_rank,
             samples=len(labels),junk_min_degrees=minima,affine_high_dependence_by_degree=affine_bound,
             high_dependence_zero=high_zero,cubic_quotient_rank=rank(O),
             k_coefficient_rank=rc,k_gcd_degree=str(gcd.degree()),
             all_nuisance_excluded=bool(excluded),elapsed=time.monotonic()-t0)
    print(json.dumps(ans),flush=True)
    (OUT/f'cubic_audit_M{M}_p{P}_{mode}.json').write_text(json.dumps(ans,indent=2)+'\n')
    np.savez_compressed(OUT/f'cubic_audit_M{M}_p{P}_{mode}.npz',k_coefficients=co,
                        polynomial_basis=basis,high_delta=high_delta)

if __name__=='__main__':main()
