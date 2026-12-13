"""Vacuum field-only ranking trial. See prescreen.md.

For scores we specify only a flux scale, the field and the section of
the magnetic axis with its linearized half-period map. There is no solve
for any nontrivial invariant curve or Boozer coordinates. Use compare.py
afterward to compare with the fully computed tori and reference rankings.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import traceback

import trace as tr
from decision import PAIRS, TRAIN, WG, mixture, paths
import numpy as np
from scipy.integrate import solve_ivp

T=2*np.pi
RADII=np.r_[TRAIN,1.]


def seeds(fld,psi,count,offset):
    """Multiply the linearized axis ellipse to set the nominal flux."""
    angle=T*(np.arange(count)+offset)/count
    zero=np.array([0.])
    Bp=fld.evaluate(0.,zero+fld.axis,zero)[2,0]
    if not (fld.zratio<0 and Bp>0):
        raise ValueError("Expected clockwise ellipse")
    A=np.sqrt(2*psi/(-fld.zratio*Bp))*RADII[:,None]
    R=A*np.cos(angle)
    Z=fld.zratio*A*np.sin(angle)
    return np.stack([fld.axis+R,Z,-Z/fld.zratio,fld.zratio*R]).reshape(4,-1)


def follow(fld,R0,Z0,panels,turns,save=None):
    one,zero=np.ones_like(R0),np.zeros_like(R0)
    y0=np.stack([R0,Z0,one,zero,zero,one]).ravel()
    grid=np.linspace(0.,turns*T,turns*fld.nfp*panels+1)
    sol=solve_ivp(fld.rate,(0.,grid[-1]),y0,t_eval=grid,method="DOP853",
                  rtol=fld.tol,atol=.02*fld.tol)
    if not sol.success or sol.t[-1]!=grid[-1]:
        raise ValueError(sol.message)
    R,Z,a,b,c,d=sol.y.reshape(6,len(R0),len(grid))
    data=np.stack([fld.evaluate(ph,R[:,j],Z[:,j]) for j,ph in enumerate(grid)],axis=-1)
    pot,x,y,w,xr,yr,wr,xz,yz,wz=data
    b2=x*x+y*y+w*w
    fac=-b2**(-1.5)
    vR=fac*(x*xr+y*yr+w*wr)
    vZ=fac*(x*xz+y*yz+w*wz)
    vp=fac*(x*(y+R*yr)-y*(x+R*(xr+wz))+w*R*yz)
    Yv=fld.G*(x*vR+y*vp/R+w*vZ)/b2
    r1,z1=vR-Yv*x/fld.G, vZ-Yv*w/fld.G
    col_a,col_b=r1*a+z1*c,r1*b+z1*d
    measure=R*b2/(y*fld.G) * (grid[1]-grid[0])
    # Two diagnostics of the ODE and potential quadrature.
    det_error=np.max(abs((a*d-b*c)*y/y[:,:1]-1))
    span=(grid[-1]+(pot[:,-1]-pot[:,0])/fld.G)
    quad_error=np.max(abs((measure.sum(axis=-1)-.5*(measure[:,0]+measure[:,-1]))/span-1.))
    if not np.all(np.isfinite(col_a+col_b+Yv+measure)) or det_error>1.e-7:
        raise ValueError("Check variational flow")
    if save is not None:
        save.update(z=(R-1j*Z),phi=grid+pot/fld.G,grid=grid,
                    return_jac=(a[:,-1],b[:,-1],c[:,-1],d[:,-1]))
    return (Yv,col_a,col_b,1/b2,measure,y[:,0]), dict(det_error=det_error,quad_error=quad_error,
           min_span=np.min(span),max_span=np.max(span),steps=int(sol.nfev))


def score(data,nt,coef,stop,stride=1):
    # Evaluate the integrals with the trapezoid rule in geometric longitude,
    # using the derivative of the potential longitude as a positive weight.
    u,v,w,v2,ds,bp=data
    if stop%stride:
        raise ValueError("Incomplete interval")
    sl=np.s_[:,:stop+1:stride]
    y,a,b=u[sl],v[sl],w[sl]
    h=ds[sl].copy()*stride
    h[:,[0,-1]]*=.5
    def dot(c,d):
        return np.sum(h*c*d,axis=1)
    aa,bb=dot(a,a),dot(b,b)
    bperp=b-(dot(a,b)/aa)[:,None]*a
    dd=dot(bperp,bperp)
    ratio=np.min(dd/bb)
    if np.min(aa)<=0 or np.min(bb)<=0 or not np.isfinite(ratio) or ratio<1.e-8:
        raise ValueError(f"Check column rank {ratio}")
    err=y-(dot(a,y)/aa)[:,None]*a-(dot(bperp,y)/dd)[:,None]*bperp
    numer=dot(err,err)
    denom=np.sum(h*v2[sl],axis=1)
    # First-order extrapolation as a control. The true symmetry tangent is
    # not constrained to follow the linearized ellipse at finite radius.
    naive=y+coef[0,:,None]*a+coef[1,:,None]*b
    raw=dot(naive,naive)
    sum_ring=lambda x: np.sum((x*bp).reshape(-1,nt),axis=1)
    den=sum_ring(denom)
    def scores(q):
        num=sum_ring(q)
        return np.sqrt(num/den),np.sqrt(WG@num[:-1]/(WG@den[:-1]))
    R,core=scores(numer)
    other,linear_core=scores(raw)
    if not np.isfinite(core) or np.max(R/other)>1+1.e-7:
        raise ValueError("Check score against trial vector")
    return dict(profile=R.tolist(),core=core,flux=np.sqrt(WG@(R[:-1]**2)),
                linear_profile=other.tolist(),linear_core=linear_core,rank=ratio)


def case(fld,psi,nt,panels,offset,turns):
    t0=time.perf_counter()
    R,Z,Rt,Zt=seeds(fld,psi,nt,offset)
    data,check=follow(fld,R,Z,panels,turns)
    linear=(fld.helicity-fld.iota)*np.stack([Rt,Zt])
    scores={}
    for label,periods in [("period",1),("two_period",2),("turn",fld.nfp),
                         ("full",fld.nfp*turns)]:
        scores[label]=score(data,nt,linear,periods*panels)
    half=score(data,nt,linear,turns*fld.nfp*panels,2)
    check["half_angular"]=np.max(abs(np.divide(half["profile"],scores["full"]["profile"])-1))
    return dict(axis=fld.axis,zratio=fld.zratio,iota0=fld.iota,check=check,
                scores=scores,elapsed=time.perf_counter()-t0)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("pairs",nargs="*",default=list(PAIRS))
    p.add_argument("--fine",action="store_true")
    p.add_argument("--js",type=int,nargs="+",default=list(range(17)))
    p.add_argument("--angles",type=int)
    p.add_argument("--panels",type=int)
    p.add_argument("--offset",type=float,default=0.)
    p.add_argument("--turns",type=int,default=2)
    p.add_argument("--out",default="prescreen.json")
    args=p.parse_args()
    nt=args.angles or (16 if args.fine else 8)
    panels=args.panels or (320 if args.fine else 192)
    output=tr.HERE/args.out
    if output.parent!=tr.HERE or output.suffix!=".json" or panels%2 or args.turns<1:
        raise ValueError("JSON in lane, even panels, at least one turn")
    kernel=tr.library()
    results=[]
    for tag in args.pairs:
        left,right,psi=paths(tag,kernel,args.fine)
        print("PATH",tag,*PAIRS[tag],"psi=%.12g"%psi,"fine",args.fine,"angles",nt,
              "panels",panels,"turns",args.turns,"offset",args.offset,flush=True)
        d=dict(pair=tag,cases=PAIRS[tag],psi=psi,nt=nt,panels=panels,fine=args.fine,
               turns=args.turns,offset=args.offset,nfp=left.nfp,radii=RADII.tolist(),rows=[])
        for j in args.js:
            if j<0 or j>16:
                raise ValueError("Grid j in 0..16")
            fld=mixture(left,right,j/16)
            out=case(fld,psi,nt,panels,args.offset,args.turns)
            out["j"]=j
            d["rows"].append(out)
            full=out["scores"]["full"]
            print(f'{tag} j={j:2d} E_edge~{full["profile"][-1]:.6g} E_core~{full["core"]:.6g} '
                  f'det={out["check"]["det_error"]:.3g} half={out["check"]["half_angular"]:.3g} '
                  f'{out["elapsed"]:.2f}s',flush=True)
        results.append(d)
    output.write_text(json.dumps(results,indent=1,allow_nan=False)+"\n")
    print("DONE",len(results),"paths",len(args.js),"designs each")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

