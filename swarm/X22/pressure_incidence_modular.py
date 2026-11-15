"""Modular higher-stage normalized Killing-gradient incidence projection.

Read-only imported layouts and seed generators; outputs only X22/runs.
At the translation seed the normalized Killing gradient itself vanishes,
so differentiating its polynomial numerator loses only a nonzero scalar.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from flint import nmod_mat
from pressure_modular_ad import ad_fields,ns,translation_seed,jacobian

def rank(A,p):return nmod_mat(A.tolist(),p).rank()

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--level',type=int,default=12)
    ap.add_argument('--primes',default='32003,32009');args=ap.parse_args()
    records=[]
    for p in map(int,args.primes.split(',')):
        start=time.time();S,X=translation_seed(args.level,p)
        A=jacobian(S,X,cleared=True);N=ns(A,p);rankA=S.nunk-N.shape[1]
        print('jacobian',args.level,p,A.shape,rankA,'nullity',N.shape[1],'seconds',time.time()-start,flush=True)
        out,grad,_=ad_fields(S,X,N,full_gradient=True)
        assert not np.any(out[0]) and not np.any(out[1])
        strain=np.asarray([(grad[3*i+j]+grad[3*j+i])%p for i,j in [(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]])
        srank=rank(strain,p);assert srank==1,srank
        V=ns(strain,p);T=(N@V)%p;gradT=(grad@V)%p
        k=next(j for j in range(N.shape[1]) if np.any(strain[:,j]));e=N[:,k]
        out2,_,_=ad_fields(S,X,T,e)
        assert not np.any(out2[0]) and not np.any(out2[1]) and not np.any(out2[2])
        mixed=out2[3];M=np.column_stack((A,mixed))
        rr,rm=nmod_mat(M.tolist(),p).rref()
        piv=[]
        for i in range(rm):piv.append(next(j for j in range(M.shape[1]) if rr[i,j]))
        C=np.asarray([[int(rr[i,S.nunk+j]) for j in range(T.shape[1])] for i,pc in enumerate(piv) if pc>=S.nunk],dtype=np.int64)
        assert C.shape[0]==rm-rankA
        U=ns(C,p);rot=(gradT@U)%p
        assert not np.any([rot[3*i+i] for i in range(3)])
        assert all(not np.any((rot[3*i+j]+rot[3*j+i])%p) for i in range(3) for j in range(3))
        rec=dict(arithmetic='exact mod p; no characteristic-zero upper-rank inference',case='translation',L=args.level,
                 prime=p,nunk=S.nunk,neq=S.neq,jacobian_rank=rankA,TN_dimension=T.shape[1],mixed_rank=rm-rankA,
                 incidence_dimension=U.shape[1],gradient_projection_rank=rank(rot,p),
                 skew_row_ranks=[rank(rot[[j]],p) for j in [7,2,3]],
                 skew_rows=[[int(a) for a in rot[j]] for j in [7,2,3]],
                 jacobian_sha256=hashlib.sha256(A.astype('<i8').tobytes()).hexdigest(),
                 mixed_sha256=hashlib.sha256(mixed.astype('<i8').tobytes()).hexdigest(),
                 seed_and_kernel_residuals_zero=True,projected_gradient_skew=True,seconds=round(time.time()-start,3))
        records.append(rec)
        print(json.dumps({k:v for k,v in rec.items() if k!='skew_rows'}),flush=True)
        Path(f'swarm/X22/runs/pressure_incidence_modular_translation_L{args.level}.json').write_text(json.dumps(records,indent=2)+'\n')

if __name__=='__main__':main()
