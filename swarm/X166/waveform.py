"""Compare the field-only screen to short harmonic fits on the same lines.

M5/M13 motivate the harmonic comparison. These are different starts,
integration spans, solvers and scoring tasks. See waveform.md.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import traceback

import trace as tr
from prescreen import seeds,follow,score
from decision import PAIRS,paths,mixture,WG
import numpy as np
from scipy.optimize import minimize_scalar


def fitline(s,dt,b,y,base,width,order):
    s=s-s[0]
    line_weight=dt.copy()
    line_weight[[0,-1]]*=.5
    b0=np.average(b,weights=line_weight)
    w=np.sqrt(line_weight)*(np.sin(np.pi*s/s[-1])**2)
    x=(s-.5*s[-1])[:,None]*np.arange(1,order+1)
    d0=w*(b-b0)
    def design(shift):
        phase=x*(base+shift)
        return w[:,None]*np.column_stack([np.ones(len(s)),np.cos(phase),np.sin(phase)])
    def residual(A,values):
        coef,_,rank,values_s=np.linalg.lstsq(A,values,rcond=None)
        if rank!=A.shape[1] or values_s[-1]<1.e-8*values_s[0]:
            raise ValueError("Poorly resolved harmonic basis")
        res=values-A@coef
        return res@res,values_s[0]/values_s[-1]
    def obj(h):
        return residual(design(h),d0)[0]
    # Search near the already known axial transform and retain at least
    # the score at shift zero, at the endpoints and on the coarse grid.
    coarse=np.linspace(-width,width,5)
    values=[obj(h) for h in coarse]
    j=int(np.argmin(values))
    lo,hi=coarse[max(0,j-1)],coarse[min(4,j+1)]
    result=minimize_scalar(obj,bounds=(lo,hi),method="bounded",
                           options=dict(xatol=5.e-14,maxiter=80))
    if not result.success:
        raise ValueError(result.message)
    shift=result.x if result.fun<values[j] else coarse[j]
    A=design(shift)
    r,cond=residual(A,d0)
    # For a helical waveform the trace derivative has no constant part.
    dy,cy=residual(A[:,1:],w*y)
    return r/(b0*b0),w@w,dy,(w/b)@(w/b),shift,max(cond,cy),result.nfev+len(coarse)


def evaluate(fld,psi,nt,panels,turns,width=.02,order=8):
    R,Z,rt,zt=seeds(fld,psi,nt,0.)
    save={}
    data,checks=follow(fld,R,Z,panels,turns,save)
    y,a,b,v2,dt,bp=data
    s=save["phi"]
    n0=fld.iota-fld.helicity
    mat=np.array([fitline(s[i],dt[i],1./np.sqrt(v2[i]),y[i],n0,width,order)
                  for i in range(len(R))])
    def aggregate(rows):
        return (bp*rows).reshape(4,nt).sum(axis=1)
    def pair(k,l):
        profile=np.sqrt(aggregate(mat[:,k])/aggregate(mat[:,l]))
        return profile,np.sqrt(WG@(profile[:3]**2))
    B,br=pair(0,1)
    Y,yr=pair(2,3)
    window=np.sin(np.pi*(s-s[:,:1])/(s[:,-1:]-s[:,:1]))**4
    # Same trajectories, same weight, no harmonics or transform for D.
    coef=(fld.helicity-fld.iota)*np.stack([rt,zt])
    D=score((y,a,b,v2,dt*window,bp),nt,coef,dt.shape[1]-1)
    flat=score(data,nt,coef,dt.shape[1]-1)
    # Extra control with one angle on each ring, the outboard start.
    central=mat.reshape(4,nt,-1)[:,0]
    Bs=np.sqrt(central[:,0]/central[:,1])
    Ys=np.sqrt(central[:,2]/central[:,3])
    metrics=dict(B=br,Y=yr,D=D["flux"],D_flat=flat["flux"],
                 B_one=np.sqrt(WG@(Bs[:3]**2)),Y_one=np.sqrt(WG@(Ys[:3]**2)))
    outer=dict(B=B[-1],Y=Y[-1],D=D["profile"][-1],D_flat=flat["profile"][-1],
               B_one=Bs[-1],Y_one=Ys[-1])
    return dict(metrics=metrics,outer=outer,max_shift=np.max(abs(mat[:,4])),
                constrained=int(np.sum(abs(mat[:,4])>width-1.e-5)),
                max_cond=max(mat[:,5]),calls=int(mat[:,6].sum()),rank=D["rank"],checks=checks)


def summary(files):
    from audit import load,relative
    data=[load(f) for f in files]
    ref=load("decision_fine")
    assert len(ref)==4 and all(len(s)==4 for s in data)
    examples={}
    for b,*trials in zip(ref,*data,strict=True):
        tag=b["pair"]
        assert all(d["pair"]==tag and d["psi"]==b["psi"] and
                   [q["j"] for q in d["rows"]]==list(range(17)) for d in trials)
        choices=trials[-1]["rows"][0]["metrics"].keys()
        print("path",tag)
        for d in trials:
            vals=d["rows"]
            print("turns",d["turns"],"nt",d["nt"],"panels",d["panels"],"constrained",
                  sum(r["constrained"] for r in vals),"max shift",max(r["max_shift"] for r in vals),
                  "max cond",max(r["max_cond"] for r in vals),"min rank",min(r["rank"] for r in vals))
        goals=np.stack([[r[k] for r in b["rows"]] for k in ("rms","b_rms","peak")])
        print("reference RMS, b_RMS, peak",np.argmin(goals,axis=1))
        for mode in ["metrics","outer"]:
            print(mode,"picks, RMS/b_RMS/peak excess, score range over intended goal, gap, change vs last")
            for key in choices:
                arr=[np.array([q[mode][key] for q in g["rows"]]) for g in trials]
                picks=[int(np.argmin(x)) for x in arr]
                targets=goals[:,picks[-1]]/goals.min(axis=1)-1
                goal=goals[1 if key[0]=="B" else 0] if mode=="metrics" else goals[-1]
                ratios=arr[-1]/goal
                change=[relative(x,arr[-1]) for x in arr[:-1]]
                gap=np.sort(arr[-1])[1]/np.min(arr[-1])-1
                print(key,picks,*(f"{x:.6g}" for x in [*targets,min(ratios),max(ratios),gap,*change]))
                examples.setdefault((mode,key),[]).append((picks,targets,min(ratios),max(ratios),gap,change))
    print("All paths. Picks, worst excesses in RMS, b_RMS, peak, relative range, min gap, "
          "changed picks, max relative difference versus last")
    for tag,vals in examples.items():
        idx,t,lo,hi,gaps,diffs=map(np.array,zip(*vals,strict=True))
        print(*tag,idx[:,-1],*(f"{x:.6g}" for x in [*t.max(axis=0),min(lo),max(hi),min(gaps)]),
              np.sum(idx[:,:-1]!=idx[:,-1:],axis=0),diffs.max(axis=0))
    print("DONE",len(files),"grids, 68 designs each")


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--summary",nargs="+")
    p.add_argument("--pairs",nargs="+",default=list(PAIRS))
    p.add_argument("--js",type=int,nargs="+",default=list(range(17)))
    p.add_argument("--angles",type=int)
    p.add_argument("--panels",type=int)
    p.add_argument("--fine",action="store_true")
    p.add_argument("--turns",type=int,default=2)
    p.add_argument("--out",default="waveform.json")
    args=p.parse_args()
    if args.summary:
        summary(args.summary)
        return
    path=tr.HERE/args.out
    if path.parent!=tr.HERE or path.suffix!=".json":
        raise ValueError("JSON in lane")
    kernel=tr.library()
    nt=args.angles or (16 if args.fine else 8)
    panels=args.panels or (320 if args.fine else 192)
    trials=[]
    for tag in args.pairs:
        a,b,psi=paths(tag,kernel,args.fine)
        rows=[]
        for j in args.js:
            start=time.perf_counter()
            f=mixture(a,b,j/16)
            d=evaluate(f,psi,nt,panels,args.turns)
            d["j"]=j
            rows.append(d)
            print(tag,j,"B={B:.5g} Y={Y:.5g} D={D:.5g} D_flat={D_flat:.5g}".format(**d["metrics"]),
                  f'max shift {d["max_shift"]:.2g} condition {d["max_cond"]:.3g} '
                  f'{time.perf_counter()-start:.2f}s',flush=True)
        trials.append(dict(pair=tag,nt=nt,panels=panels,turns=args.turns,psi=psi,rows=rows))
    path.write_text(json.dumps(trials,indent=1,allow_nan=False)+"\n")
    print("DONE",len(trials),"paths",len(args.js),"candidates per path")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

