"""Exact modular rank of persistent exceptional tangents over a high tail."""
import argparse,json,time
from pathlib import Path
import numpy as np
from flint import nmod_mat
from quadratic import ns,ad_fields,cert
from exceptional_seeds import rotation_seed,translation_seed
from pressure_scan import jacobian

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--level',type=int,default=14)
    ap.add_argument('--case',default='rotation');ap.add_argument('--depth',type=int,default=3)
    ap.add_argument('--primes',default='32003,32009');args=ap.parse_args();out=[]
    for p in map(int,args.primes.split(',')):
        start=time.time();S,X=(rotation_seed if args.case=='rotation' else translation_seed)(args.level,p)
        A=jacobian(S,X,cleared=True);N=ns(A,p)
        N0=(N@ns(N[S.collev==1],p))%p
        _,strain,_=ad_fields(S,X,N0)
        e=N0[:,next(k for k in range(N0.shape[1]) if np.any(strain[:,k]))]
        assert not np.any(e[S.collev==1])
        high=np.where(S.collev>=args.level-args.depth+1)[0]
        Ah=A[:,high];Nh=ns(Ah,p)
        H=np.zeros((S.nunk,Nh.shape[1]),dtype=np.int64);H[high]=Nh
        res,st,_=ad_fields(S,X,H,e)
        assert not np.any(res[0]) and not np.any(res[1]) and not np.any(res[2])
        assert not np.any(st)
        M=res[3];r=nmod_mat(Ah.tolist(),p).rank();aug=cert(np.column_stack((Ah,M)),p)
        rec=dict(case=args.case,L=args.level,depth=args.depth,prime=p,
                 high_columns=len(high),high_rank=r,high_kernel=Nh.shape[1],
                 augmented_rank=aug['rank'],constraint_rank=aug['rank']-r,
                 persistent_high_dimension=Nh.shape[1]-(aug['rank']-r),
                 certificate=aug,seconds=round(time.time()-start,3))
        out.append(rec);print(json.dumps({k:v for k,v in rec.items() if k!='certificate'}),flush=True)
        Path(f'swarm/X20/runs/high_tail_{args.case}_L{args.level}_d{args.depth}.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
