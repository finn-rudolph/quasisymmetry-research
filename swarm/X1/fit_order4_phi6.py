"""Affine S5 correction in all order4 planar data; see order4_affinity.md."""
import sys,json,time
from decimal import Decimal,getcontext
import numpy as np
from arb_tower import ArbTower
from decimal_tower import DecimalTower
from exact_tower import Tower
from cached_extension import remap
from decimal_linear import solve

source=sys.argv[1] if len(sys.argv)>1 else 'swarm/X1/runs/decimal_N4_K75_pl1_extended.json'
Ks=list(map(int,sys.argv[2].split(','))) if len(sys.argv)>2 else [14,18,22,30]
digits=250;getcontext().prec=digits;data=json.load(open(source));assert not data.get('infl',False)
old=Tower(data['N'],data['K'],0,True);xf=np.array([Decimal(v) for v in data['xf']],dtype=object)
def dec(v):return Decimal(v.mid().str(digits+5,radius=False,more=True)) if hasattr(v,'mid') else Decimal(str(v))
def arr(a):return np.array([dec(v) for v in a.ravel()],dtype=object).reshape(a.shape)
def norm(v):return sum(a*a for a in v).sqrt()
for K in Ks:
    t=time.monotonic();tw=ArbTower(5,K,True,digits=digits+30);x=arr(remap(old,xf,tw))
    idx=np.array([i for nm in ('g4','c4','P3','lam4') for i in range(tw.sl[nm].start,tw.sl[nm].stop) if tw.free[i]])
    D=np.zeros((tw.nfull,len(idx)),dtype=int);D[idx,np.arange(len(idx))]=1
    r,J=tw.residual(x,D);r,J=arr(r),arr(J)
    rows=np.array([i for i,label in enumerate(tw.labels) if label[0] in ('phi5','phi6')])
    A=J[rows];b=-r[rows]
    rs=np.array([Decimal(1)/max(Decimal(1),max(abs(v) for v in row)) for row in A],dtype=object)
    delta,rank=solve(A*rs[:,None],b*rs,threshold=Decimal('1e-80'))
    defect=norm((A@delta-b)*rs)/max(norm(b*rs),Decimal('1e-200'))
    x[idx]+=delta;rr,_=tw.residual(x);rr=arr(rr);raw=max(abs(v) for v in rr)
    status='affine_compatible' if raw<Decimal('1e-100') else 'affine_incompatible_to_working_precision'
    if status=='affine_compatible':
        check=DecimalTower(5,K,False,digits=digits+50);rd,_=check.residual(x)
        checked=max(abs(v) for v in rd)
        print('INDEPENDENT GENERAL RECHECK',K,'rows',len(rd),'rawmax',f'{checked:.8E}',flush=True)
        assert checked<Decimal('1e-90')
    record=dict(N=5,K=K,planar=True,infl=False,digits=digits,source=source,
        status=status,rawmax=str(raw),linear_defect=str(defect),rank=rank,
        affine_rows=len(rows),affine_columns=len(idx),xf=[str(v) for v in x])
    out=f'swarm/X1/runs/decimal_N5_K{K}_pl1_order4_affine.json'
    with open(out,'w') as f:json.dump(record,f,indent=2)
    print('ORDER4 AFFINE',dict(K=K,status=status,rank=rank,rows=len(rows),columns=len(idx),
        defect=f'{defect:.5E}',rawmax=f'{raw:.5E}',seconds=time.monotonic()-t),flush=True)
