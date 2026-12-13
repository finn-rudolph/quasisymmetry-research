"""Sensitivity of HSX s=.50 to target truncation and off-target amplitude."""
from __future__ import annotations
import json
import sys
import traceback

import numpy as np
from scipy.optimize import root

from band_survey import HERE,read_data
from well_band import Spectrum,search,band_data,from_real,TAU


def locate(table,N,P,w,bracket):
    # Fourier coordinates (t,P phi). Seed on a strict wrong-slope sample.
    center,_,minimum,peak=band_data(table,N,(.15,.85))
    spec=Spectrum(table,N,P,w+N,center,minimum,peak-minimum)
    nt,nu=2048,1024
    y,d=spec.mesh(nt,nu)
    d[nt//2:]*=-1.
    ix=np.unravel_index(np.argmax(np.where((y<.5)&(d>0),y,-np.inf)),y.shape)
    start=np.array([ix[0]*TAU/nt,ix[1]*TAU/nu])
    m,j,c=spec.m,spec.j,spec.c
    f=1j*(m+j*P/w)
    A=np.array([c,c*f,c*f**2,c*f**3,1j*j*c,1j*j*c*f])
    def values(x):
        return (A@np.exp(1j*(x[0]*m+x[1]*j))).real
    # Test both possibilities for the boundary maximum. This local solve
    # cannot establish global extremality. Use the separate search for that.
    out=[]
    for kind,coords in [("cusp",[1,2]),("stationary",[1,4])]:
        opt=root(lambda x:values(x)[coords],start,tol=1.e-11)
        q,l,ll,lll,du,dul=values(opt.x)
        err=max(abs(values(opt.x)[coords]))
        if not (np.isfinite(err) and err<1.e-9 and
                bracket["outside"][0]-1.e-10<=q<=bracket["inside"][0]+1.e-10):
            continue
        t=opt.x[0]%TAU-np.pi
        phi=opt.x[1]%TAU/P
        item=dict(kind=kind,t=t,phi=phi,u=(phi-t/w)%(TAU/P),q=q,L=l,
                  L2=ll,L3=lll,dalpha=du,dalpha_L=dul)
        print("candidate",item,flush=True)
        out.append(item)
    return out


def main():
    data=read_data()
    results=[]
    for m,n in [(40,24),(56,32),(72,40)]:
        surface=data.surfaces("HSX",[.50],mboz=m,nboz=n)[0]
        N=surface["N"]
        P=surface["nfp"]
        w=surface["iota"]-N
        rows=from_real(surface["rows"])
        rec={key:surface[key] for key in ("mboz","nboz","s","iota","nfp","N","grid",
                                         "roundtrip_rel_rms","boozer_jac_rel_max")}
        print(rec,flush=True)
        rec["cases"]=[]
        for scale in [1.,.999,1.001,.99,1.01]:
            table={k:(v if k[1]==N*k[0] else scale*v) for k,v in rows.items()}
            b=search(table,w+N,N,P,nt=1024,nu=512,tol=2.e-6)
            if b["status"]!="bracket":
                raise ValueError("Tighter bracket failed")
            a,c=b["outside"][0],b["inside"][0]
            print("off-target factor",scale,"left endpoint",a,c,
                  "upper safe",b["inside"][1],"steps",len(b["history"]),flush=True)
            loc=locate(table,N,P,w,b) if scale==1. else []
            rec["cases"].append(dict(scale=scale,end=[a,c],band=b,candidates=loc))
        results.append(rec)
    (HERE/"band_edge.json").write_text(json.dumps(results,indent=1,allow_nan=False)+"\n")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
