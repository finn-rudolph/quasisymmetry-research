import sys,json,time
from decimal import Decimal
import numpy as np
import mpmath as mp
from decimal_tower import DecimalTower
from exact_tower import Tower
source=sys.argv[1];data=json.load(open(source));N,K,pl=data['N'],data['K'],data['planar']; digits=130
mp.mp.dps=digits;tw=DecimalTower(N,K,pl,digits=digits);xf=np.array([Decimal(v) for v in data['xf']],dtype=object)
D=np.zeros((tw.nfull,tw.nx));D[tw.ifree,np.arange(tw.nx)]=1
t=time.monotonic();r,J=tw.residual(xf,D);J=np.array([[tw.r.scalar(v) for v in row] for row in J],dtype=object)
print('independent precision',digits,'rawmax',max(abs(v) for v in r),'seconds',time.monotonic()-t,flush=True)
meta=[]
for nm,sz in tw.lay:meta.extend((nm,j if sz==K+1 else -1) for j in range(sz))
meta=[meta[i] for i in tw.ifree]
for cut in [-2,3,4,5]:
    cols=[i for i,(nm,d) in enumerate(meta) if d>cut]
    A=mp.matrix([[mp.mpf(str(v)) for v in row[cols]] for row in J])
    for i in range(A.rows):
        sc=max(abs(A[i,j]) for j in range(A.cols))
        if sc: 
            for j in range(A.cols):A[i,j]/=sc
    for j in range(A.cols):
        sc=max(abs(A[i,j]) for i in range(A.rows))
        if sc:
            for i in range(A.rows):A[i,j]/=sc
    sv=mp.svd(A,compute_uv=False);rank=sum(v>mp.mpf('1e-60') for v in sv)
    print('cut',cut,'shape',A.rows,A.cols,'rank60',rank,'smallest logs',[float(mp.log10(v)) for v in list(sv)[-8:]],flush=True)
