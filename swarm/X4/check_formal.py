"""Independent degree-10 epsilon interpolation check of the cubic series evaluator."""
import numpy as np
from mhs_tangent import base,MHS,Cols,Rows,Jet,S3,P,inv_mod,monos,residual
from higher_order import formal_coefficient

M=4;N=M+3
pair,beta,B,J,p=base(N);rows=Rows(range(M+1));cols=Cols([-1]+list(range(M+1)))
op=MHS(M,pair,beta,B,J,p);rng=np.random.default_rng(915)
pairs=[pair];amps=[beta]
for order in [1,2]:
    jp=Jet(N);cols.write(jp,rng.integers(0,P,size=cols.n,dtype=np.int64))
    jb=S3.const(0,N)
    for m in monos(M):jb.a[m]=int(rng.integers(P))
    pairs.append(jp);amps.append(jb)
targetF,targetG=formal_coefficient(pairs,amps,3,rows,op)
f=np.zeros(rows.n,dtype=np.int64);g=np.zeros(op.nrow,dtype=np.int64)
for i in range(11):
    poly=[1];den=1
    for j in range(11):
        if i==j:continue
        new=[0]*(len(poly)+1)
        for k,c in enumerate(poly):
            new[k]=(new[k]-j*c)%P;new[k+1]=(new[k+1]+c)%P
        poly=new;den=den*(i-j)%P
    weight=poly[3]*inv_mod(den)%P
    jp=Jet(N)
    jp.u=[pair.u[c]+pairs[1].u[c]*i+pairs[2].u[c]*(i*i) for c in range(3)]
    jp.n=[pair.n[c]+pairs[1].n[c]*i+pairs[2].n[c]*(i*i) for c in range(3)]
    jb=beta+amps[1]*i+amps[2]*(i*i)
    f=(f+weight*residual(jp,rows))%P
    g=(g+weight*op.full(jp,jb))%P
assert np.array_equal(f,targetF)
assert np.array_equal(g,targetG)
print('cubic F1/MHS coefficient equals independent degree-10 interpolation; prime',P)
