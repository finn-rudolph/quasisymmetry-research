"""Exact small-prime two-parameter GS scan, classified by top vs deep kernel.
This is only finite-field evidence. It is not a codimension proof.
"""
import sys,os,time
sys.path.insert(0,'swarm/M8');sys.path.insert(0,'swarm/L3');sys.path.insert(0,'swarm/P1');sys.path.insert(0,'swarm/M11')
import numpy as np, flint
from zj import P,Layout,build,S3,inv_mod
from serp import Ser,P as PP
from gs_seed import gs_phi
from seeds import axi
from theta import jets_from_arrays,theta,shear
assert P==PP
seed=int(sys.argv[1]) if len(sys.argv)>1 else 6106
rng=np.random.default_rng(seed); rr=lambda:int(rng.integers(1,P))
L=8;n=8;lay=Layout(L);rd=np.array([sum(m) for m in lay.rm]*4);tc=np.flatnonzero(lay.coldeg>=6);tr=np.flatnonzero(rd>=5)
def rank(A):return flint.nmod_mat(A.shape[0],A.shape[1],[int(v) for v in A.flat],P).rank()
# Nonzero pressure derivative and toroidal C. First/second free Cauchy data varied.
R0=1;f0=2;pc=[1,1,0];qc=[1,2,0];fc=[1,1,rr(),rr(),rr(),rr(),rr(),rr()];gc=[1,1,rr(),rr(),rr(),rr(),rr(),rr()]
def field(fc,gc):
    phi=gs_phi(n,R0,fc,gc,pc,qc)
    In=Ser.const(0,n)
    for j in reversed(range(len(qc))):In=In*phi+Ser.const(qc[j]*inv_mod(j+1)%P,n)
    F=(Ser.const(f0*f0%P,n)+2*In*phi).sqrt(f0)
    return axi(L-1,R0,0,phi.a,F.a)
counts=dict(generic=0,accident=0,critical=0,shear=0,deep=0,excluded=0)
start=time.time();deep=[]
for x in range(P):
    for y in range(P):
        fs=list(fc);gs=list(gc);fs[1]=x;gs[1]=y
        B=field(fs,gs);B0,D1,D2=jets_from_arrays([v.a for v in B],P)
        beta=int(B0.dot(B0))%P
        if not beta: counts['excluded']+=1;continue
        vv=D1.dot(B0)%P;cur=(beta*vv-int(B0.dot(vv))*B0)%P
        sh=shear(B0,D1,P,inv_mod);th=theta(B0,D1,D2,P)
        A,_=build(B,L,lay);ra=rank(A);rq=rank(A[np.ix_(tr,tc)])
        # All low columns except 6 Killing columns should be independent modulo top image.
        deficit=162-(ra-rq)
        if not any(cur):kind='critical'
        elif not any(sh.flat):kind='shear'
        elif not th:kind='accident'
        elif deficit:kind='deep'
        else:kind='generic'
        counts[kind]+=1
        if kind=='deep':
            item=dict(f2=x,g1=y,rankA=ra,rankQ=rq,low_deficit=deficit,theta=int(th));deep.append(item);print('DEEP',item,flush=True)
    print('row',x,'counts',counts,'seconds',round(time.time()-start,1),flush=True)
import json
out=dict(prime=P,seed=seed,counts=counts,deep=deep,parameters=dict(fc=fc,gc=gc,pc=pc,qc=qc,R0=R0,f0=f0))
with open(f'swarm/X6/runs/deep_scan_p{P}_s{seed}.json','w') as f:json.dump(out,f,indent=2)
print('FINAL',out,flush=True)
