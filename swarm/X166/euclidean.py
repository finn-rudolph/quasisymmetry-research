"""Matched launches in Euclidean and flux-coordinate models. See euclidean.md."""
from __future__ import annotations
import argparse
import ctypes
import json
import subprocess
import sys
import tempfile
import time
import traceback

import trace as tr
import numpy as np
from scipy.integrate import DOP853
from scipy.optimize import brentq

import orbit
from design_input import initial,WIDER

TAU=2*np.pi
S=.50


def physical_library():
    with tempfile.TemporaryDirectory(dir=tr.HERE) as temp:
        obj=str(tr.HERE/temp/"euclidean.so")
        subprocess.run(["gcc","-O3","-fno-math-errno","-march=native","-fopenmp","-fPIC",
                        "-shared",str(tr.HERE/"euclidean.c"),"-lm","-o",obj],check=True)
        fn=ctypes.CDLL(obj).simulate
        a=np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
        fn.argtypes=[ctypes.c_int]*5+[ctypes.c_double]*4+[a]*5
        fn.restype=ctypes.c_int
        return fn


def launch(f,outer,ref,normal,run,steps):
    p=f.solve(flux=S*outer[1],prev=outer)[0]
    w=ref.w
    chi=np.pi if ref.flip else 0.
    q=np.array(run["q"])
    m=ref.m
    k=ref.k*ref.P
    count=run["nline"]
    shift=run["shift"]
    delta=4*np.pi/(abs(w)*np.sqrt(ref.depth*ref.B00/normal))/steps
    harmonic=np.arange(1,f.order+1)
    rows=[]
    for j in range(count):
        u=TAU*(j+shift)/(ref.P*count)
        angle=chi-w*u
        R=p[0]+np.cos(harmonic*angle)@p[1:f.order+1]
        Z=np.sin(harmonic*angle)@p[f.order+1:-1]
        for z in q:
            height=ref.lo+ref.depth*z
            y=ref.B00*(1.+height)/normal
            def root(t):
                return np.real(np.exp(1j*m*t)@ref.c@np.exp(1j*k*(u+t/w)))-height
            t=brentq(root,-np.pi,0.,xtol=1.e-14)
            rows.append([R,Z,u+t/w,y,delta,w])
    return np.ascontiguousarray(rows)


class Section:
    def __init__(self,f,outer,nr):
        self.n=f.order
        self.m=np.arange(1,f.order+1)
        self.origin=np.sqrt(S)
        self.length=.045
        x=np.cos(np.linspace(0,np.pi,nr))
        data=[f.solve(flux=outer[1]*(self.origin+self.length*t)**2,prev=outer)[0] for t in x]
        self.co=np.linalg.solve(np.vander(x,nr,increasing=True),data)
        self.k=np.arange(nr)
        self.dco=self.co[1:]*self.k[1:,None]

    def map(self,angle,x):
        p=x[:,None]**self.k@self.co
        px=x[:,None]**self.k[:-1]@self.dco
        c=np.cos(np.outer(angle,self.m))
        s=np.sin(np.outer(angle,self.m))
        r=slice(1,self.n+1)
        z=slice(self.n+1,-1)
        dot=lambda a,b:(a*b).sum(axis=1)
        return (p[:,0]+dot(c,p[:,r]),dot(s,p[:,z]),
                -dot(s*self.m,p[:,r]),dot(c*self.m,p[:,z]),
                px[:,0]+dot(c,px[:,r]),dot(s,px[:,z]),p[:,-1])

    def inverse(self,R,Z):
        grid=TAU*np.arange(256)/256
        r0,z0,*_=self.map(grid,np.zeros(len(grid)))
        dist=(R[:,None]-r0)**2+(Z[:,None]-z0)**2
        t=grid[np.argmin(dist,axis=1)]
        x=np.zeros_like(t)
        for _ in range(9):
            r,z,rt,zt,rx,zx,w=self.map(t,x)
            a=R-r
            b=Z-z
            if np.max(np.hypot(a,b))<5.e-14:
                break
            det=rt*zx-zt*rx
            t+=(zx*a-rx*b)/det
            x+=(rt*b-zt*a)/det
        if not np.all(abs(x)<1.) or np.max(np.hypot(a,b))>1.e-12:
            raise ValueError("Mirror outside interpolation or unresolved inverse")
        return (x*self.length+self.origin)**2,t,w


def rms(x):
    return np.sqrt(np.mean(x*x))


