import pickle
import sympy as s
from reduced_top import *
obj=pickle.load(open('swarm/X6/runs/saturation.pkl','rb')); C=obj['C']
u=p-t;v=q+r;ss=u*u+v*v
D1=(C[2,:]+3*C[0,:])/ss
D2=(C[3,:]+C[1,:]/3)/ss
D3=(v*C[0,:]+u*C[1,:]/3)/ss
D4=(-u*C[0,:]+v*C[1,:]/3)/ss
D=D1.col_join(D2).col_join(D3).col_join(D4).applyfunc(s.cancel)
for val in D:
    assert not s.denom(val).free_symbols,s.factor(s.denom(val))
U=obj['R'].col_join(obj['H']).col_join(obj['Z'])
assert (D*U).applyfunc(s.expand)==s.zeros(4,10)
print('PASS polynomial four-row annihilator, all background coefficients, arbitrary curvature components',flush=True)
print('H/Z blocks of last two rows:')
for i in (2,3): print(i,list(D[i,5:]),flush=True)
D0=D.subs({t:p,r:-q})
print('sigma=0 H/Z blocks:')
for i in range(4):print(i,list(D0[i,5:]),flush=True)
# fixed minor: first two rows have Z columns 2 and 3 = 1,1;
# last two rows have H columns 0 and 1 = a, a/4.
minor=s.factor(D.extract(range(4),[12,13,5,6]).det())
print('rank-four minor',minor,flush=True)
assert minor==a*a/4
minor_b=s.factor(D.extract(range(4),[12,13,6,9]).det())
assert minor_b==b*b/4
print('second rank-four minor',minor_b,flush=True)
with open('swarm/X6/runs/shear_saturation.pkl','wb') as fh:pickle.dump(D,fh)
print('PASS rank 4 for all real (a,b)!=0, including sigma=0 and mu=0',flush=True)
