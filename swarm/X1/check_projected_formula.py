"""Nonzero-residual derivative regression for the projected Jacobian formula."""
from decimal import Decimal,getcontext
import numpy as np
from projected_jacobian import full_projected_jacobian,minimum_norm_step,projected_matrix

getcontext().prec=150;D=Decimal
x=np.array([D('.3'),D('-.4'),D(0)],dtype=object)
def residual(x,project=False):
    a,b,y=x;Y=np.array([D(1),a,b],dtype=object)
    f=np.array([a*a+1,b*b-2,a*b+3],dtype=object)
    if project:y=-(Y@f)/(Y@Y);x[2]=y
    return f+Y*y
def jacobian(x):
    a,b,y=x
    return np.array([[2*a,D(0),D(1)],[y,2*b,a],[b,a+y,b]],dtype=object)
r=residual(x,True);J=jacobian(x)
weights=np.full(3,D(1),dtype=object);scales=np.array([D(2),D(3),D(5)],dtype=object)
B,lp,info=full_projected_jacobian(x,J,r,np.arange(3),weights,scales,[2],jacobian,130)
h=D('1e-40');worst=D(0)
for j in range(2):
    xp=x.copy();xm=x.copy();xp[j]+=h*scales[j];xm[j]-=h*scales[j]
    fd=(residual(xp,True)-residual(xm,True))/(2*h)
    worst=max(worst,max(abs(v) for v in fd-B[:,j]))
assert worst<D('1e-75'),worst
assert max(abs(v) for v in r)>1, 'must test away from a zero'
z,rank=minimum_norm_step(B,r,130);normal=B.T@(B@z+r)
assert rank==2 and max(abs(v) for v in normal)<D('1e-120')
simple,_,_=projected_matrix(J*scales[None,:],r,[2],np.full((1,2),D(0),dtype=object),130)
C=B-simple;gradient=max(abs(v) for v in C.T@r)
cross=max(abs(v) for v in (simple.T@C).ravel())
assert gradient<D('1e-125') and cross<D('1e-125')
print('PROJECTED FORMULA PASS',dict(centered_difference_error=str(worst),
    gradient_identity_error=str(gradient),orthogonal_cross_error=str(cross),**info))
