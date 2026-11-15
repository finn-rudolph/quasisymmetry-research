"""Exact Q(i) nullities by realification of the determinant pencils."""
import argparse,json,time
from pathlib import Path
from flint import nmod_mat,fmpq_mat
from full_separable_pencil import build,minor

ap=argparse.ArgumentParser();ap.add_argument('--exact',action='store_true');args=ap.parse_args()
start=time.time();p=40009;ii=13403
assert ii*ii%p==p-1
records=[]
for R0,z0 in [(1,1),(2,1)]:
    S,A0,A1,scales=build(R0,z0)
    B0,B1,rows,cols=minor(A0,A1)
    cm=[[a+ii*b for a,b in zip(r0,r1)] for r0,r1 in zip(B0,B1)]
    rankmod=nmod_mat(cm,p).rank()
    fullmod=nmod_mat([[a+ii*b for a,b in zip(r0,r1)] for r0,r1 in zip(A0,A1)],p).rank()
    print('center',R0,z0,'rank_minor_mod',rankmod,'rank_full_mod',fullmod,'seconds',time.time()-start,flush=True)
    exact=None
    if args.exact:
        realified=[r0+[-b for b in r1] for r0,r1 in zip(B0,B1)]+[r1+r0 for r0,r1 in zip(B0,B1)]
        print('begin realification rank',flush=True)
        _,rr=fmpq_mat(realified).rref()
        assert rr%2==0;exact=rr//2
        print('rank_Qi',exact,'seconds',time.time()-start,flush=True)
    records.append(dict(R0=R0,z0=z0,rank_minor_mod=rankmod,rank_full_mod=fullmod,rank_Qi=exact))
    Path('swarm/X23/runs/full_separable_complex.json').write_text(json.dumps(dict(records=records,seconds=time.time()-start),indent=2)+'\n')
