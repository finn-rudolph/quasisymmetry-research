"""Test a fixed common band on HSX. See topology.md for the selection rule."""
from __future__ import annotations
import json
import sys
import time
import traceback

import bounce
import numpy as np
from scipy.special import roots_legendre

from band_survey import HERE,read_data
from well_count import measure,band_data,from_real


def cases(name):
    return [r for r in json.loads((HERE/name).read_text()) if r["config"]=="HSX"]


def choose():
    base=cases("band_survey.json")
    fine=cases("band_hsx_fine.json")
    all_brackets=[r["band"] for r in base+fine]
    if len(base)!=7 or len(fine)!=7 or any(x["status"]!="bracket" for x in all_brackets):
        raise ValueError("Need all seven surfaces at both cutoffs")
    lo=max(.15,max(x["inside"][0] for x in all_brackets))
    hi=min(.85,min(x["inside"][1] for x in all_brackets))
    band=np.array([np.ceil(100*lo+2),np.floor(100*hi-2)])/100
    if not band[0]<.5<band[1]:
        raise ValueError("No sufficiently wide common band")
    print("intersection with .15-.85",lo,hi,"selected band",band,flush=True)
    return band,[r["s"] for r in base]


def test(surface,band,grid,fn,shift):
    # Center all poloidal modes on the projected minimum. Longitude is
    # unchanged. c and lines below are in units B/B00 - 1.
    P,N,w=surface["nfp"],surface["N"],surface["iota"]-surface["N"]
    table=from_real(surface["rows"])
    b0=table[0,0].real
    proj={key:v for key,v in table.items() if key[0]*N==key[1]}
    center,heights,minimum,maximum=band_data(table,N,band)
    def slope_test(d):
        for nt in (1024,2048,4096):
            check=measure(d,surface["iota"],N,P,center,heights,nt,nt//2)
            if check["status"]!="unknown":
                break
        return check
    checks=[slope_test(d) for d in (proj,table)]
    if any(s["status"]!="simple" for s in checks):
        raise ValueError(f"Extra slope test {checks}")
    m,n=np.array(list(table),int).T
    k=(m*N-n)//P
    nt,nu,ng,nb,nq=grid
    if 2*max(abs(m))>=nt or 2*max(abs(k))>=nu:
        raise ValueError("Aliased continuous wave")
    c=np.zeros((2*max(abs(m))+1,2*max(abs(k))+1),complex)
    c[m,k]=np.array(list(table.values()))*np.exp(1j*center*m)/b0
    c[0,0]=0.
    m,k=[np.arange(-(j//2),j//2+1) for j in c.shape]
    c=c[m[:,None],k]
    levels=heights/b0-1.
    orig=(minimum+(maximum-minimum)*np.array([.15,.85]))/b0
    full=(P,w,m,k,c,levels)
    ref=(P,w,m,k,c*(k==0),levels)
    # The full first variation of C_b needs the actual field derivative
    # but all other factors and both endpoints use the symmetric projection.
    b,kb=bounce.along_lines(full,grid,shift)
    bs,_=bounce.along_lines(ref,grid,shift)
    z,wq=roots_legendre(nq)
    lo,hi=levels
    y=.5*((hi-lo)*z+hi+lo)
    weights=wq*.5*(hi-lo)/(1.+y)**2
    tau=(np.arange(nb)+.5)*np.pi/nb
    def integrate(values,spec,linear):
        B=1.+bounce.angular(spec[4],m,k,grid[:2])
        if B.min()<=0:
            raise ValueError("Nonpositive strength")
        v2=np.mean(B**-2)
        def occupancy(edges):
            def f(p):
                return np.sqrt(np.maximum(0.,1.-B/p))
            return np.mean((f(edges[1])-f(edges[0]))/B**2)/v2
        mass=occupancy(1.+levels)
        results=np.zeros((nu,nq,5))
        errors=fn(nu,ng,nq,nb,values,kb,y,np.cos(tau),np.sin(tau),results)
        if errors or not np.all(np.isfinite(results)):
            raise ValueError(f"Unresolved bounce {errors}")
        J,T,C,S,guard=results.transpose(2,0,1)
        if np.any(T<=0) or guard.min()<=0:
            raise ValueError("Invalid transit time or mirror crossing")
        def average(f):
            return np.mean(f,axis=0)@weights/(4*np.pi*v2)
        D=np.sqrt(average(C*C/T))/abs(w)
        p=average(T)
        if D>np.sqrt(average(S))/abs(w)*(1.+1.e-9) or abs(p/mass-1.)>.002:
            raise ValueError("Cauchy or band probability check")
        out=dict(D=D,p=p,angular=mass,retained=mass/occupancy(orig),
                 guard=guard.min(),p_error=abs(p/mass-1.))
        if not linear:
            harm=np.fft.fftfreq(nu,1./nu)
            dJ=np.fft.ifft(1j*P*harm[:,None]*np.fft.fft(J,axis=0),axis=0).real
            out["action_error"]=np.linalg.norm(dJ+C)/np.linalg.norm(C)
        return out
    a=integrate(bs,ref,True)
    b=integrate(b,full,False)
    return dict(s=surface["s"],checks=checks,linear=a,direct=b,ratio=a["D"]/b["D"])


def main():
    band,radii=choose()
    data=read_data()
    fn=bounce.library()
    output=[]
    for kind,params,grid,shift in [("base",{},(512,256,2048,384,64),.0),
                ("fine",dict(mboz=56,nboz=32),(1024,512,4096,768,128),.39)]:
        print(kind,grid,"shift",shift)
        start=time.perf_counter()
        subset=[]
        for s,surf in zip(radii,data.surfaces("HSX",radii,**params),strict=True):
            if abs(surf["s"]-s)>1.e-10:
                raise ValueError("Inconsistent radii")
            x=test(surf,band,grid,fn,shift)
            print("s",s,"ratio",x["ratio"],"D",x["direct"]["D"],
                  "retained",x["direct"]["retained"],"action error",x["direct"]["action_error"],
                  "probability error",x["direct"]["p_error"],flush=True)
            subset.append(x)
        output.append(dict(kind=kind,band=band.tolist(),grid=grid,shift=shift,cases=subset))
        print("seconds",time.perf_counter()-start)
    a,b=[r["cases"] for r in output]
    for k in ["D","retained"]:
        print("max change direct",k,max(abs(r["direct"][k]/s["direct"][k]-1.) for r,s in zip(a,b)))
    print("max change ratio",max(abs(r["ratio"]/s["ratio"]-1.) for r,s in zip(a,b)))
    for key,vals in [("ratio",[r["ratio"] for r in b]),("retained",[r["direct"]["retained"] for r in b])]:
        print(key,"min",min(vals),"max",max(vals))
    (HERE/"band_drift.json").write_text(json.dumps(output,indent=1,allow_nan=False)+"\n")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
