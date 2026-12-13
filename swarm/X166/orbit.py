"""Flux-coordinate guiding-center test, with radial width. Read orbit.md.
This model requires a smooth chart reconstructed by interpolation of fitted
vacuum data. It cannot diagnose loss to a wall or formation of islands.
"""
from __future__ import annotations

import argparse
import ctypes
import json
import functools
import subprocess
import sys
import tempfile
import time
import traceback
from dataclasses import dataclass

import trace as tr
import numpy as np
from numpy.polynomial import polynomial as poly

import bounce
from design_input import WIDER,initial,modify
from precession import SIZES,Surface,library as angle_library
from audit import load

S0=.5
LO=.15
HI=1.
PI=np.pi
TAU=2*PI
load_angle=functools.lru_cache(maxsize=1)(angle_library)


@dataclass
class Grid:
    nr:int
    nt:int
    nu:int
    dtQA:int
    dtQH:int
    nline:int
    npitch:int
    shift:float


GRIDS={"pilot":Grid(6,48,224,448,192,8,9,.25),
       "base":Grid(7,56,240,576,224,12,17,.25),
       "fine":Grid(9,80,360,864,336,20,25,.421),
       "check":Grid(10,96,448,1152,448,24,33,.143)}


def library(nr):
    with tempfile.TemporaryDirectory(dir=tr.HERE) as temp:
        obj=str(tr.HERE/temp/"orbit.so")
        subprocess.run(["gcc","-O3","-fno-math-errno","-march=native","-fopenmp","-fPIC",
                        "-shared",f"-DNR={nr}",str(tr.HERE/"orbit.c"),"-lm","-o",obj],check=True)
        lib=ctypes.CDLL(obj)
        typ=np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
        common=[ctypes.c_int]*3+[typ]*4
        lib.values.argtypes=common+[ctypes.c_int,typ,typ]
        lib.track.argtypes=common+[ctypes.c_int]*3+[typ]*3
        lib.values.restype=lib.track.restype=ctypes.c_int
        return lib


def sample(field,outer):
    ring=field.solve(flux=S0*outer[1],prev=outer)
    return Surface(field,ring,outer[1],SIZES["base"])


def angular_filter(k,n):
    t=TAU*k/n
    return (66.+52*np.cos(t)+2*np.cos(2*t))/120.


