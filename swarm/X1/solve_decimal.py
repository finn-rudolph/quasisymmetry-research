"""100-digit underdetermined Newton pilot for local tower zeros.
Uses an accurately evaluated Jacobian and row/column-scaled minimum-norm steps.
Residual floors are numerical claims, never an exact solution certificate.
"""
import sys,time,json
from decimal import Decimal, getcontext
import numpy as np
import mpmath as mp
from exact_tower import Tower
from decimal_tower import DecimalTower

N,K,planar,seed,steps=map(int,sys.argv[1:6]); planar=bool(planar);digits=100
mp.mp.dps=digits;getcontext().prec=digits
tw=DecimalTower(N,K,planar,digits=digits); mod=Tower(N,K,65537,planar)
xf=np.full(tw.nfull,Decimal(0),dtype=object)
source=sys.argv[6] if len(sys.argv)>6 else ''
if source.endswith('.npz'):
    dd=np.load(source); old=Tower(int(dd['N']),int(dd['K']),0,bool(dd['planar']))
    for nm,sl in old.sl.items():
        if nm in tw.sl:
            ns=tw.sl[nm];L=min(sl.stop-sl.start,ns.stop-ns.start)
            xf[ns.start:ns.start+L]=[Decimal(str(v)) for v in dd['xf'][sl.start:sl.start+L]]
elif source.endswith('.json'):
    dd=json.load(open(source));old=Tower(dd['N'],dd['K'],0,dd['planar'])
    for nm,sl in old.sl.items():
        if nm in tw.sl:
            ns=tw.sl[nm];L=min(sl.stop-sl.start,ns.stop-ns.start)
            xf[ns.start:ns.start+L]=[Decimal(v) for v in dd['xf'][sl.start:sl.start+L]]
else:
    rng=np.random.default_rng(seed)
    for nm,sz in tw.lay:
        sl=tw.sl[nm]
        for j in range(sz):xf[sl.start+j]=Decimal(int(rng.integers(-3,4)))/Decimal(10)**(j+1 if sz==K+1 else 1)
    xf[~tw.free]=Decimal(0);xf[tw.sl['sig'].start]=Decimal(1);xf[tw.sl['sig'].start+1]=Decimal(1)
    xf[tw.sl['kap'].start]=Decimal(1);xf[tw.sl['j1'].start]=Decimal(1);xf[tw.sl['P1'].start]=Decimal(1)
fixed={tw.sl['sig'].start+1,tw.sl['kap'].start,tw.sl['j1'].start,tw.sl['P1'].start}
_,Jm=mod.jacobian(mod.random(seed));live=set(mod.ifree[np.any(Jm,axis=0)])
idx=np.array([i for i in tw.ifree if i not in fixed and i in live]); D=np.full((tw.nfull,len(idx)),Decimal(0),dtype=object);D[idx,np.arange(len(idx))]=Decimal(1)
start=time.monotonic(); rs=None
out=f'swarm/X1/runs/decimal_N{N}_K{K}_pl{int(planar)}_s{seed}.json'

def norm(r):return sum(v*v for v in r).sqrt()
def save(status,r):
    with open(out,'w') as f:json.dump(dict(N=N,K=K,planar=planar,digits=digits,seed=seed,status=status,rawmax=str(max(abs(v) for v in r)),xf=[str(v) for v in xf]),f,indent=2)

for it in range(steps+1):
    t=time.monotonic();r,J=tw.residual(xf,D)
    # Decimal arithmetic throughout, including zeros that originated in unused tangent blocks.
    J=np.array([[tw.r.scalar(v) for v in row] for row in J],dtype=object)
    if rs is None:rs=np.array([Decimal(1)/max(Decimal(1),abs(v),max(abs(a) for a in row)) for v,row in zip(r,J)],dtype=object)
    nr=norm(r*rs);raw=max(abs(v) for v in r)
    print('ITER',it,'scaled',f'{nr:.8E}','rawmax',f'{raw:.8E}','jac_seconds',round(time.monotonic()-t,2),'elapsed',round(time.monotonic()-start,2),flush=True)
    save('running',r)
    if raw<Decimal('1e-65'):save('converged',r);print('CONVERGED',out,flush=True);break
    if it==steps:save('iteration_limit',r);break
    sc=np.array([max(Decimal(1),abs(xf[i])) for i in idx],dtype=object)
    A=J*sc[None,:]
    row=np.array([Decimal(1)/max(max(abs(v) for v in vrow),Decimal('1e-90')) for vrow in A],dtype=object)
    A=A*row[:,None];b=r*row;G=A@A.T
    try:
        y=mp.lu_solve(mp.matrix([[str(v) for v in rr] for rr in G]),mp.matrix([str(v) for v in b]))
    except (ZeroDivisionError,ValueError) as e:
        print('GRAM FAILED',repr(e),flush=True);save('linear_failure',r);break
    yy=np.array([Decimal(str(v)) for v in y],dtype=object);dx=-(A.T@yy)*sc
    accepted=False
    for ls in range(16):
        alpha=Decimal(1)/(Decimal(2)**ls);trial=xf.copy();trial[idx]=xf[idx]+alpha*dx
        rt,_=tw.residual(trial)
        nt=norm(rt*rs)
        if nt<nr:
            xf=trial;accepted=True;print('STEP alpha',str(alpha),'scaled',f'{nt:.8E}','dxmax',f'{max(abs(v) for v in dx):.3E}',flush=True);break
    if not accepted:print('NO DESCENT',flush=True);save('no_descent',r);break
print('DONE elapsed',round(time.monotonic()-start,2),flush=True)
