"""Pointwise coefficient audit of terminal completion with B_N prescribed."""
import json
import numpy as np
import jax.numpy as jnp
from vacuum_tower import TerminalTower, initial_guess

rng=np.random.default_rng(8137)
for N in (2,3,4,5):
    pr=TerminalTower(N,3)
    p=initial_guess(pr,[1,.03],[0,-.03],etabar=-.8)
    for n in range(2,N):
        p['x'][n]=jnp.array(.02*rng.normal(size=p['x'][n].shape))
    p['x'][-1]=p['x'][-1]*0
    # Prescribed terminal QS coefficient, independent of phi.
    p['B'][-1]=p['B'][-1]*0
    p['B'][-1]=p['B'][-1].at[:,0].set(.1*rng.normal(size=N+1))
    base=pr.residual_parts(p)
    F=np.array(pr.F);g=pr.axis_geometry(p)
    t=F@g['c1'];tp=F@g['c2'];tt=np.sum(t*t,axis=-1)
    w=tp-(np.sum(tp*t,axis=-1)/tt)[:,None]*t
    b=np.cross(t,w);b/=np.linalg.norm(b,axis=-1)[:,None]
    dt=np.array(pr.Dtheta);T=np.array(pr.T[N])
    x1=np.einsum('tm,pk,mkc->tpc',np.array(pr.T[1]),F,np.array(p['x'][1]))
    x1t=np.einsum('ab,bpc->apc',dt,x1)
    L1,L2,L3,L4=[np.array(base[k][-1]) for k in ('E1','E2','E3','E4')]
    q=-L1/N
    modes=np.fft.fftfreq(pr.nphi,1/pr.nphi)*pr.nfp
    qp=np.fft.ifft(1j*modes[None,:]*np.fft.fft(q,axis=1),axis=1).real
    qt=dt@q
    h=q[...,None]*t[None]/tt[None,:,None]
    e3=L3+2*qp+float(p['iota'][0])*qt-2*np.sum(tp[None]*h,axis=-1)
    h+=e3[...,None]*w[None]/(2*np.sum(w*w,axis=-1)[None,:,None])
    def delta4(h):
        ht=np.einsum('ab,bpc->apc',dt,h)
        return np.sum(t[None]*(N*np.cross(h,x1t)+np.cross(x1,ht)),axis=-1)
    target=-L4-delta4(h)
    mats=[]
    for j in range(N+1):
        mats.append(delta4(T[:,j,None,None]*b[None]))
    mats=np.stack(mats,axis=-1)
    ranks=[]
    for k in range(pr.nphi):
        coef,_,rank,_=np.linalg.lstsq(mats[:,k,:],target[:,k],rcond=1e-12)
        ranks.append(int(rank));h[:,k,:]+=(T@coef)[:,None]*b[k]
    c=L2+dt@q
    errors=dict(E1=float(np.max(np.abs(L1+N*np.sum(t[None]*h,axis=-1)))),
        E2=float(np.max(np.abs(L2+np.sum(t[None]*np.einsum('ab,bpc->apc',dt,h),axis=-1)-c))),
        E3=float(np.max(np.abs(L3+2*qp+float(p['iota'][0])*qt-2*np.sum(tp[None]*h,axis=-1)))),
        E4=float(np.max(np.abs(L4+delta4(h)))))
    assert max(errors.values())<1e-10
    assert min(ranks)==max(ranks)==N
    print(json.dumps(dict(N=N,errors=errors,binormal_rank=N)),flush=True)
