"""Compare reversal-pitch response and resolved drift angles.

Use the local magnetic, zero-orbit-width model of precession.md. All tests
refer to a fixed flux scale in each vacuum field, with P-period symmetry.
"""
from __future__ import annotations

import argparse
import ctypes
import json
import subprocess
import sys
import tempfile
import time
import traceback
from dataclasses import dataclass

import trace as tr
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre,ellipe,ellipk

import bounce as b
from design_input import initial,modify,TRAIN,HOLD,WIDER
from redesign_eval import verify_band
from audit import load

PI=np.pi
FACTOR=8*np.log(2.)/PI
QZERO=brentq(lambda x:2*ellipe(x)-ellipk(x),0.,.999999)


@dataclass
class Grid:
    nu: int
    ng: int
    nb: int
    nscan: int
    depth: int
    nq: int
    shift: float
    ref: int

SIZES={
    "small":Grid(192,2048,448,24,18,6,.27,48),
    "base":Grid(192,3072,640,40,21,8,.25,96),
    "fine":Grid(320,4096,896,64,24,12,.413,192),
    "check":Grid(640,4096,1024,80,26,14,.157,256),
}


def library():
    with tempfile.TemporaryDirectory(dir=tr.HERE) as temp:
        obj=str(tr.HERE/temp/"precession.so")
        subprocess.run(["gcc","-O3","-march=native","-fopenmp","-fPIC","-shared",
                        "-fno-math-errno",str(tr.HERE/"precession.c"),"-lm","-o",obj],check=True)
        fn=ctypes.CDLL(obj).two_drives
        typ=np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
        fn.argtypes=[ctypes.c_int]*4+[typ]*7
        fn.restype=ctypes.c_int
        return fn


