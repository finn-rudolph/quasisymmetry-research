"""Evaluate completed one-step designs with independently refitted fields."""
from __future__ import annotations

import argparse
import json
import sys
import time
import traceback

import trace as tr
import numpy as np
from scipy.special import roots_legendre

from design_input import initial,modify,TRAIN,HOLD,WIDER
import bounce as b
from response import kernel,signal
from audit import load

BASE=(384,192,2048,672,128,48)
FINE=(768,256,4096,896,256,96)


def quadrature(lo,hi,n):
    x,w=roots_legendre(n)
    return .5*((hi-lo)*x+hi+lo),.5*(hi-lo)*w


def verify_band(f,q,wide):
    band=WIDER if wide else b.BAND
    # Try a closer pair of end guards if the sufficient test of
    # bounce.data at pi/8 is too conservative.
    for theta in [np.pi/8,np.pi/10,np.pi/12,np.pi/16]:
        try:
            spec,stats=b.data(f,q,band,theta)
            stats["guard_angle"]=theta
            return spec,stats
        except ValueError as exc:
            if not str(exc).startswith("Check well hypotheses"):
                raise
    return None,None


def direct(spec,grid,fn,wide,shift):
    # A separate Gauss rule in each component of the extended band.
    # Derivative of the true action is also checked by FFT of its values.
    nt,nu,ng,nb,nq,nw=grid
    P,w,m,k,c,(lo,hi)=spec
    strength=1+b.angular(c,m,k,(nt,nu))
    v2=np.mean(strength**(-2))
    cutoff=lambda y: np.sqrt(np.maximum(0.,(1+y-strength)/(1+y)))
    angular_prob=np.mean((cutoff(hi)-cutoff(lo))/strength**2)/v2
    if wide:
        mid=lo+(hi-lo)*(np.array(b.BAND)-WIDER[0])/(WIDER[1]-WIDER[0])
        parts=[("D",*mid,nq),("low",lo,mid[0],nw),("high",mid[1],hi,nw)]
    else:
        parts=[("D",lo,hi,nq)]
    y,weights=map(np.concatenate,zip(*(quadrature(*x[1:]) for x in parts),strict=True))
    B,KB=b.along_lines(spec,grid,shift)
    angles=np.pi*(np.arange(nb)+.5)/nb
    out=np.zeros((nu,len(y),5))
    error=fn(nu,ng,len(y),nb,B,KB,y,np.cos(angles),np.sin(angles),out)
    if error or not np.all(np.isfinite(out)):
        raise ValueError(f"Unresolved bounce calculation {error}")
    action,time_b,C,S,guard=out.transpose(2,0,1)
    freq=np.fft.fftfreq(nu,1./nu)
    dJ=np.fft.ifft(1j*P*freq[:,None]*np.fft.fft(action,axis=0),axis=0).real
    weights/=4*np.pi*v2*(1+y)**2
    contrib=weights*np.mean(C*C/time_b,axis=0)/w**2
    diff=np.linalg.norm(C+dJ)/np.linalg.norm(C)
    prob=weights@np.mean(time_b,axis=0)
    if contrib.sum()>weights@np.mean(S,axis=0)/w**2*(1.+1.e-7):
        raise ValueError("Drive bound violated")
    ans=dict(guard=guard.min(),action_error=diff,prob=prob,prob_check=abs(prob/angular_prob-1.))
    i=0
    for name,_,_,n in parts:
        ans[name]=np.sqrt(contrib[i:i+n].sum())
        i+=n
    if wide:
        ans.update(wings=np.hypot(ans["low"],ans["high"]),wide=np.sqrt(contrib.sum()))
    return ans


