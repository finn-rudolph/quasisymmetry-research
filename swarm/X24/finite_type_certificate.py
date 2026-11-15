"""Two-prime nonzero rational minors for the level6..10 MHS block.

The rational Z5 is checked independently by rational_lowjet.py. Nonzero
minor gives a Q rank lower bound; upper bounds require the written tail
construction in transfer_derivation.md, not a modular rank assumption.
"""
import hashlib
import json
import sys
import time
from fractions import Fraction
import numpy as np
sys.path.insert(0,'swarm/M19')
from cart import Cart, inv, rank
sys.path.insert(0,'swarm/X18')
from linearize import jacobian, directional

def pivot_minor(A,p):
    M=A.copy()%p;rows=np.arange(len(M));rr=0;pc=[];pr=[]
    for c in range(M.shape[1]):
        ix=np.flatnonzero(M[rr:,c])
        if not len(ix):continue
        k=rr+ix[0]
        if k!=rr:
            M[[rr,k]]=M[[k,rr]];rows[[rr,k]]=rows[[k,rr]]
        pr.append(int(rows[rr]));pc.append(c)
        M[rr]=M[rr]*inv(M[rr,c],p)%p
        nz=np.flatnonzero(M[rr+1:,c])+rr+1
        if len(nz):M[nz]=(M[nz]-np.outer(M[nz,c],M[rr]))%p
        rr+=1
        if rr==len(M):break
    return pr,pc

def det_mod(A,p):
    A=A.copy()%p;v=1
    for j in range(len(A)):
        k=j+np.flatnonzero(A[j:,j])[0]
        if k!=j:A[[j,k]]=A[[k,j]];v=-v
        aj=int(A[j,j]);v=v*aj%p
        if j+1<len(A):
            co=A[j+1:,j]*inv(aj,p)%p
            A[j+1:]=(A[j+1:]-np.outer(co,A[j]))%p
    return int(v%p)

low=json.load(open('swarm/X24/runs/rational_generic_Z5.json'))
out={'rational_low_jet':'rational_generic_Z5.json','stage':10,'n':6,'certificates':[]}
t0=time.time()
for p in (32003,32009):
    S=Cart(10,p);X=np.zeros(S.nunk,dtype=np.int64)
    for i,val in enumerate(low['values']):
        q=Fraction(val);assert q.denominator%p
        X[i]=q.numerator*inv(q.denominator,p)%p
    assert not S.residual(X)[S.rowlev<=5].any()
    J=jacobian(S,X)
    rr=np.flatnonzero(S.rowlev>=6);cc=np.flatnonzero(S.collev>=6)
    M=J[np.ix_(rr,cc)];tail=M[:,S.collev[cc]>=7]
    rng=np.random.default_rng(p);v=np.zeros(S.nunk,dtype=np.int64)
    v[cc]=rng.integers(0,p,len(cc))
    assert np.array_equal(J@v%p,directional(S,X,v))
    assert np.array_equal(((S.residual((X+v)%p)-S.residual(X))%p)[rr],M@v[cc]%p)
    ri,ci=pivot_minor(M,p)
    assert len(ri)==769
    det=det_mod(M[np.ix_(ri,ci)],p);assert det
    rt=rank(tail,p);assert rt==676
    cert=dict(prime=p,full_shape=list(M.shape),tail_shape=list(tail.shape),
              rank_lower_bound=len(ri),tail_rank_sample=rt,
              selected_block_rows=ri,selected_block_columns=ci,
              selected_global_rows=rr[ri].tolist(),selected_global_columns=cc[ci].tolist(),
              minor_determinant_mod_p=det,matrix_sha256=hashlib.sha256(M.tobytes()).hexdigest(),
              low_rows_zero=True,dual_check=True,affine_finite_difference_check=True)
    out['certificates'].append(cert)
    print(json.dumps({k:v for k,v in cert.items() if not k.startswith('selected_')}),flush=True)
out['seconds']=time.time()-t0
with open('swarm/X24/runs/finite_type_certificates.json','w') as f:json.dump(out,f,indent=2)
print('DONE two nonzero 769-minors over Q; Q upper bound requires proved 26-dimensional tail family.',flush=True)
