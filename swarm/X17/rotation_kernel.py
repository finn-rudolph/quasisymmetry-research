"""Lie_K action on projected rotation-kernel witness jets, exact mod p."""
import json
from pathlib import Path
import numpy as np
from flint import nmod_mat
from rotation_seed import seed,nullspace
from gaussian_certificate import pivots
from vj import Stage

def main():
    p=32003;L=12;S=Stage(L,p);R=S.R;X,e1=seed(S,(1,0));_,e2=seed(S,(0,1));J=S.jacobian(X);N=nullspace(J,p)
    chi,K=S.fields(X);usel=[i for i,c in enumerate(S.cols) if c[0]=='u' and c[1]<=9]
    columns=[]
    for j in range(6):
        v=[R.zero() for _ in range(3)]
        if j<3:v[j][0]=1
        else:
            a=j-3
            # Killing rotations about the expansion point.
            v[(a+1)%3][R.idx[tuple(1 if k==(a+2)%3 else 0 for k in range(3))]]=-1%p
            v[(a+2)%3][R.idx[tuple(1 if k==(a+1)%3 else 0 for k in range(3))]]=1
        columns.append(S.pack(R.zero(),v))
    columns.extend([e1,e2]);Z=np.column_stack(columns+[N[:,j] for j in range(N.shape[1])])%p
    cp=pivots(nmod_mat(Z[usel].tolist(),p));Z=Z[:,cp];low=Z[usel];rows=pivots(nmod_mat(low.tolist(),p).transpose())
    Lie=[]
    for col in Z.T:
        _,v=S.fields(col);kv=[]
        for i in range(3):kv.append(R.red(sum(R.mul(K[j],R.d(v[i],j))-R.mul(v[j],R.d(K[i],j)) for j in range(3))))
        Lie.append(S.pack(R.zero(),kv)[usel])
    Lie=np.asarray(Lie,dtype=np.int64).T
    A=nmod_mat(low[rows].tolist(),p).inv()*nmod_mat(Lie[rows].tolist(),p)
    assert nmod_mat(low.tolist(),p)*A==nmod_mat(Lie.tolist(),p)
    rr=[[int(A[i,j]) for j in range(A.ncols())] for i in range(A.nrows())]
    rec=dict(L=L,prime=p,projected_witness_dimension=len(cp),selected_columns=cp,
             Lie_matrix=rr,charpoly=str(A.charpoly()),
             extra_block=[row[6:] for row in rr[6:]],ranks=[(A**k).rank() for k in [1,2,3,4]])
    Path('swarm/X17/runs/rotation_kernel.json').write_text(json.dumps(rec,indent=2)+'\n');print(json.dumps(rec),flush=True)

if __name__=='__main__':main()
