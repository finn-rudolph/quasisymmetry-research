"""t-adic order of a fixed 673-minor along the Solovev circular axis.

Exact F_p arithmetic, no numerical ranks. Writes only X26/runs.
The matrix is X25's independent cleared Cartesian Jacobian, centered at
(R,phi,z)=(1,0,t), for psi=(R^2-1)^2+2R^2 z^2 and I=1.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import time
import numpy as np
from flint import nmod_mat
sys.path.insert(0,'swarm/X25')
from solovev_certificate import seed
from independent_assembly import MHS

OUT=Path('swarm/X26/runs')


def array(M):
    return np.array([[int(M[i,j]) for j in range(M.ncols())] for i in range(M.nrows())],dtype=np.int64)


def pivots(M):
    A,r=M.rref()
    return [next(j for j in range(A.ncols()) if A[i,j]) for i in range(r)]


def sign_perm(perm):
    return -1 if sum(perm[i]>perm[j] for i in range(len(perm)) for j in range(i+1,len(perm)))%2 else 1


def evaluate(t,p,rows,cols):
    old,x=seed(9,p,zc=str(t))
    new=MHS(9,p); xx=new.pack_seed(old,x)
    residual,J=new.evaluate(xx)
    assert not np.any(residual)
    return J[np.ix_(rows,cols)]


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--degree',type=int,default=20)
    ap.add_argument('--precision',type=int,default=40);args=ap.parse_args()
    p=args.prime; degree=args.degree; ts=time.time()
    source=json.loads((OUT/'axis_minor_source.json').read_text())[0]
    rows,cols=source['rows'],source['columns'];n=len(rows)
    assert n==673
    # Use the same characteristic-zero minor at every prime.
    at_half=evaluate('1/2',p,rows,cols)
    det_half=int(nmod_mat(at_half.tolist(),p).det())
    assert det_half
    vals=[]
    for t in range(degree+1):
        vals.append(evaluate(t,p,rows,cols).reshape(-1))
        print('EVALUATED',t,flush=True)
    V=nmod_mat([[pow(t,k,p) for k in range(degree+1)] for t in range(degree+1)],p)
    coeff=(array(V.inv())@np.array(vals))%p
    for t in [degree+3,degree+7]:
        pred=(np.array([pow(t,k,p) for k in range(degree+1)],dtype=np.int64)@coeff)%p
        assert np.array_equal(pred,evaluate(t,p,rows,cols).reshape(-1))
    digest=hashlib.sha256(coeff.astype('<i8').tobytes()).hexdigest()
    A=[nmod_mat(c.reshape(n,n).tolist(),p) for c in coeff]
    assert args.precision>=degree
    A.extend(nmod_mat(n,n,p) for _ in range(args.precision-degree))
    del coeff,vals
    valuation=0;unit=1;stages=[]
    while n:
        cs=pivots(A[0]);r=len(cs)
        if r==n:
            unit=unit*int(A[0].det())%p
            stages.append(dict(size=n,rank=r,remaining_precision=len(A)-1,valuation=valuation))
            break
        if not r:
            assert len(A)>1,'insufficient t-adic precision'
            valuation+=n;A=A[1:]
            stages.append(dict(size=n,rank=0,remaining_precision=len(A)-1,valuation=valuation))
            print('DIVIDE',n,'VAL',valuation,'PREC',len(A)-1,flush=True)
            continue
        aa=array(A[0]);rs=pivots(nmod_mat(aa[:,cs].T.tolist(),p))
        rr=rs+[i for i in range(n) if i not in rs]
        cc=cs+[i for i in range(n) if i not in cs]
        arr=[array(M)[np.ix_(rr,cc)] for M in A]
        B=[nmod_mat(M[:r,:r].tolist(),p) for M in arr]
        E=[nmod_mat(M[:r,r:].tolist(),p) for M in arr]
        C=[nmod_mat(M[r:,:r].tolist(),p) for M in arr]
        D=[nmod_mat(M[r:,r:].tolist(),p) for M in arr]
        bnz=[np.any(M[:r,:r]) for M in arr]
        cnz=[np.any(M[r:,:r]) for M in arr]
        unit=unit*sign_perm(rr)*sign_perm(cc)*int(B[0].det())%p
        bi=B[0].inv();X=[];Y=[]
        for k in range(len(A)):
            rhs=E[k]
            for j in range(1,k+1):
                if bnz[j]:rhs=rhs-B[j]*X[k-j]
            X.append(bi*rhs)
            yy=D[k]
            for j in range(k+1):
                if cnz[j]:yy=yy-C[j]*X[k-j]
            Y.append(yy)
        assert not np.any(array(Y[0]))
        stages.append(dict(size=n,rank=r,pivot_rows=rs,pivot_columns=cs,
                           remaining_precision=len(A)-1,valuation=valuation))
        print('SCHUR',n,r,'VAL',valuation,'PREC',len(A)-1,flush=True)
        A=Y;n-=r
    result=dict(prime=p,minor_size=673,center='(1,0,t)',seed='psi=(R^2-1)^2+2R^2 z^2,I=1',
                rows=rows,columns=cols,determinant_at_half=det_half,
                matrix_entry_degree_bound=degree,interpolation_sha256=digest,
                working_precision=args.precision,
                independent_evaluation_checks=[degree+3,degree+7],
                valuation_mod_p=valuation,leading_coefficient_mod_p=unit,stages=stages,
                seconds=round(time.time()-ts,3))
    (OUT/f'axis_minor_valuation_{p}.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('rows','columns','stages')}),flush=True)


if __name__=='__main__':main()
