"""Exact Jacobians via the finite-order Frechet differential operator.
For generic points only. Probe low monomials 1,s,...,s^(2N+1) for each input
function, recover its differential-operator coefficients, then apply to all
Taylor basis vectors. Constants get one ordinary AD direction each.
"""
import math
import numpy as np


def differential_orders(tw):
    N=tw.N
    out={'sig':2*N+1,'kap':2*N,'tau':2*N-1,'q':2*N}
    for n in range(2,N+1):
        out[f'f{n}']=2*(N-n)+2
        if n%2==0:out[f'g{n}']=2*(N-n)+3
    return out


def operator_jacobian(tw,xf,include_constants=True,orders=None):
    if tw.infl:raise ValueError('inflection division requires separate Laurent/evaluation treatment')
    ring=tw.r;R=2*tw.N+1;L=tw.K+1
    if R>tw.K:raise ValueError('need K>=2N+1')
    functions=[nm for nm,sz in tw.lay if sz==L and np.any(tw.free[tw.sl[nm]])]
    constants=[j for nm,sz in tw.lay if sz!=L for j in range(tw.sl[nm].start,tw.sl[nm].stop) if tw.free[j]]
    if not include_constants:constants=[]
    orders={nm:R for nm in functions} if orders is None else orders
    starts={};nprobe=0
    for nm in functions:starts[nm]=nprobe;nprobe+=orders[nm]+1
    D=np.zeros((tw.nfull,nprobe+len(constants)))
    for nm in functions:
        for d in range(orders[nm]+1):D[tw.sl[nm].start+d,starts[nm]+d]=1
    for k,col in enumerate(constants):D[col,nprobe+k]=1
    res,probe=tw.residual(xf,D)
    tw.operator_coeffs={}
    obj=probe.dtype==object
    z=ring.scalar(0)
    J=np.full((len(res),tw.nx),z,dtype=object if obj else float)
    lookup={int(col):j for j,col in enumerate(tw.ifree)}
    for k,col in enumerate(constants):J[:,lookup[col]]=probe[:,nprobe+k]
    off=0
    for tag,size,v in tw.groups:
        assert tag.startswith('phi')
        nh=size//v if v else 0
        for harm in range(nh):
            rows=slice(off+harm*v,off+(harm+1)*v)
            for jf,nm in enumerate(functions):
                R=orders[nm]
                # Y_j = DF[s^j], F = ds Phi. Its Taylor degree is v-1.
                Y=ring.red(probe[rows,starts[nm]:starts[nm]+R+1]*np.arange(1,v+1)[:,None])
                A=np.full((R+1,v),z,dtype=object if obj else float)
                for j in range(R+1):
                    t=Y[:,j].copy()
                    for d in range(j):
                        sh=j-d
                        if sh<v:
                            fac=math.factorial(j)//math.factorial(j-d)
                            # Reduce combinatorial integers before multiplying field representatives.
                            fac=ring.scalar(fac % tw.p if tw.p else fac)
                            t[sh:]=ring.red(t[sh:]-ring.red(A[d,:v-sh]*fac))
                    A[j]=ring.red(t*ring.invscalar(math.factorial(j)))
                tw.operator_coeffs[(tag,harm,nm)]=A
                for k in range(L):
                    col=tw.sl[nm].start+k
                    if col not in lookup:continue
                    y=np.full(v,z,dtype=object if obj else float)
                    for d in range(min(R,k)+1):
                        sh=k-d
                        if sh<v:
                            fac=math.factorial(k)//math.factorial(k-d)
                            fac=ring.scalar(fac % tw.p if tw.p else fac)
                            y[sh:]=ring.red(y[sh:]+ring.red(A[d,:v-sh]*fac))
                    J[rows,lookup[col]]=ring.red(y*ring.invscalar(np.arange(1,v+1)))
        off+=size
    return res,J
