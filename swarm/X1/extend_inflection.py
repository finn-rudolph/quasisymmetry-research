"""Fresh-AD affine extension of the regularized S4 tower; see inflection_affine.md.
Arb midpoints drive a numerical linear solve, never an existence assertion.
Every row, including all point equations, is independently recomputed after it.
"""
import sys,json,time,os
from decimal import Decimal,getcontext
import numpy as np
from arb_tower import ArbTower
from cached_extension import remap
from decimal_linear import solve

source=sys.argv[1];target=int(sys.argv[2]);digits=int(sys.argv[3]) if len(sys.argv)>3 else 320
getcontext().prec=digits;data=json.load(open(source))
N,K0,pl=data['N'],data['K'],data['planar'];assert N==4 and K0>=18 and data['infl']
old=ArbTower(N,K0,pl,True,digits=digits+30)
xf=np.array([Decimal(v) for v in data['xf']],dtype=object);start=time.monotonic()

def dec(v):return Decimal(v.mid().str(digits+5,radius=False,more=True)) if hasattr(v,'mid') else Decimal(str(v))
def arr(a):return np.array([dec(v) for v in a.ravel()],dtype=object).reshape(a.shape)
def norm(v):return sum(a*a for a in v).sqrt()

cache=None
if os.environ.get('X1_INFL_CACHE','0')=='1':
    assert K0>=42
    from inflection_cache import make_cache,high_matrix
    ref=ArbTower(N,43,pl,True,digits=digits+30)
    cache=make_cache(ref,arr(remap(old,xf,ref)))
    print('FIXED INFLECTION CACHE READY seconds',round(time.monotonic()-start,2),flush=True)

for K in range(K0+1,target+1):
    t=time.monotonic();tw=ArbTower(N,K,pl,True,digits=digits+30)
    # New highest slots come from the Arb tower's scalar zero. Convert them
    # back to exact decimal center coordinates before numerical updates/saving.
    xx=arr(remap(old,xf,tw))
    h=max(K-14,15,(K+14)//2+1)
    idx=np.array([tw.sl[nm].start+k for nm,sz in tw.lay
        if sz==K+1 and np.any(tw.free[tw.sl[nm]]) for k in range(h,K+1)])
    if cache is not None:
        cached_idx,J=high_matrix(tw,cache,h);assert np.array_equal(idx,cached_idx)
        r,_=tw.residual(xx)
    else:
        D=np.zeros((tw.nfull,len(idx)),dtype=int);D[idx,np.arange(len(idx))]=1
        r,J=tw.residual(xx,D)
    r,J=arr(r),arr(J)
    rownorm=np.array([max(abs(v) for v in row) for row in J],dtype=object)
    live=rownorm>Decimal(10)**(-(digits//2));A=J[live];b=-r[live]
    rs=1/rownorm[live];A=A*rs[:,None];b=b*rs
    # Do not treat tiny residual-induced directions near an algebraic solution
    # stratum as genuine pivots. All rows are still tested after the correction.
    delta,rank=solve(A,b,threshold=Decimal('1e-80'))
    tops={tag:v for tag,size,v in tw.groups}
    oldrows=np.array([tag.startswith('pt_') or k<tops[tag] for tag,harm,k in tw.labels])[live]
    _,oldrank=solve(A[oldrows],np.full(int(oldrows.sum()),Decimal(0),dtype=object),threshold=Decimal('1e-80'))
    defect=norm(A@delta-b)/max(norm(b),Decimal('1e-250'))
    xx[idx]+=delta;rr,_=tw.residual(xx);rr=arr(rr);raw=max(abs(v) for v in rr)
    pts=[i for i,label in enumerate(tw.labels) if label[0].startswith('pt_')]
    point=max(abs(v) for v in rr[pts])
    incompatible=defect>Decimal('1e-60') and raw>Decimal('1e-100')
    print('EXTEND',K,'h',h,'rank',rank,'old_rank',oldrank,'extension_rank',rank-oldrank,'active_rows',int(live.sum()),'cols',len(idx),
        'linear_defect',f'{defect:.5E}','rawmax',f'{raw:.5E}',
        'point_rawmax',f'{point:.5E}','seconds',round(time.monotonic()-t,2),flush=True)
    if K in (43,50,60,65,75) or K==target or incompatible:
        out=f'swarm/X1/runs/decimal_N{N}_K{K}_pl{int(pl)}_infl_extended.json'
        with open(out,'w') as f:json.dump(dict(N=N,K=K,planar=pl,infl=True,digits=digits,
            status='affine_extended',rawmax=str(raw),linear_defect=str(defect),
            xf=[str(v) for v in xx]),f,indent=2)
    if incompatible:
        print('STOP: this fixed lower seed failed numerical compatibility; no universal obstruction',flush=True);break
    old,xf=tw,xx
print('DONE elapsed',round(time.monotonic()-start,2),flush=True)
