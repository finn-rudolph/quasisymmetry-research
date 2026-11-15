"""Certify degree via the zero generalized eigenspace of A0^-1 A1."""
import json,time,argparse
from pathlib import Path
from flint import fmpq_mat
from full_separable_pencil import build,minor

ap=argparse.ArgumentParser();ap.add_argument('--R0',type=int,default=1);ap.add_argument('--z0',type=int,default=1)
ap.add_argument('--powers',type=int,default=4);args=ap.parse_args()
start=time.time()
S,A0,A1,scales=build(args.R0,args.z0)
B0,B1,rows,cols=minor(A0,A1)
print('built',time.time()-start,flush=True)
M0=fmpq_mat(B0);M1=fmpq_mat(B1)
print('begin solve',flush=True)
N=M0.solve(M1)
assert M0*N==M1
print('solved',time.time()-start,flush=True)
Nk=N;records=[]
for k in range(1,args.powers+1):
    _,r=Nk.rref();records.append(dict(power=k,rank=r))
    print('power',k,'rank_Q',r,'seconds',time.time()-start,flush=True)
    Path(f'swarm/X23/runs/full_separable_degree_{args.R0}_{args.z0}.json').write_text(json.dumps(dict(R0=args.R0,z0=args.z0,records=records,seconds=time.time()-start),indent=2)+'\n')
    if k>1 and r==records[-2]['rank']:break
    if k<args.powers:Nk=Nk*N
