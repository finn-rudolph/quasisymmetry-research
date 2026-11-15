"""Exact fast Schur/curve certificate for an A8 top block. All arithmetic mod zj.P.
A random affine 2-jet curve is only used to generate vectors in the PROVED saturated image.
A result is certified only when they span its full known dimension.
"""
import sys
sys.path.insert(0,'swarm/M8')
import numpy as np,flint
from zj import P,build,Layout

def fm(A):return flint.nmod_mat(A.shape[0],A.shape[1],[int(v)%P for v in A.flat],P)
def ar(F):return np.array(F.tolist(),dtype=np.int64).reshape(F.nrows(),F.ncols())
def rank(A):return fm(A).rank()
def rref(A):
    f,k=fm(A).rref();v=ar(f);p=[int(np.flatnonzero(v[i])[0]) for i in range(k)];return k,p,v

def ker(A):
    f,n=fm(A).nullspace();return ar(f)[:,:n]
def mm(A,B):return (A%P).dot(B%P)%P

def get(A,B,lay=None,seed=1):
    lay=lay or Layout(8);rd=np.array([sum(m) for m in lay.rm]*4)
    tc=np.flatnonzero(lay.coldeg>=6);lc=np.flatnonzero(lay.coldeg<6)
    tr=np.flatnonzero(rd>=5);lr=np.flatnonzero(rd<5)
    Q=A[np.ix_(tr,tc)];rq,J,_=rref(Q);J=np.array(J)
    _,I,_=rref(Q[:,J].T);I=np.array(I)
    Jc=np.array(sorted(set(range(Q.shape[1]))-set(J)));Ic=np.array(sorted(set(range(Q.shape[0]))-set(I)))
    qi=ar(fm(Q[np.ix_(I,J)]).inv())
    K=np.zeros((Q.shape[1],len(Jc)),dtype=np.int64);K[Jc]=np.eye(len(Jc),dtype=np.int64);K[J]=-mm(qi,Q[np.ix_(I,Jc)])%P
    Pi=np.zeros((len(Ic),Q.shape[0]),dtype=np.int64);Pi[:,Ic]=np.eye(len(Ic),dtype=np.int64);Pi[:,I]=-mm(Q[np.ix_(Ic,J)],qi)%P
    assert not mm(Q,K).any() and not mm(Pi,Q).any()
    KL=ker(A[np.ix_(lr,lc)]);O=mm(mm(Pi,A[np.ix_(tr,lc)]),KL);ro=rank(O)
    ra=rank(A);target=310-rq;Dall=np.zeros((len(Ic),0),dtype=np.int64)
    rng=np.random.default_rng(seed);dims=[]
    for trial in range(3):
        arr=[np.zeros_like(bb.a if hasattr(bb,'a') else bb) for bb in B]
        for bb in arr:
            for i in range(3):
                for j in range(3-i):
                    for k in range(3-i-j):
                        if 1<=i+j+k<=2:bb[i,j,k]=int(rng.integers(0,P))
        At,_=build(arr,8,lay);At[3*lay.nr1:]=0 # divergence has no field dependence
        Qt=At[np.ix_(tr,tc)]
        aa=Qt[np.ix_(I,J)];bb=mm(Qt[I],K);cc=mm(Pi,Qt[:,J]);dd=mm(mm(Pi,Qt),K)
        qqb=mm(qi,bb)
        G=[np.zeros_like(dd),dd,-mm(cc,qqb)%P,mm(mm(cc,qi),mm(aa,qqb))]
        for m in range(1,4):
            cond=np.zeros(((m-1)*len(Ic),m*len(Jc)),dtype=np.int64)
            for i in range(1,m):
                for j in range(1,i+1):cond[(i-1)*len(Ic):i*len(Ic),(i-j)*len(Jc):(i-j+1)*len(Jc)]=G[j]
            de=np.zeros((len(Ic),m*len(Jc)),dtype=np.int64)
            for j in range(1,m+1):de[:,(m-j)*len(Jc):(m-j+1)*len(Jc)]=G[j]
            dm=mm(de,ker(cond)) if m>1 else de
            Dall=np.hstack([Dall,dm])%P
            _,piv,_=rref(Dall);Dall=Dall[:,piv]
            assert Dall.shape[1]<=target,(rq,target,Dall.shape[1])
        dims.append(Dall.shape[1])
        if Dall.shape[1]==target:break
    inter=rank(Dall)+ro-rank(np.hstack([Dall,O]))
    low_projection=[]
    if inter or 162-(ra-rq):
        qlow=mm(Pi,A[np.ix_(tr,lc)])
        loweq=np.vstack([A[np.ix_(lr,lc)],mm(ker(Dall.T).T,qlow)])
        lowker=ker(loweq)
        low_projection=[rank(lowker[lay.coldeg[lc]<=j]) for j in range(6)]
    return dict(rankA=ra,rankQ=rq,targetE=target,foundE=rank(Dall),O=ro,intersection=inter,
                low_deficit=162-(ra-rq),augmented_rank=ra+rank(Dall)-inter,curve_dims=dims,
                certified=rank(Dall)==target,low_projection=low_projection)
