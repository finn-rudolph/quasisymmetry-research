# Last updated 2026-11-26 23:50 by X47
"""Dimensions and dual kernel of the K65 multiplication space at one z. Determine which columns need exact identities."""
import argparse,json,sys
import numpy as np
from pathlib import Path
from flint import nmod_mat
from supp import data_b
def matrix(rows,supp,p,at):
    mons=sorted({tuple(i+j for i,j in zip(m,mu)) for row,ss in zip(rows,supp) for _,m in row for mu in ss})
    idx={m:i for i,m in enumerate(mons)}
    A=np.zeros((len(mons),sum(map(len,supp))),dtype=np.int64)
    col=0
    for f,ss in zip(rows,supp):
        vals={}
        for (k,m),c in f.items():
            vals[m]=(vals.get(m,0)+int(c.numerator)*pow(int(c.denominator),-1,p)*pow(at,k,p))%p
        for mu in ss:
            for m,v in vals.items():
                e=tuple(i+j for i,j in zip(m,mu))
                A[idx[e],col]=v
            col+=1
    return mons,nmod_mat(A.tolist(),p)
if __name__=='__main__':
    _,rows,target=data_b(sys.argv[1])
    ss=json.loads(Path(sys.argv[2]).read_text())
    p=65521
    mons,A=matrix(rows,ss,p,177)
    B=A.transpose()
    N,dim=B.nullspace()
    print('rows',A.nrows(),'cols',A.ncols(),'rank',A.rank(),'left nullity',dim)
    for j in range(dim):
        supp=[m for i,m in enumerate(mons) if N[i,j]]
        print(j,'nonzero', len(supp),'t-exponents',sorted(set(m[0] for m in supp)),'support extrema',min(supp),max(supp))