class Surface:
    def __init__(self,field,ring,edge,grid):
        q=field.analyze(*ring,strengths=True,projections=True)
        spec,stats=verify_band(field,q,True)
        if spec is None:
            raise ValueError("Precession test requires the extended band")
        P,w,m,k,c,levels=spec
        if grid.nu<=2*max(k):
            raise ValueError("Angular Nyquist limit")
        self.s=ring[1]/edge
        self.spec=spec
        self.P,self.w,self.m,self.k,self.c=P,w,m,k,c
        self.q=q
        self.stats=stats
        self.B00=q["B00"]
        self.grid=grid
        self.edge=edge
        self.lo=stats["minimum"]
        self.depth=stats["maximum"]-self.lo
        H=field.helicity//P
        K=len(k)//2
        nn=np.arange(-tr.TOR,tr.TOR+1)
        self.flip=q["strengths"][tr.POL+1,tr.TOR+H]>0.
        proj=q["projection"]
        self.shear=edge*proj["shear"]
        # d b / d s evaluated at fixed Boozer angles, divided by B00.
        bp=np.zeros_like(c)
        bp[np.arange(len(m))[:,None],K+H*m[:,None]-nn]=proj["Bp"]*edge
        if self.flip:
            bp*=((-1.)**m)[:,None]
        self.bp=bp
        self.c0=c[:,K]
        self.b0p=bp[:,K]
        phi=2*PI*np.arange(384)/384
        self.inv2_0=np.mean((1.+np.cos(np.outer(phi,m))@self.c0)**(-2))
        self.inv2=proj["scale"]**2*self.B00**2
        self.labels=((np.arange(grid.nu)+grid.shift)/grid.nu)
        self.u=2*PI*(self.labels-np.floor(self.labels+.5))/P
        angle=(np.arange(grid.nb)+.5)*PI/grid.nb
        self.ct,self.st=np.cos(angle),np.sin(angle)
        self.samples=None

    def projected(self,z,drive=False):
        # All strengths divided by the same B00, including the derivatives.
        y=self.lo+z*self.depth
        m=self.m
        t0=brentq(lambda t:np.cos(m*t)@self.c0-y,0.,PI,xtol=1.e-15,rtol=1.e-15)
        t=t0*self.ct
        mt=np.outer(t,m)
        cos=np.cos(mt)
        v=cos@self.c0
        r2=(y-v)/(1.+y)
        if np.any(r2<=0):
            raise ValueError("Projection endpoint resolution")
        wt=(PI*t0/self.grid.nb)*self.st/((1.+v)*np.sqrt(r2))
        p=.5*wt*(1.+r2)/(1.+v)
        T=wt.sum()
        J=wt@r2
        Z=-p@(cos@self.b0p)-self.shear*J/self.w
        M=T*self.depth/(4*PI*self.inv2_0*(1.+y)**2)
        if not drive:
            return Z,T,M
        # Real strength, projected well even, positive k suffices.
        freq=self.P*self.k[self.k>0]
        kt=np.outer(t,freq/self.w)
        W=(cos.T*p)@np.cos(kt)-(np.sin(mt).T*p)@np.sin(kt)
        W*=freq/self.w
        return Z,T,M,W

    def reversal(self,verbose=False):
        scan=np.linspace(*WIDER,41)
        zs=np.array([self.projected(x)[0] for x in scan])
        i=np.flatnonzero(zs[1:]*zs[:-1]<=0.)
        if verbose:
            print("scan range",zs.min(),zs.max(),"sign changes",len(i))
        if len(i)!=1:
            raise ValueError("Test implemented for one simple precession crossing")
        a=int(i[0])
        z0=brentq(lambda z:self.projected(z)[0],scan[a],scan[a+1],xtol=1.e-14)
        Z0,T,M,W=self.projected(z0,True)
        def derivative(h):
            f=lambda x:self.projected(x)[0]
            return (8*(f(z0+h)-f(z0-h))+f(z0-2*h)-f(z0+2*h))/(12*h)
        dz,dz2=derivative(.0004),derivative(.0002)
        if min(abs(dz),abs(dz2))<=0. or abs(dz/dz2-1.)>2.e-5:
            raise ValueError("Unresolved slope at projected zero")
        scale=FACTOR*M/abs(dz2)
        # Linear operator on k>0 complex-amplitude pairs. The input c is
        # real here, so this contributes -2 times the imaginary part.
        freq=self.P*self.k[self.k>0]
        coeff=(W*self.c[:,self.k>0]).sum(axis=0)
        def at(labels):
            return -2*np.sin(np.outer(labels,freq))@coeff
        Am=at(self.u)
        u=2*PI*np.arange(8192)/(self.P*8192)
        val=scale*np.mean(abs(at(u)))
        err=scale*np.mean(abs(at(u[::2])))
        stats=dict(root=z0,slope=dz2,diff_slope=abs(dz/dz2-1.),T=T,M=M,
                   coeff=scale,estimate=val,angle_err=abs(err/val-1.),
                   residual=abs(Z0/dz2),angular_grid_estimate=scale*np.mean(abs(Am)))
        return stats,W,Am

    def samples_at(self,labels=None):
        # A nonuniform grid is used for the fixed-alpha finite differences.
        g=self.grid
        P,w,m,k,c,levels=self.spec
        t=np.linspace(-PI,PI,g.ng+1)
        if labels is None:
            u=self.u
            def values(co):
                return b.along_lines((P,w,m,k,co,levels),(0,g.nu,g.ng),g.shift)[0]
        else:
            u=labels
            along=np.exp(1j*np.outer(t,m))
            phases=np.exp(1j*P/w*np.outer(t,k))
            starts=np.exp(1j*P*np.outer(u,k))
            def values(co):
                return np.ascontiguousarray((starts@((along@co)*phases).T).real)
        phi=u[:,None]+t/w
        v=values(c)
        K=values((1j*P*k)*c)
        theta=values((1j*m[:,None])*c)
        S=values(self.bp)+self.shear*phi*theta
        return v,K,np.ascontiguousarray(S)

    def measure(self,fn,z,labels=None):
        if labels is None:
            if self.samples is None:
                self.samples=self.samples_at()
            samples=self.samples
        else:
            samples=self.samples_at(labels)
        n=len(samples[0])
        if z.ndim==1:
            z=np.broadcast_to(z,(n,len(z)))
        if z.shape[0]!=n:
            raise ValueError("Need one row per line")
        y=np.ascontiguousarray(self.lo+self.depth*z)
        out=np.empty(z.shape+(4,))
        err=fn(n,self.grid.ng,y.shape[1],self.grid.nb,*samples,y,self.ct,self.st,out)
        if err or not np.all(np.isfinite(out)):
            raise ValueError(f"Bounces unresolved on {err} trajectories")
        J,T,C,Z=out.transpose(2,0,1)
        return J,T,C/self.w,Z

    def centers(self,fn):
        # Locate a precession reversal independently on each label.
        g=self.grid
        scan=np.linspace(*WIDER,g.nscan+1)
        zs=self.measure(fn,scan)[3]
        changes=zs[:,:-1]*zs[:,1:]<=0.
        if np.any(changes.sum(axis=1)!=1):
            raise ValueError(f"Reversal count on labels {np.unique(changes.sum(axis=1))}")
        ids=np.argmax(changes,axis=1)
        lo,hi=scan[ids],scan[ids+1]
        sign=np.sign(zs[np.arange(g.nu),ids])
        for i in range(33):
            mid=.5*(lo+hi)
            val=self.measure(fn,mid[:,None])[3][:,0]
            keep=val*sign>0
            lo=np.where(keep,mid,lo)
            hi=np.where(keep,hi,mid)
        x=.5*(lo+hi)
        h=np.array([-.0002,0.,.0002])
        J,T,A,Z=self.measure(fn,x[:,None]+h)
        derivative=(Z[:,2]-Z[:,0])/.0004
        if np.any(sign*derivative>=0.):
            raise ValueError("Inconsistent slope of tangential drive")
        self._res=float(np.max(abs(Z[:,1]/derivative)))
        return x,A[:,1],derivative

    def integrate(self,fn,z,weights):
        J,T,A,Z=self.measure(fn,z)
        density=self.depth*T/(4*PI*self.inv2*(1.+self.lo+self.depth*z)**2)
        mass=density*weights
        gamma=(2/PI)*np.arctan2(abs(A),abs(Z))
        # Shift the angular lift by a single field period.
        alt=(2/PI)*np.arctan2(abs(A),abs(Z+(2*PI/self.P)*self.shear*A))
        avg=lambda v:float(np.sum(v,axis=1).mean())
        return dict(P=avg(mass),D2=avg(mass*(A/T)**2),G2=avg(mass*gamma**2),
                    G1=avg(mass*gamma),alt=avg(mass*alt**2))

    def test(self,fn,verbose=False):
        ref,W,drive=self.reversal(verbose)
        x,A,dZ=self.centers(fn)
        stats=dict(s=self.s,B00=self.B00,w=self.w,shear=self.shear,**ref,
                   minroot=x.min(),maxroot=x.max(),root_err=self._res,
                   closest=min(x.min()-WIDER[0],WIDER[1]-x.max()),
                   width=np.median(abs(A/dZ)),maxwidth=np.max(abs(A/dZ)),
                   rel_driver=np.linalg.norm(A-drive)/np.linalg.norm(A),
                   rel_slope=np.max(abs(dZ/ref["slope"]-1.)))
        # Adjacent dyadic panels on both sides of each label's actual zero.
        g=self.grid
        nodes,weights=roots_legendre(g.nq)
        ab=np.r_[0.,2.**np.arange(-g.depth,1)]
        z=(ab[:-1,None]+.5*np.diff(ab)[:,None]*(1+nodes)).ravel()
        weights=(.5*np.diff(ab)[:,None]*weights).ravel()
        near=np.stack((WIDER[0]-x,WIDER[1]-x),axis=-1)
        zz=(x[:,None,None]+near[:,:,None]*z).reshape(g.nu,-1)
        ww=(abs(near)[:,:,None]*weights).reshape(g.nu,-1)
        result=self.integrate(fn,zz,ww)
        result["D"]=np.sqrt(result.pop("D2"))
        stats.update(result)
        stats.update(E=self.q["E"],strength=self.q["rmsB"]/np.sqrt(2.),
                     Jerr=self.q["Jerr"],weightErr=self.q["weightErr"],parity=self.q["parity"],
                     gap=self.stats["gap"],deriv=self.stats["deriv"],tail=self.q["tail"])
        for n in (g.ref//2,g.ref):
            q,w=roots_legendre(n)
            lo,hi=WIDER
            gauss=self.integrate(fn,.5*((hi-lo)*q+hi+lo),.5*(hi-lo)*w)
            stats[f"G2_{n}"]=gauss["G2"]
            stats[f"G1_{n}"]=gauss["G1"]
            stats["D_mismatch"]=abs(np.sqrt(gauss["D2"])/stats["D"]-1.)
        lo,hi=b.BAND
        central=self.integrate(fn,.5*((hi-lo)*q+hi+lo),.5*(hi-lo)*w)
        stats["middle"]=np.sqrt(central["D2"])
        return stats



def assertion_grid(field,ring,edge,grid,fn,ref):
    # Differentiate action itself at fixed physical turning field, fixed
    # alpha and variable w. Restore the factor 1/(B00 |w|) before differencing.
    q=np.array([.13,.31,.57,.75,.81,.86,.89])
    u=(2*np.arange(13)/13-.97)*PI/field.nfp
    J,T,A,Z=ref.measure(fn,q,u)
    y=ref.B00*(1.+ref.lo+ref.depth*q)
    errors={}
    for h in [.0004,.0001]:
        series=[]
        for sign in [-1,1]:
            loc=field.solve(flux=ring[1]+edge*sign*h,prev=ring)
            surface=Surface(field,loc,edge,grid)
            if ref.flip!=surface.flip:
                raise ValueError("Phase changed")
            labels=u*ref.w/surface.w
            z=(y/surface.B00-1.-surface.lo)/surface.depth
            val=surface.measure(fn,z,labels)[0]
            series.append(val*(ref.B00*abs(ref.w))/(surface.B00*abs(surface.w)))
        diff=(series[1]-series[0])/(2*h)
        errors[f"Z_{h}"]=np.linalg.norm(diff-Z)/np.linalg.norm(Z)
    h=2.e-6
    fd=(ref.measure(fn,q,u-h/ref.w)[0]-ref.measure(fn,q,u+h/ref.w)[0])/(2*h)
    errors["alpha"]=np.linalg.norm(fd-A)/np.linalg.norm(A)
    if errors["Z_0.0001"]>1.e-5 or errors["alpha"]>1.e-4:
        print("discrepancies",errors)
        raise ValueError("Action finite differences failed")
    return errors


def displayed(x):
    return " ".join(f"{k}={x[k]:.8g}" for k in ["s","root","minroot","maxroot","D",
                                                 "G2","estimate","width","D_mismatch"])


def measure(f,bound,edge,coords,grid,fn,fd=False):
    observations=[]
    for s in coords:
        ring=f.solve(flux=s*edge,prev=bound)
        ref=Surface(f,ring,edge,grid)
        stats=ref.test(fn)
        if fd:
            stats["fd"]=assertion_grid(f,ring,edge,grid,fn,ref)
            print("action checks",stats["fd"],flush=True)
        print(displayed(stats),flush=True)
        observations.append(stats)
    totals={k:np.mean([r[k] for r in observations]) for k in ["G2","G1","estimate","alt","P"]}
    for name in ["D","E","strength","middle"]:
        totals[name]=np.sqrt(np.mean([r[name]**2 for r in observations]))
    return dict(rings=observations,scores=totals,params=[f.axis,f.iota,bound[0][-1]])


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--grid",choices=SIZES,default="small")
    p.add_argument("--steps",default="redesign_steps_fine")
    p.add_argument("--keys",nargs="+",default=["QA0","QH0"])
    p.add_argument("--names",nargs="+",default=[])
    p.add_argument("--skip-zero",action="store_true")
    p.add_argument("--budget",type=float,nargs="+",default=[.5,2.])
    p.add_argument("--s",nargs="+",type=float,default=list(HOLD))
    p.add_argument("--fd",action="store_true")
    p.add_argument("--fine",action="store_true")
    p.add_argument("--out",default="precession.json")
    args=p.parse_args()
    path=tr.HERE/args.out
    if path.parent!=tr.HERE or path.suffix!=".json":
        raise ValueError("Output JSON in lane only")
    lib,fn=tr.library(),library()
    grid=SIZES[args.grid]
    print("elliptic reversal",QZERO,"grid",grid,"fine tori",args.fine,"radii",args.s,
          "band",WIDER,flush=True)
    data=[]
    for key in args.keys:
        field,bound=initial(key,lib,args.fine)
        edge=bound[1]
        rows=[]
        if not args.skip_zero:
            start=time.perf_counter()
            print(key,"origin",flush=True)
            d=measure(field,bound,edge,args.s,grid,fn,args.fd)
            print("origin G2",d["scores"]["G2"],"seconds",time.perf_counter()-start,flush=True)
            rows.append(dict(score="origin",budget=0.,**d))
        if args.names:
            study=next(c for c in load(args.steps) if c["key"]==key)
            if abs(study["edge"]/edge-1.)>1.e-8 or study["source_hash"]!=field.digest:
                raise ValueError("Inconsistent reference field")
            selected=[(b,k) for b in args.budget for k in args.names]
            available=[(r["budget"],r["score"]) for r in study["rows"]]
            for budget,score in selected:
                v=study["rows"][available.index((budget,score))]
                start=time.perf_counter()
                print(key,"budget",budget,"score",score,flush=True)
                new=modify(field,np.array(v["source"])[:,None],np.ones(1))
                seed=new.solve(launch=new.edge)
                outer=new.solve(flux=edge,prev=seed)
                d=measure(new,outer,edge,args.s,grid,fn,args.fd)
                print("G2",d["scores"]["G2"],"seconds",time.perf_counter()-start,flush=True)
                rows.append(dict(score=score,budget=budget,**d))
        if not rows:
            raise ValueError("No cases requested")
        data.append(dict(key=key,grid=args.grid,mesh=vars(grid),fine=args.fine,edge=edge,
                         step_file=args.steps,rows=rows))
    path.write_text(json.dumps(data,indent=1,allow_nan=False)+"\n")
    print("DONE",len(data),"cases",sum(len(c["rows"]) for c in data),"fields")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