def observe(f,q,s,grid,fn,wide,shift):
    spec,stats=verify_band(f,q,wide)
    base=dict(s=s,E=q["E"],strength=q["rmsB"]/np.sqrt(2),iota=q["iota"],Jerr=q["Jerr"],
              tail=q["tail"],parity=q["parity"],specErr=q["specErr"],weightErr=q["weightErr"])
    if spec is None:
        print("INELIGIBLE simple-well check on",s,"extended" if wide else "interior")
        return dict(base,ok=False)
    stats.update(base,ok=True)
    stats.update(direct(spec,grid,fn,wide,shift))
    # Use the freshly solved spectrum and transform to test new kernels.
    P,w,m,k,c,_=spec
    W,_=kernel(spec,grid[4],grid[3],band=b.BAND)
    C=c[:,k>0]
    stats.update(lin=np.linalg.norm(signal(W,C)),diag=np.linalg.norm(W*C[None,:,:]),
                 half=np.sqrt(2*np.sum(C*C*P*k[k>0])))
    return stats


def measure(f,edge,grid,fn,shift,training=True,holdout=True):
    seed=f.solve(launch=f.edge)
    outer=f.solve(flux=edge,prev=seed)
    data={}
    for label,coords,wide,test in [("training",TRAIN,False,training),("held",HOLD,True,holdout)]:
        if not test:
            continue
        obs=[]
        for s in coords:
            ring=f.solve(flux=s*edge,prev=outer)
            q=f.analyze(*ring,strengths=True)
            obs.append(observe(f,q,s,grid,fn,wide,shift))
        ok=all(x["ok"] for x in obs)
        keys=["E","strength"]
        if ok:
            keys+=["D","lin","diag","half"]
            if wide:
                keys+=["low","high","wings","wide"]
        rms={k:np.sqrt(np.mean([a[k]**2 for a in obs])) for k in keys}
        data[label]=dict(rings=obs,scores=rms,ok=ok)
    return dict(params=[f.axis,f.iota,outer[0][-1]],E0=f.on_axis(),**data)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("steps",nargs="?",default="redesign_steps")
    p.add_argument("--out",default="redesign_eval.json")
    p.add_argument("--fine",action="store_true")
    p.add_argument("--names",nargs="+")
    p.add_argument("--keys",nargs="+")
    p.add_argument("--shift",type=float)
    args=p.parse_args()
    out=tr.HERE/args.out
    if out.parent!=tr.HERE or out.suffix!=".json":
        raise ValueError("Lane JSON output")
    grid=FINE if args.fine else BASE
    shift=(.5 if args.fine else 0.) if args.shift is None else args.shift
    lib,fn=tr.library(),b.library()
    results=[]
    print("grid",grid,"shift",shift,"file",args.steps,flush=True)
    for case in load(args.steps):
        key=case["key"]
        if args.keys and key not in args.keys:
            continue
        f,boundary=initial(key,lib,args.fine)
        if f.digest!=case["source_hash"] or abs(boundary[1]/case["edge"]-1)>1.e-8:
            raise ValueError("Initial design mismatch")
        start=time.perf_counter()
        zero=measure(f,case["edge"],grid,fn,shift)
        print(key,"initial",zero["held"]["scores"],f"{time.perf_counter()-start:.2f}s",flush=True)
        rows=[]
        for step in case["rows"]:
            if args.names and step["score"] not in args.names:
                continue
            start=time.perf_counter()
            dc=np.array(step["source"])
            new=modify(f,dc[:,None],np.ones(1))
            d=measure(new,case["edge"],grid,fn,shift)
            d.update(score=step["score"],budget=step["budget"])
            rows.append(d)
            print(key,d["budget"],d["score"],
                  " ".join(f"{k}={v:.6g}" for k,v in d["held"]["scores"].items()),
                  f"{time.perf_counter()-start:.2f}s",flush=True)
        if not rows:
            raise ValueError("Missing trial designs")
        results.append(dict(key=key,grid=grid,shift=shift,edge=case["edge"],step_file=args.steps,
                            origin=zero,rows=rows))
    if not results:
        raise ValueError("No cases")
    out.write_text(json.dumps(results,indent=1,allow_nan=False)+"\n")
    print("DONE",len(results),"starting fields,",sum(len(r["rows"]) for r in results),"proposals")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
