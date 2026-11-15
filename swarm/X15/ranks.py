"""Exact prime-field tangent/projection audit, no mutation of reference lanes.

Run: swarm/sw run X15 swarm/X15/ranks.py --max-level 11 --prime 32003
"""
import argparse, json, sys, time
from pathlib import Path
import numpy as np
from flint import nmod_mat
sys.path.insert(0, 'swarm/M16')
from vj import Stage
from seeds import axisym, transl, x, y

def mat(a,p):
    return nmod_mat(np.asarray(a,dtype=np.int64).tolist(),p)

def rank(a,p):
    return mat(a,p).rank() if a.size else 0

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--max-level',type=int,default=11)
    ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--seed',default='generic');args=ap.parse_args();p=args.prime
    out=[]
    for L in range(4,args.max_level+1):
        ts=time.time()
        if args.seed=='generic':
            S,X=axisym(L,1,['1/3','1/2','-1/5','1/7'],'3/2','1/5',p=p)
        elif args.seed=='simple':
            S,X=axisym(L,1,[0,1],1,1,p=p)
        elif args.seed=='cubic':
            S,X=axisym(L,1,[0,1,1],1,1,p=p)
        elif args.seed=='translation':
            S,X=transl(L,1,x**3-3*x*y*y+x*y,p=p)
        elif args.seed=='affine':
            import sympy as sp
            S,X=transl(L,1,x+2*y+(x*x-y*y)/2,p=p)
        else:raise ValueError(args.seed)
        assert not np.any(S.residual(X))
        J=S.jacobian(X);N,k=mat(J,p).nullspace()
        V=np.array([[int(N[i,j]) for j in range(k)] for i in range(S.nunk)],dtype=np.int64)
        assert not np.any((mat(J,p)*mat(V,p)).tolist())
        chi,u=S.fields(X);R=S.R
        B=[R.d(chi,i) for i in range(3)]
        F=R.red(sum(R.mul(b,b) for b in B));df=[R.d(F,i) for i in range(3)]
        G=R.red(sum(R.mul(B[i],df[i]) for i in range(3)));dg=[R.d(G,i) for i in range(3)]
        W=int(round(np.linalg.det(np.array([[v[0] for v in df],[v[0] for v in dg],[v[0] for v in B]],dtype=float))))%p
        # exact determinant, no floating arithmetic in diagnostic used below
        a,b,c=([int(v[0]) for v in w] for w in (df,dg,B))
        W=sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))%p
        projections={d:rank(V[S.collev<=d],p) for d in range(1,L+1)}
        strain=[]
        # Restriction of full strain to each homogeneous degree.
        for j in range(k):strain.append(S.strain(V[:,j]))
        strain=np.asarray(strain,dtype=np.int64).transpose(1,2,0)
        strain_proj={d:rank(strain[:,R.deg<=d,:].reshape(-1,k),p) for d in range(min(4,L-2)+1)}
        rec=dict(L=L,prime=p,seed=args.seed,nunk=S.nunk,neq=S.neq,rank=S.nunk-k,
                 nullity=k,projections=projections,strain_projections=strain_proj,
                 G0=int(G[0]),W0=W,seconds=round(time.time()-ts,3))
        print(json.dumps(rec),flush=True);out.append(rec)
        Path(f'swarm/X15/runs/ranks_{args.seed}_{p}.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
