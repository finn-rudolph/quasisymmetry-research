"""Trust-region Newton with exact reduced Hessian and strictly optimised high fibers.

Usage: continue.py start.npy tag --rho .3 --its 150 --tr .05
Inputs default to free stage-11 layout; optional --input-rho/--input-stage/--fixed-input.
Creates checkpoints, JSONL metrics, and a final endpoint only inside X5/runs.
Create X5/runs/<tag>.stop to stop after a completed iteration.
"""
import argparse
import json
import os
import time
import numpy as np
from exact_hessian import *

p=argparse.ArgumentParser()
p.add_argument('start'); p.add_argument('tag')
p.add_argument('--rho',type=float,default=.3)
p.add_argument('--input-rho',type=float)
p.add_argument('--input-stage',type=int,default=11)
p.add_argument('--fixed-input',action='store_true')
p.add_argument('--C0',type=float,default=.7); p.add_argument('--u0',type=float,default=1.)
p.add_argument('--its',type=int,default=150); p.add_argument('--tr',type=float,default=.05)
p.add_argument('--tr-max',type=float,default=.5)
p.add_argument('--normalize',action='store_true')
args=p.parse_args()
out=os.path.join(os.path.dirname(__file__),'runs')
t0=time.time()
S=mk(11,args.rho,free=True); S.chunk=64
So=mk(args.input_stage,args.input_rho or args.rho,free=not args.fixed_input,C0=args.C0,Xe0=args.u0)
Bk=Blocks(NormalizedStage(S) if args.normalize else Stage(S)); EH=ExactHessian(Bk)
y=rescale(So,load_vec(args.start),S)
y,nc,D=feasible_optimal(Bk,y)
tr=args.tr
trace=open(os.path.join(out,args.tag+'.jsonl'),'w',buffering=1)
for it in range(args.its+1):
    info=diagnostics(Bk,y,D)
    info.update(it=it,obj=float(D['obj']),constraint=float(nc),seconds=time.time()-t0,tr=tr)
    if it%10==0:
        np.save(os.path.join(out,f'{args.tag}_{it:04d}.npy'),y)
        np.savetxt(os.path.join(out,f'{args.tag}_{it:04d}_coefficients.txt'),y,fmt='%.17e')
    np.save(os.path.join(out,args.tag+'.npy'),y)
    print(f'[{args.tag}] {it}: obj={D["obj"]:.10e} c={nc:.1e} C/u={info["C_over_u"]:.5f} es/u4={info["es_over_u4"]:.5f} '
          f'beta={info["beta0"]:.4f} growth={info["chart_growth"]:.3f}/{info["normal_growth"]:.3f} '
          f'strain={info["strain_mod_flux"]:.4f} s46={info["s46"]:.2e} t={time.time()-t0:.1f}',flush=True)
    if it==args.its or os.path.exists(os.path.join(out,args.tag+'.stop')):
        trace.write(json.dumps(info)+'\n'); break
    g,H,hi=EH(y,D)
    w=np.linalg.eigvalsh(H)
    info.update(hessian_eigenvalues=w.tolist(),gradient=float(np.linalg.norm(g)),
                hessian_seconds=hi['seconds'],multiplier_error=float(hi['multiplier_error']))
    accepted=False
    for attempt in range(12):
        beta=trust_step(g,H,tr)
        pred=-(g@beta+.5*beta@H@beta)
        yt=y+EH.optimal_lift@beta
        try:
            yt,nct,Dt=feasible_optimal(Bk,yt)
            act=.5*(D['obj']**2-Dt['obj']**2)
            ratio=act/pred if pred>0 else -1.
        except (np.linalg.LinAlgError,ValueError,FloatingPointError) as exc:
            print(f'candidate error: {exc}',flush=True)
            nct=np.inf; ratio=-1.; act=-1.
        if nct<1e-10 and act>0 and ratio>.03:
            accepted=True; break
        tr/=2
    info.update(accepted=accepted,ratio=float(ratio),step=float(np.linalg.norm(beta)),attempts=attempt+1)
    trace.write(json.dumps(info)+'\n')
    print(f'  step ok={accepted} ratio={ratio:.3f} tr={tr:.2e} eig={w[0]:+.3e}..{w[-1]:.3e} '
          f'|g|={np.linalg.norm(g):.3e} Hess={hi["seconds"]:.2f}s attempts={attempt+1}',flush=True)
    if accepted:
        y,nc,D=yt,nct,Dt
        if ratio>.7 and np.linalg.norm(beta)>.8*tr:
            tr=min(args.tr_max,2*tr)
        elif ratio<.2:
            tr/=2
    else:
        break
    if tr<1e-7:
        print('STOP: trust radius below 1e-7; numerical/stationarity audit required.',flush=True)
        break
trace.close()
np.save(os.path.join(out,args.tag+'.npy'),y)
np.savetxt(os.path.join(out,args.tag+'_coefficients.txt'),y,fmt='%.17e')
print(f'END {args.tag} obj={D["obj"]:.12e} c={nc:.2e} elapsed={time.time()-t0:.1f}s',flush=True)
