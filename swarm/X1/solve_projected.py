"""Separate physical S5 search using the full variable-projection Jacobian.

No auxiliary RHS is accepted. A near_root exit still requires ordinary
high-precision refinement and an independent general-system evaluation.
Run the projected-tower derivative check before using this experiment.
"""
import sys,os,time,json
from decimal import Decimal
from projected_problem import ProjectedProblem
from projected_jacobian import minimum_norm_step

source=sys.argv[1];steps=int(sys.argv[2]) if len(sys.argv)>2 else 8
digits=int(os.environ.get('X1_PROJECTED_DIGITS','140'));p=ProjectedProblem(source,digits)
x=p.x.copy();start=time.monotonic();guard=Decimal(os.environ.get('X1_PROJECTED_GUARD','.05'))
target=Decimal(os.environ.get('X1_PROJECTED_TARGET','1e-20'))
out=f'swarm/X1/runs/projected_N5_K{p.K}_physical.json'
def norm(v):return sum(a*a for a in v).sqrt()
def save(status,r):
    with open(out,'w') as f:json.dump(dict(N=5,K=p.K,planar=True,infl=False,digits=digits,
        status=status,source=source,rawmax=str(max(abs(v) for v in r)),
        xf=[str(v) for v in x],seconds=time.monotonic()-start),f,indent=2)
def stopped():
    path=os.environ.get('X1_STOP_FILE','');return bool(path and os.path.exists(path))
class StopRequested(Exception):pass
def progress(j,n):
    print('PROJECTED MIXED COLUMN',j,n,'elapsed',round(time.monotonic()-start,2),flush=True)
    if stopped():raise StopRequested()
r,J=p.evaluate(x);w=p.initial_weights(r,J,x);r=p.project(x,w)
for it in range(steps+1):
    if stopped():save('stopped_at_checkpoint',r);break
    r,J=p.evaluate(x);raw=max(abs(v) for v in r);nr=norm(r*w)
    print('PROJECTED ITER',it,'raw',f'{raw:.8E}','weighted',f'{nr:.8E}',
        'units',[f'{x[i]:.8E}' for i in p.units],'elapsed',round(time.monotonic()-start,2),flush=True)
    save('running',r)
    if raw<target:
        checked,_=p.decimal.residual(x)
        if max(abs(v) for v in checked)<target:
            r=checked;save('near_root_needs_refinement',r);print('PHYSICAL NEAR ROOT',out,flush=True);break
    if it==steps:save('iteration_limit',r);break
    scales=p.scales(J,w)
    try:B,lp,info=p.projected_jacobian(x,r,J,w,scales,progress)
    except StopRequested:save('stopped_at_checkpoint',r);break
    z,rank=minimum_norm_step(B,r*w,digits)
    linear=norm(B@z+r*w)/nr if nr else Decimal(0)
    print('PROJECTED LINEAR',dict(rank=rank,rows=len(r),relative_residual=str(linear),**info),flush=True)
    trust=Decimal(os.environ.get('X1_PROJECTED_TRUST','1'))
    alpha0=min(Decimal(1),trust/max(abs(v) for v in z)) if trust and any(z) else Decimal(1)
    accepted=False
    for k in range(18):
        alpha=alpha0/(Decimal(2)**k);trial=x.copy();trial[p.idx[lp]]+=alpha*scales[lp]*z
        if any(abs(trial[i])<guard for i in p.units):continue
        rt=p.project(trial,w);nt=norm(rt*w)
        if nt<nr:
            x=trial;r=rt;accepted=True
            print('PROJECTED STEP',dict(alpha=str(alpha),weighted=str(nt),raw=str(max(abs(v) for v in rt))),flush=True)
            break
    if not accepted:save('no_descent',r);break
print('PROJECTED DONE',out,'elapsed',round(time.monotonic()-start,2),flush=True)
