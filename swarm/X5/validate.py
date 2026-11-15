"""Validate exact Hessian at b1 against retracted/projected finite differences."""
import os
import time
import json
import numpy as np
from exact_hessian import *

out = os.path.join(os.path.dirname(__file__), 'runs')
t0 = time.time()
S = mk(11, .3, free=True); S.chunk = 64
Bk = Blocks(Stage(S))
y = load_vec('swarm/M15/runs/nt_b1.npy')
Dold = structure(Bk, y, base_dim=8)
gold = Dold['Abt'].T @ Dold['bt']
y, nc, D = feasible_optimal(Bk, y)
print(f'initial obj={D["obj"]:.12e} c={nc:.2e} fiber_shift={D["fiber_shift"]:.3e} fiber_res={D["fiber_residual"]:.3e} t={time.time()-t0:.1f}', flush=True)
g = D['Abt'].T @ D['bt']
g_old_transported = D['B6'].T @ Dold['B6'] @ gold
print(f'old_gradient_relative_error={np.linalg.norm(g-g_old_transported)/np.linalg.norm(g):.3e}', flush=True)
EH = ExactHessian(Bk)
g, H, info = EH(y, D)
print('Hessian', info, 'eig', np.linalg.eigvalsh(H), flush=True)
g2, H2, info2 = EH(y, D)
print('warm Hessian', info2, flush=True)
np.savez(os.path.join(out, 'validation_ad.npz'), y=y, g=g, H=H, base=D['B6'])
for h in [2e-3, 5e-4]:
    Hfd = np.zeros((8,8)); Hold = np.zeros((8,8)); gfd = np.zeros(8)
    for i in range(8):
        v = np.zeros(8); v[i] = h
        grads=[]; oldgrads=[]; vals=[]; cs=[]
        for sign in [1,-1]:
            yp, ncp, Dp = correct_fresh(Bk, base_step(Bk, y, D, sign*v), 8, its=6, tol=3e-12)
            oldgrads.append(D['B6'].T @ Dp['B6'] @ (Dp['Abt'].T @ Dp['bt']))
            yp = fiber_opt(Bk,yp,Dp)
            Dp = structure(Bk,yp,base_dim=8)
            grads.append(D['B6'].T @ Dp['B6'] @ (Dp['Abt'].T @ Dp['bt']))
            vals.append(.5*Dp['obj']**2); cs.append(ncp)
        Hfd[:,i] = (grads[0]-grads[1])/(2*h)
        Hold[:,i] = (oldgrads[0]-oldgrads[1])/(2*h)
        gfd[i] = (vals[0]-vals[1])/(2*h)
        print(f'FD h={h} i={i} c={max(cs):.2e} t={time.time()-t0:.1f}', flush=True)
    print(f'FD h={h} Hrelative={np.linalg.norm(H-Hfd)/np.linalg.norm(H):.3e} grelative={np.linalg.norm(g-gfd)/np.linalg.norm(g):.3e} asym={np.linalg.norm(Hfd-Hfd.T):.3e}', flush=True)
    print('FDeig', np.linalg.eigvalsh((Hfd+Hfd.T)/2), flush=True)
    print('M15FD relative error',np.linalg.norm(H-Hold)/np.linalg.norm(H),'eigen',np.linalg.eigvalsh((Hold+Hold.T)/2),flush=True)
    np.savez(os.path.join(out, f'validation_fd_{h}.npz'), Hfd=Hfd, gfd=gfd, Hold=Hold)
