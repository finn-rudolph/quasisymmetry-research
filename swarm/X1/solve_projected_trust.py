"""Physical S5 variable-projection search with actual/model trust acceptance."""
import sys,os,time,json
from decimal import Decimal
import numpy as np
from projected_problem import ProjectedProblem
from projected_jacobian import minimum_norm_step,projected_matrix
from projected_trust import trust_step
from projected_curvature import corrected_trial

source=sys.argv[1];steps=int(sys.argv[2]) if len(sys.argv)>2 else 8
digits=int(os.environ.get('X1_PROJECTED_DIGITS','140'));p=ProjectedProblem(source,digits)
x=p.x.copy();start=time.monotonic();guard=Decimal(os.environ.get('X1_PROJECTED_GUARD','.05'))
target=Decimal(os.environ.get('X1_PROJECTED_TARGET','1e-20'))
source_data=json.load(open(source))
radius=Decimal(os.environ.get('X1_PROJECTED_RADIUS',source_data.get('radius','.1')));max_radius=Decimal(2)
out=os.environ.get('X1_TRUST_OUTPUT',f'swarm/X1/runs/projected_N5_K{p.K}_trust.json')
assert out.startswith('swarm/X1/runs/') and out!=source
model=os.environ.get('X1_PROJECTED_MODEL','full');assert model in ('full','gradient')
curvature=os.environ.get('X1_PROJECTED_CURVATURE','0')=='1'
weight_source=os.environ.get('X1_WEIGHT_SOURCE',source)
anchor=json.load(open(weight_source));assert anchor['N']==5 and anchor['K']==p.K
anchor_x=np.array([Decimal(v) for v in anchor['xf']],dtype=object)
ar,aJ=p.evaluate(anchor_x);w=p.initial_weights(ar,aJ,anchor_x);r=p.project(x,w)
print('TRUST WEIGHT SOURCE',weight_source,flush=True)
def squared(v):return sum(a*a for a in v)
def save(status,r):
    with open(out,'w') as f:json.dump(dict(N=5,K=p.K,planar=True,infl=False,digits=digits,
        status=status,source=source,weight_source=weight_source,weights=[str(v) for v in w],
        radius=str(radius),model=model,curvature=curvature,
        order2_fixed=os.environ.get('X1_ORDER2_FIXED','0')=='1',
        mixed_operator=os.environ.get('X1_MIXED_OPERATOR','0')=='1',
        rawmax=str(max(abs(v) for v in r)),xf=[str(v) for v in x],
        seconds=time.monotonic()-start),f,indent=2)
def stopped():
    path=os.environ.get('X1_STOP_FILE','');return bool(path and os.path.exists(path))
class StopRequested(Exception):pass
def progress(j,n):
    print('TRUST MIXED COLUMN',j,n,'elapsed',round(time.monotonic()-start,2),flush=True)
    if stopped():raise StopRequested()
for it in range(steps+1):
    if stopped():save('stopped_at_checkpoint',r);break
    r,J=p.evaluate(x);wr=r*w;merit=squared(wr);raw=max(abs(v) for v in r)
    print('TRUST ITER',it,'raw',f'{raw:.8E}','weighted',f'{merit.sqrt():.8E}',
        'radius',radius,'units',[f'{x[i]:.8E}' for i in p.units],
        'elapsed',round(time.monotonic()-start,2),flush=True)
    save('running',r)
    if raw<target:
        checked,_=p.decimal.residual(x)
        if max(abs(v) for v in checked)<target:
            r=checked;save('near_root_needs_refinement',r);print('TRUST PHYSICAL NEAR ROOT',out,flush=True);break
    if it==steps:save('iteration_limit',r);break
    scales=p.scales(J,w)
    try:
        if model=='full':B,lp,info=p.projected_jacobian(x,r,J,w,scales,progress)
        else:
            yp=p.affine_positions;nlow=len(p.idx)-len(yp)
            mixed=np.full((len(yp),nlow),Decimal(0),dtype=object)
            B,lp,info=projected_matrix(J*w[:,None]*scales[None,:],wr,yp,mixed,digits)
    except StopRequested:save('stopped_at_checkpoint',r);break
    unbounded,rank=minimum_norm_step(B,wr,digits);accepted=False
    for attempt in range(16):
        z,step_info=trust_step(B,wr,radius,digits,unbounded)
        predicted=merit-squared(wr+B@z)
        if predicted<=0:radius/=4;continue
        trial=x.copy();trial[p.idx[lp]]+=scales[lp]*z
        if any(abs(trial[i])<guard for i in p.units):radius/=4;continue
        rt=p.project(trial,w);new_merit=squared(rt*w);ratio=(merit-new_merit)/predicted
        print('TRUST TRIAL',dict(attempt=attempt,radius=str(radius),ratio=str(ratio),
            weighted=str(new_merit.sqrt()),rank=rank,**step_info),flush=True)
        if curvature and ratio<Decimal('.75'):
            error=rt*w-wr-B@z
            zz,cinfo=corrected_trial(B,z,error,step_info['multiplier'],radius,digits)
            if zz is not None:
                trial2=x.copy();trial2[p.idx[lp]]+=scales[lp]*zz
                predicted2=merit-squared(wr+B@zz)
                if predicted2>0 and all(abs(trial2[i])>=guard for i in p.units):
                    rt2=p.project(trial2,w);merit2=squared(rt2*w);ratio2=(merit-merit2)/predicted2
                    print('TRUST CURVATURE TRIAL',dict(attempt=attempt,ratio=str(ratio2),
                        weighted=str(merit2.sqrt()),**cinfo),flush=True)
                    if merit2<new_merit and ratio2>=Decimal('.1'):
                        trial,rt,new_merit,ratio=trial2,rt2,merit2,ratio2
                        step_info['boundary']=cinfo['boundary']
        if ratio>=Decimal('.1') and new_merit<merit:
            x=trial;r=rt;accepted=True
            if ratio<Decimal('.25'):radius/=4
            elif ratio>Decimal('.75') and step_info['boundary']:radius=min(max_radius,2*radius)
            break
        radius/=4
    if not accepted:save('no_accepted_trust_step',r);break
print('TRUST DONE',out,'model',model,'elapsed',round(time.monotonic()-start,2),flush=True)
