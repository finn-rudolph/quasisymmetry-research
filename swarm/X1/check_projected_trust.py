"""KKT and model-decrease regression for a genuinely constrained step."""
from decimal import Decimal,getcontext
import numpy as np
from projected_jacobian import minimum_norm_step
from projected_trust import trust_step

getcontext().prec=140;D=Decimal
A=np.array([[D(1),D(2),D(0),D(1)],
            [D(0),D('1e-8'),D(2),D(0)],
            [D(2),D(4),D(0),D(2)]],dtype=object)
r=np.array([D(3),D(-4),D(7)],dtype=object)
u,rank=minimum_norm_step(A,r,130);radius=D('.1')
z,info=trust_step(A,r,radius,130,u);lam=D(info['multiplier'])
n=sum(v*v for v in z).sqrt();normal=A.T@(A@z+r)+lam*z
assert lam>0 and n<=radius and n>radius*(1-D('1e-7'))
assert max(abs(v) for v in normal)<D('1e-120')
assert sum(v*v for v in A@z+r)<sum(v*v for v in r)
wide,unused=trust_step(A,r,D(100),130,u)
assert max(abs(v) for v in wide-u)==0 and unused['multiplier']=='0'
print('PROJECTED TRUST PASS',dict(rank=rank,KKT_max=str(max(abs(v) for v in normal)),**info))
