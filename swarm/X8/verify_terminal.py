"""Audit terminal cancellation, reconstruction, and circular controls."""
import json
import numpy as np
import jax.numpy as jnp
from vacuum_tower import TerminalTower, VacuumTower, load, pad, initial_guess

rng = np.random.default_rng(20261114)
for N in (2, 3, 4, 5):
    pr = TerminalTower(N, 3)
    p = initial_guess(pr, [1, .03], [0, -.03], etabar=-.8)
    for n in range(2, N+1):
        p['x'][n] = jnp.array(.02*rng.normal(size=p['x'][n].shape))
    parts = pr.residual_parts(p)
    p0 = dict(p)
    p0['x'] = p['x'][:-1]+[p['x'][-1]*0]
    base = pr.residual_parts(p0)
    c1 = parts['E2'][-1]-pr.Dtheta@parts['E1'][-1]/N
    c0 = base['E2'][-1]-pr.Dtheta@base['E1'][-1]/N
    cancel = float(np.max(np.abs(c1-c0)))
    F, dF, T = np.array(pr.F), np.array(pr.dF), np.array(pr.T[1])
    axis = F @ np.array(p['x'][0][0])
    t = dF @ np.array(p['x'][0][0])+np.cross([0,0,1], axis)
    x1 = np.einsum('tm,pk,mkc->tpc', T, F, np.array(p['x'][1]))
    dt = np.array(pr.Dtheta)
    x1t = np.einsum('ab,bpc->apc', dt, x1)
    normal1 = x1 - (np.sum(x1*t[None], axis=-1)/np.sum(t*t, axis=-1)[None])[...,None]*t[None]
    L1, L2, L4 = [np.array(base[k][-1]) for k in ('E1','E2','E4')]
    h = -L1[...,None]*t[None]/(N*np.sum(t*t, axis=-1)[None,:,None])
    def delta4(hh):
        ht = np.einsum('ab,bpc->apc', dt, hh)
        return np.sum(t[None]*(N*np.cross(hh,x1t)+np.cross(x1,ht)), axis=-1)
    j1 = np.sum(t[None]*np.cross(x1,x1t), axis=-1)
    h += (-(L4+delta4(h))/((N+1)*j1))[...,None]*normal1
    hth = np.einsum('ab,bpc->apc', dt, h)
    e1 = float(np.max(np.abs(L1+N*np.sum(t[None]*h,axis=-1))))
    e2 = float(np.max(np.abs(L2+np.sum(t[None]*hth,axis=-1)-np.array(c0))))
    e4 = float(np.max(np.abs(L4+delta4(h))))
    assert max(cancel,e1,e2,e4)<1e-11
    data = dict(N=N, cancellation=cancel, E1_completion=e1,
                E2_completion=e2, E4_completion=e4)
    raw_norm=float(np.sqrt(sum(np.sum(np.array(v)**2)
        for key in ('E1','E2','E3','E4') for v in parts[key])/(pr.nth*pr.nphi)))
    term_norm=float(np.linalg.norm(pr.residual(p)))
    data['terminal_to_full_raw_norm']=term_norm/raw_norm
    assert term_norm<=np.sqrt(2)*raw_norm*(1+1e-12)
    coeff=np.linalg.lstsq(np.array(pr.T[N]),np.array(c0),rcond=None)[0]
    nc=len(range(N%2,N+1,2))
    highest=float(np.max(np.abs(coeff[[nc-1,N]])))
    data['highest_C_harmonic']=highest
    assert highest<1e-11
    if N>=3 and N%2:
        pp=dict(p)
        pp['iota']=p['iota'].at[-1].add(.7)
        new=pr.residual_parts(pp)
        err=float(np.max(np.abs(new['E3'][-1]-parts['E3'][-1]
                               -.7*pr.Dtheta@parts['E1'][0])))
        other=max(float(np.max(np.abs(new[k][j]-parts[k][j])))
                  for k in ('E1','E2','E3','E4','E5')
                  for j in range(len(parts[k])) if (k,j)!=('E3',N))
        data.update(transform_identity=err,other_transform_dependence=other)
        assert max(err,other)<1e-11
    if N>=3:
        pc = TerminalTower(N,0)
        q=pad(load('swarm/X8/runs/circle_N%d.pkl'%N),pc)
        data['circle_F']=float(np.linalg.norm(pc.residual(q)))
        assert data['circle_F']<1e-12
    print(json.dumps(data),flush=True)
