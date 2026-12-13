"""One constrained local source design step. See redesign.md before use."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
import traceback

import trace as tr
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import brentq

import bounce
from design_input import TRAIN,HOLD,WIDER,initial,basis,field_map,modify
from response import kernel


def unpack(f,edge,coords=TRAIN,prev=None):
    if prev is None:
        seed=f.solve(launch=f.edge)
        bound=f.solve(flux=edge,prev=seed)
    else:
        bound=prev
    cs=np.array([f.axis,f.iota,bound[0][-1]])
    records=[]
    for s in coords:
        ring=f.solve(flux=s*edge,prev=bound)
        q=f.analyze(*ring,strengths=True)
        spec,stats=bounce.data(f,q)
        flip=q["strengths"][tr.POL+1,tr.TOR+f.helicity//f.nfp]>0
        records.append((q,spec,stats,bool(flip)))
    return cs,records


def coordinates(obs):
    cs,records=obs
    vector=np.stack([q["vector"] for q,_,_,_ in records])
    co=np.stack([spec[4][:,spec[3]>0] for _,spec,_,_ in records])
    return dict(E=vector,c=co,params=cs)


def operators(q,grid):
    W=[]
    for _,spec,_,_ in q[1]:
        W.append(kernel(spec,*grid)[0])
    P,w,m,k,c,levels=q[1][0][1]
    return np.array(W),P*k[k>0]


def jacobian(f,edge,V,step,base):
    zero=coordinates(base)
    dim=V.shape[1]
    jac={k:np.empty(a.shape+(dim+1,)) for k,a in zero.items()}
    for k,a in zero.items():
        jac[k][...,0]=a
    for i,unit in enumerate(np.eye(dim)):
        start=time.perf_counter()
        results=[]
        for sign in [-1,1]:
            new=modify(f,V,sign*step*unit)
            state=unpack(new,edge)
            if any(u[-1]!=v[-1] for u,v in zip(base[1],state[1],strict=True)):
                raise ValueError("Phase convention changed")
            results.append(coordinates(state))
        a,b=results
        for k in zero:
            jac[k][...,i+1]=(b[k]-a[k])/(2*step)
        print(f"column {i+1}/{dim}",f"{time.perf_counter()-start:.2f}s",flush=True)
    return jac


def scores(jac,W,frequencies):
    # Use one k block at a time in the real convention, k>0. The factor
    # sqrt(2) from its conjugate is already in W. All radii have equal weight.
    n=len(W)
    norm=lambda x:x.reshape(-1,x.shape[-1])/np.sqrt(n)
    c=jac["c"]
    obs=dict(E=norm(jac["E"]),strength=norm(np.sqrt(2.)*c),
             half=norm(c*np.sqrt(2*frequencies)[:,None]),
             diag=norm(c*np.linalg.norm(W,axis=1)[:,:,:,None]),
             response=norm(np.einsum("sqmk,smkd->sqkd",W,c)))
    # Each column zero is the baseline, other columns are first variations.
    grams={k:M.T@M for k,M in obs.items()}
    grams["joint"]=.5*(grams["E"]/grams["E"][0,0]+
                       grams["response"]/grams["response"][0,0])
    return grams


def solve_step(gram,Q,radius):
    # Minimize [1,x]^T G [1,x], x=Q a, ||a||<=radius.
    G=gram/gram[0,0]
    H=Q.T@G[1:,1:]@Q
    g=Q.T@G[1:,0]
    d,U=np.linalg.eigh(.5*(H+H.T))
    if d[0]<1.e-13*d[-1]:
        raise ValueError(f"Unresolved constrained Hessian {d[0]/d[-1]}")
    r=U.T@g
    at=lambda nu:-r/(d+nu)
    excess=lambda nu:np.linalg.norm(at(nu))/radius-1
    nu=0. if excess(0.)<=0 else brentq(excess,0.,2*np.linalg.norm(r)/radius,rtol=1.e-14)
    step=Q@(U@at(nu))
    rel=np.linalg.norm((H+nu*np.eye(len(d)))@(Q.T@step)+g)/np.linalg.norm(g)
    if rel>1.e-8 or np.linalg.norm(step)>radius*(1.+1.e-10):
        raise ValueError("Optimization KKT equations failed")
    return step,dict(multiplier=nu,normal_residual=rel,cond=float(d[-1]/d[0]))



def proposals(key,lib,dim,budgets,step,fine,cache=False):
    start=time.perf_counter()
    f,boundary=initial(key,lib,fine)
    V,info=basis(f,boundary,dim)
    dense,err=field_map(f,boundary,31,47)
    edge=boundary[1]
    origin=unpack(f,edge,prev=boundary)
    W,k=operators(origin,(256,896) if fine else (128,672))
    print(key,"edge",edge,"singular gap",info["scales"][-2]/info["scales"][-1],
          "dense map error",err,"seconds to set up",time.perf_counter()-start,flush=True)
    jac=jacobian(f,edge,V,step,origin)
    # Nullspace of the three physical constraints, normalized before SVD.
    A=jac["params"][:,1:]
    scale=np.linalg.norm(A,axis=1)
    A=A/scale[:,None]
    Q=null_space(A,rcond=1.e-10)
    if Q.shape[1]!=dim-3:
        raise ValueError("Degenerate constraint Jacobian")
    grams=scores(jac,W,k)
    if cache:
        # Optional replay data for follow-on tests. The original steps
        # use only grams above. Keep the derivative matrices outside git.
        directory=tr.HERE/"scratch"
        directory.mkdir(exist_ok=True)
        path=directory/f"design_{key}_{'fine' if fine else 'base'}.npz"
        np.savez(path,**jac,Q=Q,V=V,**{"gram_"+name:G for name,G in grams.items()})
        print("scratch",path.name,"sha256",hashlib.sha256(path.read_bytes()).hexdigest())
    baseline={name:float(np.sqrt(G[0,0])) for name,G in grams.items()}
    print(key,"training scores",baseline,"start params",origin[0],flush=True)
    curves=[]
    for cost in budgets:
        radius=cost*baseline["strength"]
        for tag,G in grams.items():
            x,stats=solve_step(G,Q,radius)
            y=np.r_[1.,x]
            dc=V@x
            stats.update(linear_constraints=(jac["params"][:,1:]@x).tolist(),
                         length=float(np.linalg.norm(x)),dense_length=float(np.linalg.norm(dense@dc)))
            pred={name:float(np.sqrt(y@H@y)) for name,H in grams.items()}
            if pred[tag]>=baseline[tag] or not np.all(np.isfinite(list(pred.values()))):
                raise ValueError("Invalid quadratic optimization prediction")
            print(key,cost,tag,"step",np.linalg.norm(x),"E and response ratios",
                  pred["E"]/baseline["E"],pred["response"]/baseline["response"],flush=True)
            curves.append(dict(budget=cost,radius=radius,score=tag,pred=pred,
                               source=dc.tolist(),coeff=x.tolist(),solver=stats))
    print(key,"elapsed",time.perf_counter()-start)
    return dict(key=key,fine=fine,dim=dim,step=step,budgets=budgets,source_hash=f.digest,
                edge=edge,params=origin[0].tolist(),initial=baseline,basis=info,
                dense_error=err,scales=scale.tolist(),constraints=A.tolist(),rows=curves)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--keys",nargs="+",default=["QA0","QH0"])
    p.add_argument("--dim",type=int,default=32)
    p.add_argument("--budgets",type=float,nargs="+",default=[.5,2.])
    p.add_argument("--step",type=float)
    p.add_argument("--fine",action="store_true")
    p.add_argument("--cache",action="store_true",help="Write regenerable follow-on matrices under scratch")
    p.add_argument("--out",default="redesign_steps.json")
    args=p.parse_args()
    out=tr.HERE/args.out
    if out.parent!=tr.HERE or out.suffix!=".json":
        raise ValueError("Output JSON must be in lane")
    lib=tr.library()
    fd=args.step or (5.e-7 if args.fine else 1.e-6)
    print("Training flux fractions",TRAIN,"band",bounce.BAND,"step",fd,
          "fine",args.fine,"dimension",args.dim,flush=True)
    results=[proposals(key,lib,args.dim,args.budgets,fd,args.fine,args.cache) for key in args.keys]
    out.write_text(json.dumps(results,indent=1,allow_nan=False)+"\n")
    print("DONE",len(results),"initial designs,",sum(len(r["rows"]) for r in results),"steps")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
