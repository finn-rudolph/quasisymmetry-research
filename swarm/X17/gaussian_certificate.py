"""Independent exact-Q-rank certificates and quadratic mixed-map audit.

Nonzero modular minors give Q lower bounds. The explicit analytic N_L
family plus the inverse-Gaussian mode gives the matching upper bound.
"""
import argparse,hashlib,json,sys,time
from pathlib import Path
import numpy as np
from flint import nmod_mat
sys.path.insert(0,'swarm/X12')
from rational import assemble
sys.path.insert(0,'swarm/M16')
from vj import Stage
from gaussian import seed_polys,packq,modq

def pivots(M):
    A,r=M.rref();return [next(j for j in range(A.ncols()) if A[i,j]) for i in range(r)]
def cert(A,p):
    M=nmod_mat(A.tolist(),p);cols=pivots(M)
    rows=pivots(nmod_mat(A[:,cols].tolist(),p).transpose())
    d=int(nmod_mat(A[np.ix_(rows,cols)].tolist(),p).det());assert d
    return dict(rank=len(cols),rows=rows,columns=cols,determinant_residue=d,
                sha256=hashlib.sha256(A.astype('<i8').tobytes()).hexdigest())
def ns(A,p):
    M=nmod_mat(A.tolist(),p);V,k=M.nullspace()
    return np.array([[int(V[i,j]) for j in range(k)] for i in range(M.ncols())],dtype=np.int64)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--levels',default='9,10');ap.add_argument('--primes',default='32003,32009')
    ap.add_argument('--out',default='gaussian_certificates');args=ap.parse_args();out=[]
    for L in map(int,args.levels.split(',')):
        SS,terms,linear=assemble(L);chi,K,f,v=seed_polys(L)
        xq=packq(SS,chi,K);vq=packq(SS,f,v)
        for p in map(int,args.primes.split(',')):
            t=time.time();S=Stage(L,p);x=np.array([modq(z,p) for z in xq],dtype=np.int64);vv=np.array([modq(z,p) for z in vq],dtype=np.int64)
            A=np.zeros((S.neq,S.nunk),dtype=np.int64);D=A.copy();b=np.zeros(S.neq,dtype=np.int64);b[0]=-1;q2=np.zeros_like(b)
            for (r,c,u),val in terms.items():
                a=modq(val,p);A[r,c]=(int(A[r,c])+a*int(x[u]))%p;A[r,u]=(int(A[r,u])+a*int(x[c]))%p
                D[r,c]=(int(D[r,c])+a*int(vv[u]))%p;D[r,u]=(int(D[r,u])+a*int(vv[c]))%p
                b[r]=(int(b[r])+a*int(x[c])*int(x[u]))%p;q2[r]=(int(q2[r])+a*int(vv[c])*int(vv[u]))%p
            for r,c,a in linear:A[r,c]=(A[r,c]+a)%p;b[r]=(int(b[r])+a*int(x[c]))%p
            assert not np.any(b%p);assert np.array_equal(A,S.jacobian(x));assert not np.any((A@vv)%p)
            assert np.array_equal((D@vv)%p,2*q2%p)
            lower=cert(A,p);aug=cert(np.column_stack((A,q2)),p)
            expected=S.nunk-(3*L+15);assert lower['rank']==expected and aug['rank']==expected+1
            N=ns(A,p);strains=np.array([np.asarray(S.strain(N[:,j]))[:,0] for j in range(N.shape[1])],dtype=np.int64).T
            C=ns(strains,p);T=(N@C)%p;assert T.shape[1]==3*L+14
            mixed=(D@T)%p;rm=nmod_mat(np.column_stack((A,mixed)).tolist(),p).rank()
            rmc=nmod_mat(np.column_stack((A,mixed,q2)).tolist(),p).rank()
            rec=dict(L=L,prime=p,jacobian=lower,augmented=aug,independent_assembly_agrees=True,
                     background_residual_zero=True,mode_residual_zero=True,
                     mixed_rank=rm-lower['rank'],mixed_augmented_rank=rmc-lower['rank'],
                     pure_forcing_outside_mixed=(rmc>rm),seconds=round(time.time()-t,3))
            out.append(rec);print(json.dumps({k:v for k,v in rec.items() if k not in ['jacobian','augmented']}|dict(rank=expected,augmented_rank=expected+1)),flush=True)
            Path(f'swarm/X17/runs/{args.out}.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
