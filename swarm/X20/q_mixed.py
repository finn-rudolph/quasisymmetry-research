"""Exact-Q mixed/pure Hessian ranks at the pressure rotation exception."""
import argparse,hashlib,json,time
from pathlib import Path
from flint import fmpq_mat
from q_arithmetic import rotation_qseed,translation_qseed,qfields,qnull,hcat


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--level',type=int,default=10)
    ap.add_argument('--case',choices=['rotation','translation'],default='rotation')
    ap.add_argument('--smoke',action='store_true');args=ap.parse_args();start=time.time()
    S,X=(rotation_qseed if args.case=='rotation' else translation_qseed)(args.level);W=fmpq_mat(S.nunk,S.nunk)
    for i in range(S.nunk):W[i,i]=1
    out,strain=qfields(S,X,W,verbose=True);A=out[1]
    assert out[0]==fmpq_mat(S.neq,1)
    print('Q Jacobian assembled',A.nrows(),A.ncols(),time.time()-start,flush=True)
    # Compare every rational coefficient with the independent modular code.
    import numpy as np
    from exceptional_seeds import rotation_seed,translation_seed
    from quadratic import ad_fields
    for p in [32003,32009]:
        Sm,Xm=(rotation_seed if args.case=='rotation' else translation_seed)(args.level,p)
        om,st,_=ad_fields(Sm,Xm,np.eye(S.nunk,dtype=np.int64))
        for i in range(A.nrows()):
            for j in range(A.ncols()):
                a=A[i,j];assert int(a.p)%p*pow(int(a.q)%p,-1,p)%p==int(om[1][i,j]),(i,j,p)
        for i in range(6):
            for j in range(S.nunk):
                a=strain[i,j];assert int(a.p)%p*pow(int(a.q)%p,-1,p)%p==int(st[i,j]),(i,j,p,'strain')
    print('all rational Jacobian/strain columns match two independent modular AD matrices',time.time()-start,flush=True)
    if args.smoke:return
    N,rank=qnull(A);SN=strain*N;V,srank=qnull(SN);T=N*V
    e=fmpq_mat(S.nunk,1);col=next(j for j in range(N.ncols()) if any(SN[i,j] for i in range(6)))
    for i in range(S.nunk):e[i,0]=N[i,col]
    print('Q kernel',rank,N.ncols(),'strain rank',srank,'TN dimension',T.ncols(),time.time()-start,flush=True)
    out2,_=qfields(S,X,hcat(T,e),e,verbose=True,compute_strain=False)
    assert out2[0]==fmpq_mat(S.neq,1)
    assert out2[1]==fmpq_mat(S.neq,T.ncols()+1)
    assert out2[2]==fmpq_mat(S.neq,1)
    for p in [32003,32009]:
        Sm,Xm=(rotation_seed if args.case=='rotation' else translation_seed)(args.level,p)
        def mod(M):
            return np.asarray([[int(M[i,j].p)%p*pow(int(M[i,j].q)%p,-1,p)%p
                                for j in range(M.ncols())] for i in range(M.nrows())],dtype=np.int64)
        om,_,_=ad_fields(Sm,Xm,mod(hcat(T,e)),mod(e)[:,0])
        assert np.array_equal(mod(out2[3]),om[3])
    print('every rational mixed/pure Hessian column matches independent modular AD at two primes',time.time()-start,flush=True)
    mixed=fmpq_mat(S.neq,T.ncols());pure=fmpq_mat(S.neq,1)
    for i in range(S.neq):
        for j in range(T.ncols()):mixed[i,j]=out2[3][i,j]
        pure[i,0]=out2[3][i,T.ncols()]
    print('Q mixed Hessian assembled',time.time()-start,flush=True)
    _,rm=hcat(A,mixed).rref();_,ra=hcat(A,mixed,pure).rref()
    rec=dict(case=args.case,L=args.level,jacobian_rank=rank,nullity=N.ncols(),
             normalized_strain_rank=srank,symmetric_tangent_dimension=T.ncols(),
             mixed_augmented_rank=rm,mixed_pure_augmented_rank=ra,
             pure_outside_all_mixed=(ra>rm),arithmetic='exact Q fmpq_mat',
             two_prime_full_Jacobian_AD_audit=True,two_prime_full_Hessian_AD_audit=True,seconds=time.time()-start)
    Path(f'swarm/X20/runs/q_mixed_{args.case}_L{args.level}.json').write_text(json.dumps(rec,indent=2)+'\n')
    print(json.dumps(rec),flush=True)

if __name__=='__main__':main()
