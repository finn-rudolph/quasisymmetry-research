"""Frozen reversal score on the original derivative matrix, see second.md."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
import traceback

import trace as tr
import numpy as np
from scipy.optimize import minimize,nnls

from design_input import initial,modify,TRAIN,field_map
from precession import Surface,SIZES
from audit import load


def matrices(case):
    path=tr.HERE/"scratch"/f"design_{case['key']}_fine.npz"
    print("scratch",path.name,"sha256",hashlib.sha256(path.read_bytes()).hexdigest())
    with np.load(path) as archive:
        data={name:archive[name] for name in archive.files}
    if not np.allclose(data["params"][:,0],case["params"],atol=1.e-9,rtol=1.e-9):
        raise ValueError("Initial constraints mismatch")
    if np.max(abs(np.array(case["constraints"])@data["Q"]))>1.e-11:
        raise ValueError("Constraint nullspace mismatch")
    for row in case["rows"]:
        dc=data["V"]@row["coeff"]
        if np.max(abs(dc-row["source"]))>1.e-12:
            raise ValueError("Source basis or signs changed")
    return data


def reversal_rows(field,bound,data,N,bounce_grid):
    matrices=[]
    info=[]
    for i,s in enumerate(TRAIN):
        ring=field.solve(flux=s*bound[1],prev=bound)
        surf=Surface(field,ring,bound[1],bounce_grid)
        stats,W,A=surf.reversal()
        pos=surf.k>0
        c=data["c"][i]
        if np.max(abs(c[:,:,0]-surf.c[:,pos]))>1.e-11:
            raise ValueError("Changed origin")
        signal=(W[:,:,None]*c).sum(axis=0)
        phase=2*np.pi*(np.arange(N)+.5)/N
        op=-2*stats["coeff"]*np.sin(np.outer(phase,surf.k[pos]))@signal
        info.append(dict(s=s,baseline=stats["estimate"],crossing=stats["root"],
                         scale=stats["coeff"],sampled=np.mean(abs(op[:,0]))))
        matrices.append(op)
    R=np.vstack(matrices)
    print("training reversals",info,"score",np.mean(np.abs(R[:,0])),flush=True)
    return R,info


def optimization(data,joint,mat,guarded):
    radius=joint["radius"]
    Q=data["Q"]
    initial=Q.T@joint["coeff"]/radius
    R=mat/np.mean(abs(mat[:,0]))
    M=np.column_stack([R[:,0],radius*R[:,1:]@Q])
    box=np.eye(Q.shape[1]+1)
    box[0,0]=0.
    lim=[box]
    names=["norm"]
    if guarded:
        # E and D caps on the original signed-spectrum linearization.
        T=np.zeros((Q.shape[0]+1,Q.shape[1]+1))
        T[0,0]=1.
        T[1:,1:]=radius*Q
        for k in ["E","response"]:
            G=T.T@data["gram_"+k]@T/(1.10*joint["pred"][k])**2
            lim.append(.5*(G+G.T))
            names.append(k)
    lim=np.stack(lim)
    def g(x):
        y=np.r_[1.,x]
        return np.einsum("i,kij,j->k",y,lim,y)-1.
    def dg(x):
        return 2*(lim@np.r_[1.,x])[:,1:]
    def fun(x):
        t=M[:,0]+M[:,1:]@x
        f=np.sqrt(t*t+mu*mu)
        return f.mean(),(t/f)@M[:,1:]/len(f)
    # The joint proposal is feasible. Move slightly inside all boundaries.
    safe=.99995*initial
    if max(g(safe))>=0.:
        raise ValueError("Failed to find feasible reference")
    x=safe.copy()
    log=[]
    for mu in [1.e-2,1.e-3,1.e-4]:
        result=minimize(fun,x,jac=True,method="SLSQP",constraints={
            "type":"ineq","fun":lambda x:-g(x),"jac":lambda x:-dg(x)},
            options={"maxiter":500,"ftol":5.e-13})
        x=result.x
        log.append(dict(smooth=mu,value=float(result.fun),iters=int(result.nit),
                        message=str(result.message),max_error=float(max(g(x)))))
        if not np.all(np.isfinite(x)) or max(g(x))>2.e-7:
            print(log)
            raise ValueError("Infeasible optimization")
    # Repair a tiny boundary overshoot by convex interpolation.
    if max(g(x))>0.:
        lo,hi=0.,1.
        for _ in range(56):
            z=.5*(lo+hi)
            if max(g((1.-z)*x+z*safe))>0.:
                lo=z
            else:
                hi=z
        x=(1-hi)*x+hi*safe
    raw=np.mean(abs(M[:,0]+M[:,1:]@x))
    f,df=fun(x)
    active=g(x)>-1.e-6
    lam=np.zeros(len(names))
    if np.any(active):
        lam[active]=nnls(dg(x)[active].T,-df)[0]
    # Convex Lagrangian lower estimate on the unit ball, subtracting mu
    # for smoothing. This bound does not rely on a solver success flag.
    grad=df+lam@dg(x)
    lower=f+lam@g(x)-grad@x-np.linalg.norm(grad)-mu
    gap=float(raw-lower)
    record=dict(cost=raw,smooth=f,constraints=names,residuals=g(x).tolist(),
                dual=lam.tolist(),gap=gap,log=log)
    if gap < -1.e-9 or gap>.001 or max(g(x))>3.e-12:
        print(record)
        raise ValueError("Inadequate primal-dual accuracy")
    return radius*Q@x,record


def row(data,tag,radius,x,mat,details,dense):
    y=np.r_[1.,x]
    pred={k[5:]:float(np.sqrt(y@H@y)) for k,H in data.items() if k.startswith("gram_")}
    pred["reversal"]=np.mean(abs(mat@y))
    dc=data["V"]@x
    return dict(score=tag,radius=radius,coeff=x.tolist(),source=dc.tolist(),budget=2.,
                length=np.linalg.norm(x),dense_length=np.linalg.norm(dense@dc),
                linear=(data["params"][:,1:]@x).tolist(),pred=pred,solver=details)


def propose(case,lib,args):
    start=time.perf_counter()
    key=case["key"]
    field,bound=initial(key,lib,True)
    data=matrices(case)
    mat,info=reversal_rows(field,bound,data,args.labels,SIZES[args.grid])
    dense,err=field_map(field,bound,31,47)
    frozen=[]
    for item in case["rows"]:
        v=np.r_[1.,item["coeff"]]
        frozen.append([item["budget"],item["score"],np.mean(abs(mat@v))])
    joint=next(d for d in case["rows"] if d["budget"]==2 and d["score"]=="joint")
    rows=[]
    for tag in ["root","capped"]:
        x,quality=optimization(data,joint,mat,tag=="capped")
        result=row(data,tag,joint["radius"],x,mat,quality,dense)
        rows.append(result)
        print(key,tag,"training",result["pred"],"fraction",result["length"]/joint["radius"],
              "primal-dual gap",quality["gap"],"caps",quality["residuals"],flush=True)
    print(key,"elapsed",time.perf_counter()-start)
    return dict(key=key,edge=case["edge"],source_hash=case["source_hash"],labels=args.labels,
                grid=args.grid,training=info,frozen=frozen,initial=np.mean(abs(mat[:,0])),
                rows=rows)


def restore(field,bound,data,original,tol):
    # Coordinates in the fixed normal directions. Use the derivative from
    # the unperturbed field first, then secant updates of the 3 by 3 matrix.
    x0=np.array(original["coeff"])
    size=np.linalg.norm(x0)
    jac=data["params"][:,1:]
    scale=np.linalg.norm(jac,axis=1)
    A=jac/scale[:,None]
    N=np.linalg.svd(A,full_matrices=False)[2].T
    tangent=x0-N@(N.T@x0)
    tangent/=np.linalg.norm(tangent)
    if np.linalg.norm(tangent*size-x0)>size*1.e-8:
        raise ValueError("Non-tangent proposal")
    B=A@N
    hist=[]
    def evaluate(z):
        if z@z>=1.:
            raise ValueError("Normal step exceeds total budget")
        x=size*(np.sqrt(1-z@z)*tangent+N@z)
        new=modify(field,data["V"],x)
        torus=new.solve(flux=bound[1],prev=bound)
        diff=np.array([new.axis,new.iota,torus[0][-1]])-data["params"][:,0]
        hist.append(dict(correction=z.tolist(),errors=diff.tolist()))
        return diff/(scale*size),x
    z=np.zeros(3)
    r,x=evaluate(z)
    for _ in range(10):
        if np.max(abs(r*scale*size))<tol:
            return x,dict(history=hist,normal_fraction=np.linalg.norm(z),
                          rel_change=np.linalg.norm(x-x0)/size)
        step=np.linalg.solve(B,-r)
        new=z+step
        rn,x=evaluate(new)
        B+=np.outer(rn-r-B@step,step)/(step@step)
        z,r=new,rn
    print("iterations",hist,flush=True)
    raise ValueError("Nonlinear restoration did not converge")


def restored(case,lib,args):
    start=time.perf_counter()
    key=case["key"]
    field,bound=initial(key,lib,True)
    data=matrices(case)
    mat,info=reversal_rows(field,bound,data,args.labels,SIZES[args.grid])
    dense,err=field_map(field,bound,31,47)
    ext=next(c for c in load(args.restore) if c["key"]==key)
    inp=case["rows"]+ext["rows"]
    rows=[]
    for tag in args.names:
        original=next(d for d in inp if d["budget"]==2. and d["score"]==tag)
        x,quality=restore(field,bound,data,original,args.tol)
        result=row(data,tag,original["radius"],x,mat,quality,dense)
        rows.append(result)
        print(key,tag,"changes",quality["rel_change"],"params errors first and last",
              quality["history"][0]["errors"],quality["history"][-1]["errors"],
              "iterations",len(quality["history"])-1,"elapsed",time.perf_counter()-start,flush=True)
    return dict(key=key,edge=case["edge"],source_hash=case["source_hash"],labels=args.labels,
                grid=args.grid,training=info,restore=args.restore,rows=rows)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--labels",type=int,default=1024)
    p.add_argument("--grid",choices=SIZES,default="base")
    p.add_argument("--out",default="reversal_steps.json")
    p.add_argument("--restore",help="Restore original steps and proposals from this file")
    p.add_argument("--names",nargs="+",default=["E","response","joint","root","capped"])
    p.add_argument("--keys",nargs="+",default=["QA0","QH0"])
    p.add_argument("--tol",type=float,default=2.e-11)
    args=p.parse_args()
    path=tr.HERE/args.out
    if path.parent!=tr.HERE or path.suffix!=".json":
        raise ValueError("Lane JSON only")
    lib=tr.library()
    cases=load("redesign_steps_fine")
    run=restored if args.restore else propose
    output=[run(next(c for c in cases if c["key"]==k),lib,args) for k in args.keys]
    path.write_text(json.dumps(output,indent=1,allow_nan=False)+"\n")
    print("DONE",len(output),"cases",sum(len(c["rows"]) for c in output),"proposals")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