def test(f,outer,ref,normal,eta,solver,physical,a):
    grid=orbit.GRIDS[a.grid]
    data=orbit.radial_data(f,outer,ref,grid,normal)
    model=orbit.Spline(solver,grid,ref,normal,data)
    run,tips=model.track(eta,a.turns,nline=a.labels,npitch=a.pitches,shift=.319,events=True)
    steps=a.qa if f.nfp==2 else a.qh
    init=launch(f,outer,ref,normal,run,steps)
    section=Section(f,outer,a.rings)
    source=np.ascontiguousarray(np.vstack([f.src.T,f.weight]))
    rk=np.ascontiguousarray(np.vstack([DOP853.A,DOP853.B]))
    if rk.shape!=(13,12):
        raise ValueError("Unexpected tableau")
    n=len(init)
    out=np.empty((n,2*a.turns,8))
    check=np.empty((n,8))
    kappa=eta*normal*outer[1]/f.G
    before=time.perf_counter()
    fail=physical(len(f.weight),n,a.turns,4*steps*a.turns,a.line_steps,
                  f.G,normal,kappa,TAU/f.nfp,source,rk,init,out,check)
    dt=time.perf_counter()-before
    if fail or not np.all(np.isfinite(out)) or not np.all(np.isfinite(check)):
        print("error codes",check[:,7])
        raise ValueError("Direct trajectory check failed")
    y=out.reshape(-1,8)
    s,angle,iota=section.inverse(y[:,3],y[:,4])
    check2=y[:,6]!=0
    other,_,_=section.inverse(y[check2,6],y[check2,7])
    section_gap=np.max(abs(s[check2]-other))
    theta=angle+(iota-f.helicity)*(y[:,1]-y[:,2])-(np.pi if ref.flip else 0.)
    t=tips.reshape(-1,5)
    sdiff=s-t[:,1]
    tdiff=np.angle(np.exp(1j*(theta-t[:,4])))
    err=abs(y[:,1]-t[:,3]/f.nfp)
    direct=s.reshape(n,-1)-S
    approx=tips[:,:,1]-S
    result=dict(count=n,steps=steps,seconds=dt,field_sources=len(f.weight),
                checks=np.max(check[:,:7],axis=0).tolist(),total_steps=int(check[:,6].sum()),
                kappa=kappa,q=run["q"],median_time_diff=float(np.median(abs(y[:,0]-t[:,0]))),
                angle=max(abs(tdiff)),phi=max(err),time=max(abs(y[:,0]-t[:,0])),
                section_gap=section_gap,max_shift_error=max(abs(sdiff)),
                rel=rms(sdiff)/rms(direct),flux_rms=rms(approx),direct_rms=rms(direct),
                flux_max=rms(np.max(abs(approx),axis=1)),direct_max=rms(np.max(abs(direct),axis=1)),
                signed_direct=direct.tolist(),signed_flux=approx.tolist())
    print("direct",result["direct_rms"],"relative signed difference",result["rel"],
          "max difference",result["max_shift_error"],"adjacent",section_gap,"time",dt,
          "checks",result["checks"],flush=True)
    return result


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--turns",type=int,default=2)
    p.add_argument("--grid",default="fine",choices=orbit.GRIDS)
    p.add_argument("--labels",type=int,default=2)
    p.add_argument("--pitches",type=int,default=2)
    p.add_argument("--keys",nargs="+",default=["QA0","QH0"])
    p.add_argument("--names",nargs="+",default=["joint"])
    p.add_argument("--qa",type=int,default=288)
    p.add_argument("--qh",type=int,default=144)
    p.add_argument("--line-steps",type=int,default=48)
    p.add_argument("--rings",type=int,default=5)
    p.add_argument("--out",default="euclidean_pilot.json")
    a=p.parse_args()
    path=tr.HERE/a.out
    if path.parent!=tr.HERE or path.suffix!=".json":
        raise ValueError("Lane JSON only")
    print("parameters",vars(a),flush=True)
    lib=tr.library()
    physical=physical_library()
    solver=orbit.library(orbit.GRIDS[a.grid].nr)
    cases=[]
    for key in a.keys:
        field,bound=initial(key,lib,True)
        ref=orbit.sample(field,bound)
        normal=ref.B00
        eta=.04*abs(ref.w)/np.sqrt(ref.depth)
        rows=[]
        for tag in a.names:
            before=time.perf_counter()
            f,outer,central=orbit.proposal(key,tag,field,bound,"all_restored")
            print("field",key,tag,flush=True)
            result=test(f,outer,central,normal,eta,solver,physical,a)
            rows.append(dict(score=tag,**result))
            print("total",time.perf_counter()-before,flush=True)
        cases.append(dict(key=key,params=vars(a),normal=normal,eta=eta,rows=rows))
    path.write_text(json.dumps(cases,indent=1,allow_nan=False)+"\n")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
