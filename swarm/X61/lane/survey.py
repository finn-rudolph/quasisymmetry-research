"""Deterministic campaigns. Pass mode, shard, shards; writes one JSONL per shard."""
import argparse
import json
import os
import warnings
from pathlib import Path

import numpy as np
from shooting import Shoot, b_seed, circle_seed

def report(fp,kind,idx,s,v,r,keep=False,tag=None):
    met=s.metrics(v,nout=12,refine=6)
    row=dict(kind=kind,idx=idx,tag=tag,nfev=r.nfev,cost=float(np.linalg.norm(r.fun)),
             steps=s.steps,M=s.M,**met)
    if keep:row['v']=v.tolist();row['ss']=s.ss.tolist()
    fp.write(json.dumps(row)+'\n');fp.flush()
    return met

def polish(s,v,fix):
    v,r=s.solve(v,freeze=fix,maxeval=100)
    if np.linalg.norm(r.fun)<1e-6:
        s.steps=64
        v,r=s.solve(v,freeze=fix,maxeval=30)
    return v,r

def a_series(i,fp):
    vs=[.12,.22,.38,.65,1.,1.5]
    gaps=[.07,.15,.3,.6,1.2]
    v0,gap=vs[i//len(gaps)],gaps[i%len(gaps)]
    seed=circle_seed(v0,v0+gap,10)
    s=Shoot('A',seed)
    # Two directions on the exact branch, fixing initial y and half-period.
    for j,seq in enumerate(([1,.85,.65,.4,.2,0,-.25,-.6,-1,-1.6],
                             [1.25,1.5,2,2.75,3.75,5,7])):
        v=s.z0.copy()
        prev=1.
        for ratio in seq:
            s.steps=32
            v[2]=s.z0[2]*ratio
            vv,r=polish(s,v,[0,1,2])
            met=report(fp,'A-continue',i,s,vv,r,True,[v0,gap,j,ratio])
            if met.get('scaled_gap',1e20)>3e-6 or np.linalg.norm(r.fun)>1e-7:
                # Retry with smaller continuation increments.
                good=True
                for sub in np.linspace(prev,ratio,6)[1:]:
                    v[2]=s.z0[2]*sub
                    s.steps=48
                    v,r=polish(s,v,[0,1,2])
                    if np.linalg.norm(r.fun)>2e-7:good=False;break
                met=report(fp,'A-retry',i,s,v,r,True,[v0,gap,j,ratio,sub])
                if not good:break
            else:v=vv
            prev=ratio

def b_random(i,fp):
    rng=np.random.default_rng(81000+i);M=12
    amp=rng.uniform(.12,.85);uc=np.exp(amp)*rng.uniform(.30,1.8)
    width=uc*amp*rng.uniform(.50,1.70)
    extra=rng.uniform(-.23,.23,3) if i%3 else (0,0,0)
    try: seed=b_seed(M,uc,amp,width,extra)
    except ValueError:return
    s=Shoot('B',seed,steps=28)
    v=s.z0.copy()
    if i%7==2:v[2:5]*=.25
    fix=[0,1] if i%4!=1 else [0,3] # alternate branch parameters
    v,r=polish(s,v,fix)
    met=report(fp,'B-oval',i,s,v,r,True,[uc,amp,width,list(extra),fix])
    if met.get('scaled_gap',1e20)<5e-6 and fix==[0,1]:
        t=v[1]
        for step in [.05,.12,.25,.45]:
            v[1]=t+step*(1 if i%2 else -1)
            v,r=polish(s,v,fix)
            met=report(fp,'B-continue',i,s,v,r,True,[step,t])
            if met.get('scaled_gap',1e20)>5e-6:break

def a_random(i,fp):
    rng=np.random.default_rng(52000+i)
    y=rng.uniform(.12,1.4);delta=np.exp(rng.uniform(-2.4,.15)); M=10
    seed=circle_seed(y,y+delta,M)
    z,par,h=seed
    typ=i%3
    t=np.arange(M)/M
    if typ==0:
        # Helical segment with a nonperiodic m, then allow the return solver to bend it.
        y*=rng.choice([-1,1])
        z[:]=[1,0,0,y,(2*y*y+.25)*y,0]
        z[:,1]=2*y*h*t
        par[:]=[0,0,0,0]
        z[0,4]+=rng.normal()*abs(y)*.11
    elif typ==1:
        # Trigonometric shooting polygon independent of a known solution.
        z[:,0]=np.exp(rng.uniform(-.8,.8)*(1-np.cos(np.pi*t)))
        z[:,1]=rng.uniform(-3,3)*np.sin(np.pi*t)
        z[:,2]=rng.uniform(-1.2,1.2)*np.sin(np.pi*t)
        z[:,3]=y*np.cos(np.pi*t)+rng.uniform(-.4,.4)*np.sin(np.pi*t)**2
        z[:,4]=rng.uniform(-.5,1.5)+rng.uniform(-.9,.9)*np.cos(np.pi*t)
        z[:,5]=rng.uniform(-1.5,1.5)*np.sin(np.pi*t)
        par[[0,2,3]]=rng.uniform(-1,1,3)
    else:
        z[:,2:]+=rng.normal(size=(M,4))*np.sin(np.pi*t[:,None])*.18*np.maximum(np.ptp(z[:,2:],axis=0),.18)
        par[[0,2,3]]*=rng.uniform(-1.5,2.5,3)
    s=Shoot('A',(z,par,h),steps=28)
    fix=[0,1,2] if typ!=0 else [0,1,3]
    v,r=polish(s,s.z0,fix)
    report(fp,'A-random',i,s,v,r,True,[typ,y,delta,fix])

def full(i,fp,case):
    rng=np.random.default_rng((48000 if case=='A' else 49000)+i)
    if case=='A':
        y=rng.uniform(.15,1.3);delta=np.exp(rng.uniform(-2.25,.25))
        seed=circle_seed(y,y+delta,12)
    else:
        amp=rng.uniform(.18,.68);uc=np.exp(amp)*rng.uniform(.4,1.5)
        try:seed=b_seed(12,uc,amp,uc*amp*rng.uniform(.67,1.5),rng.uniform(-.12,.12,3))
        except ValueError:return
    s=Shoot(case,seed,steps=32)
    v=s.z0.copy()
    if case=='A' and i%3:v[2]*=rng.uniform(-.3,2.7)
    if i%4!=2:
        v,r=polish(s,v,[0,1,2] if case=='A' else [0,1])
        if max(abs(r.fun))>.1:v=s.z0.copy()
    if case=='A':
        bounds={0:(.12,1.55),1:(np.log(.4),np.log(16))}
    else:bounds={0:(.16,.985),1:(np.log(.22),np.log(18))}
    if not (np.exp(bounds[1][0])<np.exp(v[1])<np.exp(bounds[1][1]) and bounds[0][0]<v[0]<bounds[0][1]):return
    fix=([0] if i%3==0 else ([1] if i%3==1 else []))
    for weight in [.015,.12,1.]:
        s.steps=32;s.weight=weight
        v,r=s.solve(v,freeze=fix,bounds=bounds,maxeval=100)
        report(fp,case+'-full',i,s,v,r,True,[weight,fix])

if __name__=='__main__':
    warnings.filterwarnings('ignore',category=RuntimeWarning)
    ap=argparse.ArgumentParser()
    ap.add_argument('mode',choices=['ac','br','ar','fa','fb'])
    ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    ap.add_argument('--count',type=int)
    args=ap.parse_args()
    n=args.count or dict(ac=30,br=160,ar=150,fa=72,fb=72)[args.mode]
    Path('runs').mkdir(exist_ok=True)
    with open(f'runs/{args.mode}_{args.shard}.jsonl','w') as fp:
        for i in range(args.shard,n,args.shards):
            try:
                if args.mode=='ac':a_series(i,fp)
                elif args.mode=='br':b_random(i,fp)
                elif args.mode=='ar':a_random(i,fp)
                else:full(i,fp,'A' if args.mode=='fa' else 'B')
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as e:
                fp.write(json.dumps(dict(kind='error',idx=i,error=str(e)))+'\n');fp.flush()
