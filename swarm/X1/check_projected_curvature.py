"""Nonlinear curved-residual trial and damped correction equation checks."""
from decimal import Decimal,getcontext
import numpy as np
from projected_trust import trust_step
from projected_curvature import corrected_trial,ridge_correction

getcontext().prec=140;D=Decimal
x=np.array([D(1),D(1)],dtype=object)
def F(x):return np.array([x[0],x[1]-x[0]*x[0]],dtype=object)
A=np.array([[D(1),D(0)],[-2*x[0],D(1)]],dtype=object);r=F(x)
z,info=trust_step(A,r,D(3),130)
error=F(x+z)-r-A@z
zz,cinfo=corrected_trial(A,z,error,info['multiplier'],D(3),130)
assert zz is not None and max(abs(v) for v in F(x+zz))<D('1e-120')
assert sum(v*v for v in F(x+z))>=sum(v*v for v in r)
lam=D('.003');delta=ridge_correction(A,error,lam,130)
normal=A.T@(A@delta+error)+lam*delta
assert max(abs(v) for v in normal)<D('1e-120')
assert sum(v*v for v in zz).sqrt()<=3
print('CURVATURE TRIAL PASS',dict(KKT_max=str(max(abs(v) for v in normal)),**cinfo))