def radial_data(field,outer,surf,grid,normal):
    # Polynomial in an affine coordinate of sqrt(s), using cosine nodes.
    nr=grid.nr
    x=np.cos(np.arange(nr)*PI/(nr-1))
    origin=.5*(np.sqrt(HI)+np.sqrt(LO))
    length=.5*(np.sqrt(HI)-np.sqrt(LO))
    radii=(origin+length*x)**2
    values=[]
    w=[]
    for j,s in enumerate(radii):
        ring=field.solve(flux=s*outer[1],prev=outer) if j else outer
        obs=Surface(field,ring,outer[1],SIZES["base"])
        if obs.flip!=surf.flip:
            raise ValueError("Inconsistent phase convention")
        c=obs.c.copy()
        c[tr.POL,c.shape[1]//2]=1.
        values.append(c*(obs.B00/normal))
        w.append(obs.w)
    # Power coefficients in ascending radial degree.
    coeff=np.linalg.solve(np.vander(x,nr,increasing=True),np.array(values).reshape(nr,-1))
    co=coeff.reshape((nr,)+surf.c.shape)
    omega=np.ascontiguousarray(poly.polyfit(x,w,nr-1))
    F=poly.polyint(poly.polymul(omega,[2*origin*length,2*length**2]))
    F=np.pad(F,(0,nr+2-len(F)))
    params=np.array([LO,HI,origin,1./length,0.])
    return co,omega,np.ascontiguousarray(F),params


class Spline:
    def __init__(self,lib,grid,surf,normal,data,project=False,off_factor=1.):
        self.lib,self.grid,self.surf,self.normal=lib,grid,surf,normal
        co,self.w,self.F,params=data
        self.mean=co[:,:,surf.c.shape[1]//2]
        self.params=params.copy()
        nr,nt,nu=grid.nr,grid.nt,grid.nu
        self.nt,self.nu=nt,nu
        m,k=surf.m,surf.k
        if nt<=2*m.max() or nu<=2*k.max():
            raise ValueError("Alias in field spectrum")
        spec=co.copy()
        spec[:,:,k!=0]*=off_factor
        if project:
            spec[:,:,k!=0]=0.
        spec/=angular_filter(m,nt)[:,None]*angular_filter(k,nu)
        terms=np.array([bounce.angular(v,m,k,(nt,nu)) for v in spec])
        self.table=np.ascontiguousarray(np.pad(terms.transpose(1,2,0),
                                       ((2,3),(2,3),(0,0)),mode="wrap"))
        self.args=(nt,nu,surf.P,self.params,self.table,self.w,self.F)
        self.project=project

    def values(self,s,t,u):
        x=np.ascontiguousarray(np.column_stack(np.broadcast_arrays(s,t,u)))
        y=np.empty((len(x),6))
        errors=self.lib.values(*self.args,len(x),x,y)
        if errors or not np.all(np.isfinite(y)):
            raise ValueError("Unresolved field interpolation")
        return y

    def check(self,ref):
        # Check the central surface and off-node radii from independently
        # computed tori in the same source field. Test the K derivative
        # separately as its small error drives the secular flux change.
        shape=(97,331)
        t,u=np.meshgrid(TAU*(np.arange(shape[0])+.31)/shape[0],
                        TAU*(np.arange(shape[1])+.67)/shape[1],indexing="ij")
        test=self.values(ref.s,t.ravel(),u.ravel())
        P,w,m,k,c,band=ref.spec
        c=c.copy()
        c[len(m)//2,len(k)//2]=1.
        if self.project:
            c[:,k!=0]=0.
        bp=ref.bp.copy()
        if self.project:
            bp[:,k!=0]=0.
        phase=np.exp(1j*TAU*(.31*m[:,None]/shape[0]+.67*k/shape[1]))
        factor=ref.B00/self.normal
        def val(y):
            return bounce.angular(phase*y,m,k,shape).ravel()*factor
        exact=np.column_stack([val(c),val(1j*m[:,None]*c),val(1j*P*k*c),val(bp)])
        err=np.sqrt(np.mean((test[:,:4]-exact)**2,axis=0))
        ratio=err/np.maximum(1.e-16,np.sqrt(np.mean(exact**2,axis=0)))
        return dict(s=ref.s,rms=err.tolist(),rel=ratio.tolist(),w_error=abs(test[0,4]-w))


    def track(self,eta,turns,nline=None,npitch=None,shift=None,steps=None,check_local=False,
              events=False,launch=S0):
        g=self.grid
        f=self.surf
        self.params[4]=eta
        nline=nline or g.nline
        npitch=npitch or g.npitch
        shift=g.shift if shift is None else shift
        if not LO<launch<HI or (check_local and launch!=S0):
            raise ValueError("Need interior launch and central surface for local check")
        start=self.values(launch,np.array([0.,PI]),np.zeros(2))
        w=float(start[0,4])
        if launch==S0:
            projected=(1.+np.array([f.lo,f.lo+f.depth]))*(f.B00/self.normal)
        else:
            x=(np.sqrt(launch)-self.params[2])*self.params[3]
            projected=(x**np.arange(self.grid.nr)@self.mean)@np.cos(np.outer(f.m,[0.,PI]))
        depth=np.diff(projected).item()
        if depth<=0. or w==0.:
            raise ValueError("Lost well or transform gap")
        steps=steps or (g.dtQA if f.P==2 else g.dtQH)
        T0=4*PI/(abs(w)*np.sqrt(depth))
        h=T0/steps
        q=WIDER[0]+(WIDER[1]-WIDER[0])*(np.arange(npitch)+.5)/npitch
        label=TAU*(np.arange(nline)+shift)/nline
        u,z=np.meshgrid(label,q,indexing="ij")
        y=projected[0]+depth*z
        n=u.size
        init=np.column_stack([np.full(n,launch),u.ravel(),y.ravel(),np.full(n,h),np.full(n,w)])
        count=2*turns
        tips=np.empty((n,count,5))
        checks=np.empty((n,8))
        before=time.perf_counter()
        errors=self.lib.track(*self.args,count,int(4*steps*turns),n,init,tips,checks)
        sec=time.perf_counter()-before
        if errors:
            print("failed orbit codes",np.unique(checks[:,-1],return_counts=True),flush=True)
            raise ValueError("Orbit left model domain or mirror events unresolved")
        if not np.all(np.isfinite(tips)) or not np.all(np.isfinite(checks)):
            raise ValueError("Nonfinite orbit")
        if np.any(tips[:,:,4]*(-1.)**np.arange(count)<=0.) or max(checks[:,4])>=PI:
            raise ValueError("Well transition, expected opposite signs at alternating tips")
        ds=tips[:,:,1]-launch
        dp=tips[:,:,2]
        ans=dict(count=n,nline=nline,npitch=npitch,shift=shift,steps=steps,turns=turns,
                 eta=eta,step=h,w=w,start_s=launch,seconds=sec,all_steps=int(sum(checks[:,6])),
                 energy=max(checks[:,0]),momentum=max(checks[:,1]),smin=min(checks[:,2]),
                 smax=max(checks[:,3]),max_angle=max(checks[:,4]),tip_error=max(checks[:,5]),
                 first_period=np.mean(tips[:,1,0]),q=q.tolist())
        rms=lambda x:np.sqrt(np.mean(x*x))
        # Compare after exactly one full bounce for tiny orbit width.
        if check_local:
            labels=(label-TAU*np.floor(label/TAU+.5))/f.P
            J,T,A,Z=f.measure(load_angle(),q,labels)
            model=(A/T).ravel()
            first=ds[:,1]/(eta*tips[:,1,0])
            via_p=-dp[:,1]/(w*eta*tips[:,1,0])
            ans.update(local_rms=rms(model),first_drift=rms(first),
                       local_diff=rms(first-model)/rms(model),
                       local_p_diff=rms(via_p-model)/rms(model))
        ans["results"]=[]
        for k in sorted(set([t for t in [1,4,8,16,32,64,turns] if t<=turns])):
            sl=slice(0,2*k)
            dis=np.max(abs(ds[:,sl]),axis=1)
            pdis=np.max(abs(dp[:,sl]),axis=1)/abs(w)
            middle=(z.ravel()>=bounce.BAND[0])&(z.ravel()<=bounce.BAND[1])
            err=np.max(abs(ds[:,sl]+dp[:,sl]/w))
            a=dict(k=k,tip=rms(dis),middle=rms(dis[middle]),by_p=rms(pdis),
                   all_tip=rms(ds[:,sl]),all_tip_middle=rms(ds[middle,sl]),
                   all_by_q=np.sqrt(np.mean(ds[:,sl].reshape(nline,npitch,-1)**2,axis=(0,2))).tolist(),
                   p_diff=err,maximum=max(dis),p90=np.quantile(dis,.9),
                   final=rms(ds[:,2*k-1]),outward=rms(np.maximum(0.,np.max(ds[:,sl],axis=1))),
                   by_q=np.sqrt(np.mean(dis.reshape(nline,-1)**2,axis=0)).tolist())
            ans["results"].append(a)
        print("orbit",turns,n,steps,"eta",eta,"s",ans["smin"],ans["smax"],
              "tip",ans["results"][-1]["tip"],"energy",ans["energy"],"err_p",ans["tip_error"],
              "seconds",sec,flush=True)
        if check_local:
            print("one bounce relative drift change",ans["local_diff"],ans["local_p_diff"])
        return (ans,tips) if events else ans



def evaluate(field,bound,ref,grid,lib,args,scales,tag):
    normal,eta=scales
    start=time.perf_counter()
    data=radial_data(field,bound,ref,grid,normal)
    model=Spline(lib,grid,ref,normal,data)
    tests=[model.check(ref)]
    if args.checks:
        for s in [.29,.72]:
            loc=field.solve(flux=s*bound[1],prev=bound)
            extra=Surface(field,loc,bound[1],SIZES["base"])
            tests.append(model.check(extra))
    print("spline",tag,"max rms error",np.max([v["rms"] for v in tests],axis=0),
          "max rel",np.max([v["rel"] for v in tests],axis=0),
          "setup",time.perf_counter()-start,flush=True)
    d=dict(score=tag,checks=tests,B00=ref.B00,E=ref.q["E"],range=ref.depth,tracks=[])
    if args.checks:
        symmetric=Spline(lib,grid,ref,normal,data,True)
        d["symmetric"]=symmetric.track(eta,args.turns,nline=1,npitch=9,steps=args.steps)
        d["local"]=[model.track(eta*e,1,nline=6,npitch=13,check_local=True,
                                 steps=args.steps) for e in [1.,.125,.015625,.001953125]]
    for val in args.factors:
        trial=model.track(eta*val,args.turns,nline=args.lines,npitch=args.pitches,
                          shift=args.shift,steps=args.steps)
        trial["factor"]=val
        d["tracks"].append(trial)
    d["elapsed"]=time.perf_counter()-start
    print(tag,"total",d["elapsed"],flush=True)
    return d


def proposal(key,tag,field,bound,src):
    case=next(v for v in load(src) if v["key"]==key)
    if abs(case["edge"]/bound[1]-1.)>1.e-8 or case["source_hash"]!=field.digest:
        raise ValueError("Wrong candidate set")
    row=next(r for r in case["rows"] if r["score"]==tag and r["budget"]==2.)
    f=modify(field,np.array(row["source"])[:,None],np.ones(1))
    outer=f.solve(flux=bound[1],prev=bound)
    return f,outer,sample(f,outer)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--grid",choices=GRIDS,default="pilot")
    p.add_argument("--turns",type=int,default=8)
    p.add_argument("--names",nargs="+",default=["origin"])
    p.add_argument("--keys",nargs="+",default=["QA0","QH0"])
    p.add_argument("--file",default="restored_steps")
    p.add_argument("--tip-file",default="tip_restored")
    p.add_argument("--range-file",default="range_restored")
    p.add_argument("--checks",action="store_true")
    p.add_argument("--fine",action="store_true")
    p.add_argument("--out",default="orbit_pilot.json")
    p.add_argument("--lines",type=int)
    p.add_argument("--pitches",type=int)
    p.add_argument("--shift",type=float)
    p.add_argument("--steps",type=int)
    p.add_argument("--factors",nargs="+",type=float,default=[1.])
    args=p.parse_args()
    path=tr.HERE/args.out
    if path.parent!=tr.HERE or path.suffix!=".json":
        raise ValueError("Lane JSON only")
    data=[]
    grid=GRIDS[args.grid]
    lib,solver=tr.library(),library(grid.nr)
    print("grid",grid,"turns",args.turns,"steps file",args.file,"fine tori",args.fine,flush=True)
    for key in args.keys:
        field,bound=initial(key,lib,args.fine)
        ref=sample(field,bound)
        normal=ref.B00
        eta=.04*abs(ref.w)/np.sqrt(ref.depth)
        print(key,"reference B",normal,"eta",eta,"edge",bound[1],flush=True)
        obs=[]
        for tag in args.names:
            if tag=="origin":
                f,outer,central=field,bound,ref
            else:
                src=args.tip_file if tag in ["tip","tipcap"] else args.file
                if tag=="range":
                    src=args.range_file
                f,outer,central=proposal(key,tag,field,bound,src)
            print("field",key,tag,flush=True)
            result=evaluate(f,outer,central,grid,solver,args,(normal,eta),tag)
            obs.append(result)
        data.append(dict(key=key,grid=vars(grid),mesh=args.grid,normal=normal,G=field.G,
                         eta=eta,turns=args.turns,fine=args.fine,edge=bound[1],rows=obs,
                         steps=args.file,tip_file=args.tip_file,range_file=args.range_file))
    path.write_text(json.dumps(data,indent=1,allow_nan=False)+"\n")
    print("DONE",len(data),"cases",sum(len(item["rows"]) for item in data),"fields")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

