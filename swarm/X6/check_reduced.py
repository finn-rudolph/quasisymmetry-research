import sys,pickle
sys.path.insert(0,'swarm/M8')
import numpy as np
from zj import build,Layout,rank,P,inv_mod
from reduced_top import *
obj=pickle.load(open('swarm/X6/runs/top_N6.pkl','rb')); T=obj['T']; n=obj['N']; L=n+2; lay=Layout(L)
cs=np.flatnonzero(lay.coldeg>=n); rd=np.array([sum(m) for m in lay.rm]*4); rs=np.flatnonzero(rd>=n-1)
rng=np.random.default_rng(6102)
def tofp(v):
    v=s.Rational(v); return int(v.p)%P*inv_mod(int(v.q))%P
for trial in range(3):
    sub={v:int(rng.integers(1,P)) for v in params}
    for kind in ('generic','critical','sigma','accident','intersection'):
        vs=dict(sub)
        if kind=='critical': vs[a]=vs[b]=0
        if kind in ('sigma','intersection'): vs[t]=vs[p];vs[r]=-vs[q]%P
        if kind in ('accident','intersection'):
            vs[b]=0;vs[d[5]]=(-vs[a]*(vs[q]+vs[r])*inv_mod(2))%P
        field=[s.expand(v.subs(vs)) for v in B1+B2+s.Matrix([0,0,1])]
        arr=[np.zeros((L,L,L),dtype=np.int64) for _ in range(3)]
        for i,f in enumerate(field):
            for mon,v in s.Poly(f,x,y,z).terms(): arr[i][mon]=tofp(v)
        A,_=build(arr,L,lay); Q=A[np.ix_(rs,cs)]
        Ts=T.subs(vs).applyfunc(tofp); Tn=np.array(Ts).astype(np.int64)
        kt=Tn.shape[1]-rank(Tn); kq=Q.shape[1]-rank(Q)
        assert kq==kt+n+6,(kind,kt,kq)
        print('prime',P,'trial',trial,kind,'small nullity',kt,'full nullity',kq,flush=True)
print('PASS reduced/full kernel counts at all 15 jets',flush=True)
