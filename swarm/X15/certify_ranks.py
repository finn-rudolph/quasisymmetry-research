"""Independent factorial assembly and exact minors for symmetric vacuum jets.

Uses rational polynomial coefficients from X12, independently of M16's dense
derivative assembly. A modular nonzero minor is an exact Q lower rank bound;
the matching upper bound is the explicit family in theorem.md.
"""
import argparse, hashlib, json, sys, time
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import nmod_mat
sys.path.insert(0,'swarm/X12')
from rational import assemble
sys.path.insert(0,'swarm/M16')
from seeds import axisym,transl,x,y

def qmod(x,p):
    x=Fraction(x);return x.numerator*pow(x.denominator,-1,p)%p

def pivots(M):
    A,r=M.rref();piv=[]
    for i in range(r):
        piv.append(next(j for j in range(A.ncols()) if A[i,j]))
    return piv

def seed(L,p,name):
    if name=='simple':return axisym(L,1,[0,1],1,1,p=p)
    if name=='generic':return axisym(L,1,['1/3','1/2','-1/5','1/7'],'3/2','1/5',p=p)
    if name=='affine':return transl(L,1,x+2*y+(x*x-y*y)/2,p=p)
    raise ValueError(name)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--levels',default='9,10,11')
    ap.add_argument('--seeds',default='simple,affine,generic')
    ap.add_argument('--primes',default='32003,32009');args=ap.parse_args()
    output=[]
    for L in map(int,args.levels.split(',')):
        S,terms,linear=assemble(L)
        for name in args.seeds.split(','):
            for p in map(int,args.primes.split(',')):
                ts=time.time();Sp,X=seed(L,p,name)
                A=np.zeros((S.neq,S.nunk),dtype=np.int64);b=np.zeros(S.neq,dtype=np.int64)
                b[0]=-1
                for (r,c,u),v in terms.items():
                    z=qmod(v,p);A[r,c]=(A[r,c]+z*int(X[u]))%p
                    A[r,u]=(A[r,u]+z*int(X[c]))%p
                    b[r]=(int(b[r])+z*int(X[c])*int(X[u]))%p
                for r,c,v in linear:
                    z=qmod(v,p);A[r,c]=(A[r,c]+z)%p;b[r]=(int(b[r])+z*int(X[c]))%p
                assert not np.any(b%p)
                assert np.array_equal(A,Sp.jacobian(X))
                M=nmod_mat(A.tolist(),p);cols=pivots(M)
                MC=nmod_mat(A[:,cols].tolist(),p);rows=pivots(MC.transpose())
                square=nmod_mat(A[np.ix_(rows,cols)].tolist(),p);det=int(square.det())
                expected=S.nunk-(3*L+14)
                assert len(cols)==len(rows)==expected and det
                rec=dict(L=L,seed=name,prime=p,rank=expected,nullity=3*L+14,
                         determinant_residue=det,rows=rows,columns=cols,
                         matrix_sha256=hashlib.sha256(A.astype('<i8').tobytes()).hexdigest(),
                         independent_assembly_agrees=True,seed_residual_zero=True,
                         seconds=round(time.time()-ts,4))
                output.append(rec)
                print(json.dumps({k:v for k,v in rec.items() if k not in ('rows','columns')}),flush=True)
                Path('swarm/X15/runs/rank_certificates.json').write_text(json.dumps(output,indent=2)+'\n')

if __name__=='__main__':main()
