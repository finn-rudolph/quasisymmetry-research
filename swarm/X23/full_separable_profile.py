import json,time,argparse
from pathlib import Path
import numpy as np
from flint import nmod_mat,fmpq_mat
from scipy.optimize import linear_sum_assignment
from full_separable_pencil import build,minor,interpolate_values

ap=argparse.ArgumentParser();ap.add_argument('--R0',type=int,default=1);ap.add_argument('--z0',type=int,default=1)
ap.add_argument('--rational-rank',action='store_true');args=ap.parse_args()
start=time.time();p=40009
S,A0,A1,scales=build(args.R0,args.z0)
print('built',round(time.time()-start,3),flush=True)
B0,B1,rows,cols=minor(A0,A1,p)
N=len(rows);M0=np.array(B0,dtype=np.int64)%p;M1=np.array(B1,dtype=np.int64)%p
rank1=nmod_mat(B1,p).rank()
cost=np.array([[(-1 if B1[i][j] else 0) if B0[i][j] or B1[i][j] else 1000000 for j in range(N)] for i in range(N)])
ri,ci=linear_sum_assignment(cost);bound=int(-cost[ri,ci].sum());assert bound>=0
print('minor',N,'rankA1_mod',rank1,'matching_degree_bound',bound,'seconds',round(time.time()-start,3),flush=True)
vals=[]
for k in range(bound+1):
    vals.append(int(nmod_mat(((M0+k*M1)%p).tolist(),p).det()))
    if k%50==0:print('evaluation',k,'seconds',round(time.time()-start,3),flush=True)
poly=interpolate_values(vals,p)
print('DEGREE',poly.degree(),'seconds',round(time.time()-start,3),flush=True)
rankQ=None
if args.rational_rank:
    print('begin rational rank',flush=True)
    _,rankQ=fmpq_mat(B1).rref()
    print('rational rank',rankQ,'seconds',round(time.time()-start,3),flush=True)
record=dict(R0=args.R0,z0=args.z0,prime=p,rows=rows,columns=cols,matching_bound=bound,
            rank_A1_mod=rank1,rank_A1_Q=rankQ,degree=poly.degree(),coefficients=[int(c) for c in poly],seconds=time.time()-start)
Path(f'swarm/X23/runs/full_separable_profile_{args.R0}_{args.z0}.json').write_text(json.dumps(record,indent=2)+'\n')
