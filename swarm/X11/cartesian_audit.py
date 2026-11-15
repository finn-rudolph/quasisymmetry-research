"""Audit M19's Cartesian fiber at fixed scale; never write outside X11.
The Cartesian Phi norm differs from the chart objective. This tests numerical
rank/conditioning, not stationarity or an exact root. Generic ranks are checked
against singular gaps and direct recomputation, not assumed as certificates.
"""
import argparse,json,runpy,sys
from pathlib import Path
import numpy as np
p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('tag')
p.add_argument('--k',type=float,default=4.);a=p.parse_args()
sys.path.insert(0,'swarm/M19')
sys.argv=['swarm/M19/cfiber.py',a.source,'11','unit=11','rho=0.3',f'k={a.k}']
data=runpy.run_path('swarm/M19/cfiber.py',run_name='__main__')
M,P,h,p0=[data[k] for k in ['M','Pm','h','ph0']]
n=M.shape[1];rank=n-26;phi_rank=17;results=[]
cn=np.maximum(np.linalg.norm(M,axis=0),np.linalg.norm(P,axis=0))
eq=1/np.maximum(cn,1e-12)
for mode in ['forced_rank','column_equilibrated','row_column_equilibrated']:
    d=np.ones(n) if mode=='forced_rank' else eq
    T=M*d[None,:];w=np.ones(len(h))
    if mode=='row_column_equilibrated':
        rn=np.linalg.norm(T,axis=1);w=1/np.maximum(rn,max(rn)*1e-4)
    U,s,Vt=np.linalg.svd(T*w[:,None],full_matrices=False)
    part=d*(-Vt[:rank].T@((U[:,:rank].T@(w*h))/s[:rank]))
    Nf=d[:,None]*Vt[rank:].T;G=P@Nf;phi0=p0+P@part
    ug,sg,vg=np.linalg.svd(G,full_matrices=False)
    residual=phi0-ug[:,:phi_rank]@(ug[:,:phi_rank].T@phi0)
    z=-vg[:phi_rank].T@((ug[:,:phi_rank].T@phi0)/sg[:phi_rank])
    high=part+Nf@z;X=data['Y0'].copy();X[data['iH']]=high;S=data['S']
    full_c=float(np.linalg.norm(S.residual(X)))
    direct_phi=float(np.linalg.norm(S.deg_part(S.phi(X),7)))
    value=float(np.linalg.norm(residual));gapM=float(s[rank-1]/s[rank]);gapP=float(sg[phi_rank-1]/sg[phi_rank])
    rec=dict(mode=mode,k=a.k,rank=rank,fiber_dimension=26,phi_rank=phi_rank,
             matrix_singular_window=s[rank-2:rank+3].tolist(),matrix_gap=gapM,
             phi_singular_window=sg[phi_rank-2:phi_rank+3].tolist(),phi_gap=gapP,
             constraint_part=float(np.linalg.norm(M@part+h)),
             constraint_opt_linear=float(np.linalg.norm(M@high+h)),
             constraint_opt_direct=full_c,projection_phi=value,direct_phi=direct_phi,
             unit_u_phi=value*a.k**11,max_high_coefficient=float(np.max(np.abs(high))),
             scale_range=[float(min(d)),float(max(d))])
    rec['credible_float_projection']=bool(gapM>1e3 and gapP>1e3 and full_c<1e-9
                                         and abs(direct_phi-value)<max(1e-3*value,1e-12))
    results.append(rec);print('X11_AUDIT',json.dumps(rec),flush=True)
(Path('swarm/X11/runs')/(a.tag+'.json')).write_text(json.dumps(results,indent=2))
