"""Sequential affine extension of a solved N4 K30 planar control to K75.
The numerical RHS compatibility is checked at every extension; failure rejects
this seed's extension only. No nonlinear search or division by tiny pivots is hidden.
"""
import sys,json,time
from decimal import Decimal,getcontext
import numpy as np
from decimal_tower import DecimalTower
from cached_extension import make_cache,high_matrix,remap
from decimal_linear import solve

source=sys.argv[1];target=int(sys.argv[2]);digits=int(sys.argv[3]) if len(sys.argv)>3 else 300
getcontext().prec=digits;data=json.load(open(source));N=data['N'];K0=data['K'];pl=data['planar']
assert N==4 and K0>=30
old=DecimalTower(N,K0,pl,digits=digits);xf=np.array([Decimal(v) for v in data['xf']],dtype=object)
ref=DecimalTower(N,24,pl,digits=digits);t0=time.monotonic();cache=make_cache(ref,remap(old,xf,ref))
print('CACHE BUILT seconds',round(time.monotonic()-t0,2),'digits',digits,flush=True)
with open('swarm/X1/runs/control_operator_cache.json','w') as f:
    json.dump({str(k):[[str(v) for v in row] for row in A] for k,A in cache.items()},f)

def norm(v):return sum(a*a for a in v).sqrt()

for K in range(K0+1,target+1):
    t=time.monotonic();tw=DecimalTower(N,K,pl,digits=digits);xx=remap(old,xf,tw);r,_=tw.residual(xx)
    idx,J=high_matrix(tw,cache,K-10)
    # Do not magnify roundoff in zero rows; every row is still recomputed below.
    rownorm=np.array([max(abs(v) for v in row) for row in J],dtype=object)
    live=rownorm>Decimal(10)**(-(digits//2));A=J[live];b=-r[live]
    sc=np.array([Decimal(1)/max(max(abs(v) for v in row),Decimal('1e-250')) for row in A],dtype=object)
    delta,rank=solve(A*sc[:,None],b*sc)
    defect=norm((A@delta-b)*sc)/max(norm(b*sc),Decimal('1e-250'))
    xx[idx]+=delta;rr,_=tw.residual(xx);raw=max(abs(v) for v in rr)
    incompatible=defect>Decimal('1e-60') and raw>Decimal('1e-100')
    print('EXTEND',K,'rank',rank,'active_rows',int(live.sum()),'cols',len(idx),'rhs_norm',f'{norm(b*sc):.5E}','linear_defect',f'{defect:.5E}','rawmax',f'{raw:.5E}','seconds',round(time.monotonic()-t,2),flush=True)
    out=f'swarm/X1/runs/decimal_N{N}_K{K}_pl{int(pl)}_extended.json'
    if K in (40,50,60,65,75) or K==target or incompatible:
        with open(out,'w') as f:json.dump(dict(N=N,K=K,planar=pl,digits=digits,status='affine_extended',rawmax=str(raw),linear_defect=str(defect),xf=[str(v) for v in xx]),f,indent=2)
    if incompatible:
        print('STOP: incompatible extension to the working accuracy, not a universal obstruction',flush=True);break
    old,xf=tw,xx
print('DONE elapsed',round(time.monotonic()-t0,2),flush=True)
