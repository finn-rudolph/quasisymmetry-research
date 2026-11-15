"""Right-inverse algebra and actual-tower correction test near the K17 zero."""
import sys,json
sys.path.insert(0,'swarm/X1')
from decimal import Decimal as D,getcontext
import numpy as np
from exact_tower import Tower
from arb_tower import ArbTower
from operator_jacobian import operator_jacobian,differential_orders
from s4_correction import right_inverse,correct
getcontext().prec=160
src='swarm/X14/runs/decimal_N5_K17_pl1_s2017.json';data=json.load(open(src));K=data['K']
tw=ArbTower(5,K,True,digits=190);mod=Tower(5,K,65537,True)
x=np.array([D(v) for v in data['xf']],dtype=object)
_,Jm=operator_jacobian(mod,mod.random(14),orders=differential_orders(mod))
fixed={tw.sl[nm].start for nm in ['g2','g4','lam2','lam4','j3']}|{tw.sl['sig'].start+1}
keep=[j for j,c in enumerate(tw.ifree) if c not in fixed and np.any(Jm[:,j])];idx=tw.ifree[keep]
def arr(v):return np.array([D(a.mid().str(165,radius=False,more=True)) if hasattr(a,'mid') else D(str(a)) for a in v.flat],dtype=object).reshape(v.shape)
r,J=operator_jacobian(tw,x,orders=differential_orders(tw));r=arr(r);J=arr(J[:,keep])
rows=np.array([i for i,v in enumerate(tw.labels) if v[0]!='phi6'])
sc=np.array([max(D(1),abs(x[i])) for i in idx],dtype=object)
weights=np.array([1/max(D(1),max(abs(a) for a in row)) for row in J*sc[None,:]],dtype=object)
B=right_inverse(J,sc,weights,rows,160)
defect=max(abs(a) for a in (J[rows]@B-np.eye(len(rows),dtype=int)).flat)
assert defect<D('1e-130'),defect
z=np.array([sc[q]*D((-1)**q)/D(q+1) for q in range(len(idx))],dtype=object)
z-=B@(J[rows]@z);z/=max(abs(a/b) for a,b in zip(z,sc))
trial=x.copy();trial[idx]+=D('1e-5')*z
values=lambda y:arr(tw.residual(y)[0])
rr=values(trial);units=[tw.sl['sig'].start+1]+[tw.sl[n].start for n in ['kap','j1','P1']]
valid=lambda y:all(abs(y[q])>D('.05') for q in units)
trial,rr,info=correct(trial,rr,idx,B,rows,weights,values,D('1e-70'),valid,20)
assert info['target_met'] and D(info['after'])<D(info['before'])
qnorm=sum(v*v for i,v in enumerate(rr*weights) if i not in rows).sqrt()
assert qnorm>D('1e-15') # actual perturbed S4 point, not a claimed S5 zero
out=dict(source=src,inverse_defect=str(defect),correction=info,phi6_norm=str(qnorm),status='PASS')
json.dump(out,open('swarm/X14/runs/check_s4_correction.json','w'),indent=2);print(json.dumps(out),flush=True)
