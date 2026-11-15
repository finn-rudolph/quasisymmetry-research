"""Independent modular audit of tail_geometry.md Lemma T, formula (10).

Only writes X18/runs. Reads M19 algebra and X18 analytic Jacobian assembly.
Two explicitly constructed rational 2-jets have u=a(p)K at first order,
with a'/a=lambda=0 or 1. These are transfer controls, not field candidates.
"""
import json
from pathlib import Path
import sys
import time
import numpy as np
from flint import nmod_mat
sys.path.insert(0, 'swarm/M19')
from cart import Cart, nullspace
from linearize import jacobian


def make_low(S, lam):
    R, p = S.R, S.p
    c, d = 2, 11
    A = np.array([[3, 4, 5], [-9, -10, 14], [4, 14, 7]], dtype=np.int64)
    H = np.array([[13, -6, -3], [-6, 19-lam, -4], [-3, -4, -5]], dtype=np.int64)
    xx=[]
    for j in range(3):
        v=R.zero(); m=[0,0,0];m[j]=1;v[R.idx[tuple(m)]]=1;xx.append(v)
    pr=xx[0].copy()
    for i in range(3):
        for j in range(3):pr=(pr+int(H[i,j])*pow(2,-1,p)*R.mul(xx[i],xx[j]))%p
    B=[sum((int(A[i,j])*xx[j] for j in range(3)),R.zero())%p for i in range(3)]
    B[2][0]=1
    cv=np.zeros(S.L+1,dtype=np.int64);dv=cv.copy()
    cv[0]=c;cv[1]=d+lam*c;dv[0]=d
    X=S.pack(pr,B,cv,dv)%p
    assert not S.residual(X)[S.rowlev<=2].any()
    f=S.fields(X);U=np.array([[R.d(f['u'][i],j)[0] for j in range(3)] for i in range(3)],dtype=np.int64)
    u0=np.array([0,-1,c],dtype=np.int64)
    skew=(U-lam*np.outer(u0,[1,0,0]))%p
    assert not ((skew+skew.T)%p).any()
    G=int(S.adv(f['B'],f['F'])[0]);assert G==14
    return X,A,xx,c,U


def run():
    records=[];started=time.time()
    for p in [32003,32009]:
        S=Cart(9,p=p);R=S.R
        for lam in [0,1]:
            X,A,xx,c,U=make_low(S,lam);J=jacobian(S,X);r0=S.residual(X)
            u0=[0,-1,c]
            def Du(v):return (-R.d(v,1)+c*R.d(v,2))%p
            for L in [6,7,8,9]:
                n=L-1;rn=S.level_rows(n);cn=S.level_cols(n);rl=S.level_rows(L)
                Sig=J[np.ix_(rn,cn)];K=nullspace(Sig,p)
                assert K.shape[1]==n+7
                Cc=S.ccal_matrix([0,0,1],u0,L)
                T=Cc@((J[np.ix_(rl,cn)]@K)%p)%p
                expected=np.zeros_like(T);all_z_zero=True;affine_checks=True
                for col in range(K.shape[1]):
                    V=np.zeros(S.nunk,dtype=np.int64);V[cn]=K[:,col]
                    q,b,cv,dv=S.unpack(V);gamma=int(cv[n-1]);delta=int(dv[n-2])
                    bs=[R.zero(),R.zero(),R.zero()]
                    bs[1][R.idx[(n-1,0,0)]]=(-pow(n-1,-1,p))%p
                    grad_h=[(b[i]-delta*bs[i])%p for i in range(3)]
                    h=sum((R.mul(xx[i],grad_h[i]) for i in range(3)),R.zero())%p
                    h=h*pow(n,-1,p)%p
                    assert all(not ((R.d(h,i)-grad_h[i])%p).any() for i in range(3))
                    assert not S.lap(h).any()
                    assert not Du(R.d(h,2)).any()
                    contraction=sum((int(A[i,j])*R.d(R.d(h,i),j) for i in range(3) for j in range(3)),R.zero())%p
                    lapq=S.lap(q)
                    out=(-2*c*int(A[2,2])*R.d(lapq,0)+2*int(A[0,2])*R.d(lapq,1)+4*Du(contraction))%p
                    out[R.idx[(n-3,0,0)]]=(out[R.idx[(n-3,0,0)]]+2*int(A[2,2])*(n-2)*((n-1)*gamma-(1+c*c)*delta))%p
                    expected[:,col]=S.deg_part(out,n-3)
                    assert not R.d(out,2).any()
                    # Independent exact differences at this equation level.
                    assert np.array_equal((S.residual((X+V)%p)[rl]-r0[rl])%p,J[rl]@V%p)
                assert np.array_equal(T,expected)
                rank=int(nmod_mat(T.tolist(),p).rank());assert rank==L-3
                zrows=[i for i,m in enumerate([m for m in R.mons if sum(m)==L-4]) if m[2]>0]
                assert not T[zrows].any()
                rec=dict(prime=p,lambda_value=lam,L=L,symbol_kernel_dimension=K.shape[1],transfer_rank=rank,
                         expected_rank=L-3,formula_all_columns=True,all_outputs_B0_invariant=True,
                         exact_affine_differences=True,base_G=14,base_C=c,nonzero_strain=bool(lam),
                         elapsed_seconds=round(time.time()-started,3))
                records.append(rec);print(json.dumps(rec),flush=True)
                Path('swarm/X18/runs/transfer_check.json').write_text(json.dumps(records,indent=2)+'\n')
    print('PASS: 16 exact modular transfer audits, all symbol columns, formula (10) and B0-invariant image.',flush=True)

if __name__=='__main__':run()
