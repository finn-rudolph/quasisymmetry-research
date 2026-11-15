"""Independent polynomial-in-epsilon check of the exact linearized MHS operator."""
import sys
import numpy as np
from mhs_tangent import (base,MHS,S3,Jet,P,inv_mod,dot,Cols,Rows,residual,
                         jacobian,mdot,lie_field)

M=5
N=M+3
pair,beta,B,J,p=base(N)
op=MHS(M,pair,beta,B,J,p)
cols=Cols([-1]+list(range(M+1)))
rows=Rows(range(M+1))
rng=np.random.default_rng(41)
dp=Jet(N)
v=rng.integers(0,P,size=cols.n,dtype=np.int64)
cols.write(dp,v)
db=S3.const(0,N)
ix=np.indices(db.a.shape).sum(axis=0)<=M
db.a[ix]=rng.integers(0,P,size=np.count_nonzero(ix),dtype=np.int64)
actual,_=op.linear(dp,db)
# Lagrange derivative weights at zero for nodes 0..5. The full map has degree <=5.
weights=[]
for i in range(6):
    pol=[1]
    den=1
    for j in range(6):
        if i==j: continue
        new=[0]*(len(pol)+1)
        for k,c in enumerate(pol):
            new[k]=(new[k]-j*c)%P
            new[k+1]=(new[k+1]+c)%P
        pol=new
        den=den*(i-j)%P
    weights.append(pol[1]*inv_mod(den)%P)
expected=np.zeros(op.nrow,dtype=np.int64)
for i,w in enumerate(weights):
    pi=Jet(N)
    pi.n=[pair.n[j]+dp.n[j]*i for j in range(3)]
    pi.u=[pair.u[j]+dp.u[j]*i for j in range(3)]
    expected=(expected+w*op.full(pi,beta+db*i))%P
assert np.array_equal(expected,actual)
print('MHS linearization equals degree-5 epsilon interpolation at prime',P)

# Separate validation of the imported F1 derivative on this seed.
Jm=jacobian(pair,rows,cols)
pp=Jet(N); pm=Jet(N)
pp.n=[pair.n[j]+dp.n[j] for j in range(3)]
pp.u=[pair.u[j]+dp.u[j] for j in range(3)]
pm.n=[pair.n[j]-dp.n[j] for j in range(3)]
pm.u=[pair.u[j]-dp.u[j] for j in range(3)]
assert np.array_equal(mdot(Jm,v),(residual(pp,rows)-residual(pm,rows))*inv_mod(2)%P)
print('F1 linearization equals exact centered polynomial difference')

zero=Jet(N)
assert not np.any(op.linear(zero,beta)[0])
scale=Jet(N); scale.u=pair.u
assert not np.any(op.linear(scale,S3.const(0,N))[0])
for j in range(6):
    a=[0]*3; w=[0]*3
    (a if j<3 else w)[j%3]=1
    delta=Jet(N)
    delta.n=lie_field(pair.n,a,w,N)
    delta.u=lie_field(pair.u,a,w,N)
    x=[S3.var(i,N) for i in range(3)]
    eta=[S3.const(a[i],N)+x[(i+2)%3]*w[(i+1)%3]-x[(i+1)%3]*w[(i+2)%3] for i in range(3)]
    db=dot(eta,[beta.d(i) for i in range(3)])
    assert not np.any(op.linear(delta,db)[0]),j
print('field scaling, u scaling, and all six Euclidean motions pass')

from second_order import quadratic
f2,m2=quadratic(pair,beta,dp,db,op,rows)
expected=np.zeros(op.nrow,dtype=np.int64)
expected_f=np.zeros(rows.n,dtype=np.int64)
for i in range(6):
    pol=[1];den=1
    for j in range(6):
        if i==j: continue
        new=[0]*(len(pol)+1)
        for k,c in enumerate(pol):
            new[k]=(new[k]-j*c)%P
            new[k+1]=(new[k+1]+c)%P
        pol=new;den=den*(i-j)%P
    w=pol[2]*inv_mod(den)%P
    pi=Jet(N)
    pi.n=[pair.n[j]+dp.n[j]*i for j in range(3)]
    pi.u=[pair.u[j]+dp.u[j]*i for j in range(3)]
    expected=(expected+w*op.full(pi,beta+db*i))%P
    expected_f=(expected_f+w*residual(pi,rows))%P
assert np.array_equal(expected,m2)
assert np.array_equal(expected_f,f2)
print('quadratic F1/MHS coefficients equal degree-5 epsilon interpolation')
