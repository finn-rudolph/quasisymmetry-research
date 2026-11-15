"""Independent directional check of the physical S5 projected Jacobian.

Run only after other heavy work ends. This is a derivative test, not a zero.
"""
import sys,json,time,os
from decimal import Decimal
import numpy as np
from projected_problem import ProjectedProblem
from projected_jacobian import projected_matrix

source=sys.argv[1];start=time.monotonic();p=ProjectedProblem(source,140);x=p.x.copy()
r,J=p.evaluate(x);w=p.initial_weights(r,J,x);p.project(x,w);r,J=p.evaluate(x)
s=p.scales(J,w)
def progress(j,n):print('MIXED COLUMN',j,n,'seconds',round(time.monotonic()-start,2),flush=True)
B,lp,info=p.projected_jacobian(x,r,J,w,s,progress)
A=J*w[:,None]*s[None,:]
simple,_,_=projected_matrix(A,r*w,p.affine_positions,
    np.full((len(p.affine_positions),len(lp)),Decimal(0),dtype=object),140)
correction=max(abs(v) for v in (B-simple).ravel());assert correction>Decimal('1e-30')
gradient_error=max(abs(v) for v in (B-simple).T@(r*w))
assert gradient_error<Decimal('1e-110'),gradient_error
errors=[];h=Decimal('1e-35')
for trial in range(3):
    direction=np.array([Decimal(((j+3)*(trial+5))%11-5)/5 for j in range(len(lp))],dtype=object)
    xp=x.copy();xm=x.copy();dx=s[lp]*direction
    xp[p.idx[lp]]+=h*dx;xm[p.idx[lp]]-=h*dx
    fd=(p.project(xp,w)-p.project(xm,w))*w/(2*h);pred=B@direction
    err=max(abs(v) for v in fd-pred)/max(Decimal(1),max(abs(v) for v in pred))
    errors.append(str(err));print('DIRECTION',trial,'relative_error',err,flush=True)
    assert err<Decimal('1e-45'),err
record=dict(source=source,K=p.K,digits=140,physical_rawmax=str(max(abs(v) for v in r)),
    correction_max=str(correction),gradient_identity_error=str(gradient_error),
    directional_errors=errors,seconds=time.monotonic()-start,passed=True,**info)
record['mixed_operator']=os.environ.get('X1_MIXED_OPERATOR','0')=='1'
output=os.environ.get('X1_PROJECTED_CHECK_OUTPUT','swarm/X1/runs/check_projected_tower.json')
assert output.startswith('swarm/X1/runs/')
with open(output,'w') as f:json.dump(record,f,indent=2)
print('PROJECTED TOWER CHECK PASS',record,flush=True)
