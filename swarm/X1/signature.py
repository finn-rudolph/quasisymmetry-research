"""Inspect derivative signatures of the harmonic ODEs (Phi' = 0)."""
import sys,json,itertools
import numpy as np
from exact_tower import Tower
from rank_mod import rankmod
N,K,p,planar,infl=map(int,sys.argv[1:6])
tw=Tower(N,K,p,bool(planar),bool(infl)); xf=tw.random(1); r,J=tw.jacobian(xf)
meta=[]
for nm,sz in tw.lay: meta.extend((nm,j if sz==K+1 else -1) for j in range(sz))
meta=[meta[i] for i in tw.ifree]; fun=[nm for nm,sz in tw.lay if sz==K+1 and np.any(tw.free[tw.sl[nm]])]
rows=[i for i,lab in enumerate(tw.labels) if lab[2]==1 and lab[0].startswith('phi')]
S=np.full((len(rows),len(fun)),-999,int)
for i,ri in enumerate(rows):
    for j,nm in enumerate(fun):
        ds=[d for c,(name,d) in enumerate(meta) if nm==name and J[ri,c]!=0]
        if ds:S[i,j]=max(ds)
print('functions',fun,'equations',[tw.labels[i] for i in rows],flush=True)
print('signature',S.tolist(),flush=True)
if len(fun)<=4 and len(rows)>=len(fun):
    for eqs in itertools.combinations(range(len(rows)),len(fun)):
        sig=S[list(eqs)]; best=max(itertools.permutations(range(len(fun))),key=lambda perm:sum(sig[i,j] for i,j in enumerate(perm)))
        val=sum(sig[i,j] for i,j in enumerate(best)); c=np.zeros(len(fun),int)
        # Canonical offsets for this assignment, inequalities d_j-c_i >= sigma_ij.
        for _ in range(100):
            d=np.max(sig+c[:,None],axis=0); cn=np.array([d[j]-sig[i,j] for i,j in enumerate(best)])
            if np.array_equal(c,cn):break
            c=cn
        print('subsystem',eqs,'matching',best,'Jacobi',int(val),'row offsets',c.tolist(),'column orders',d.tolist(),flush=True)
        if max(c)>K-15:continue
        chosen=[next(i for i,lab in enumerate(tw.labels) if lab[0:2]==tw.labels[rows[eq]][0:2] and lab[2]==1+int(cc)) for eq,cc in zip(eqs,c)]
        cols=[meta.index((nm,int(dd))) for nm,dd in zip(fun,d)]
        A=J[np.ix_(chosen,cols)]
        print('leading rank',rankmod(A,p),'size',len(A),flush=True)
