"""Check the derivative of a limiting pitch at a regular cusp on HSX s=.5."""
from __future__ import annotations
import json
import sys
import traceback

import numpy as np
from scipy.optimize import brentq,root

from band_survey import HERE,read_data
from well_band import Spectrum,search,band_data,from_real


def main():
    record=json.loads((HERE/"band_edge.json").read_text())[1]
    m,n=record["mboz"],record["nboz"]
    data=read_data()
    r=data.surfaces("HSX",[record["s"]],mboz=m,nboz=n)[0]
    P,N=r["nfp"],r["N"]
    w=r["iota"]-N
    table=from_real(r["rows"])
    center,_,low,high=band_data(table,N,(.15,.85))
    s=Spectrum(table,N,P,w+N,center,low,high-low)
    loc=record["cases"][0]["candidates"][0]
    x0=np.array([loc["t"]+np.pi,P*loc["phi"]])
    off=s.j!=0
    def at(x,eps=0.,shear=0.):
        f=1j*(s.m+s.j*P/(w+shear))
        a=s.c*np.exp(1j*(x[0]*s.m+x[1]*s.j))
        v=a*(1+eps*off)
        return np.array([v,f*v,f**2*v,f**3*v,1j*s.j*v,1j*s.j*f*v,
                         off*a,off*a*f]).sum(axis=1).real
    def qpoint(eps,delta):
        sol=root(lambda x:at(x,eps,delta)[1:3],x0,tol=2.e-12)
        vals=at(sol.x,eps,delta)
        if max(abs(vals[1:3]))>1.e-10 or np.linalg.norm(x0-sol.x)>.02:
            raise ValueError("Lost local branch")
        return vals[0]
    q,L,L2,L3,du,duL,g,Lg=at(x0)
    if abs(q-loc["q"])>1.e-10 or max(abs(L),abs(L2))>1.e-9 or abs(duL*L3)<1.e-4:
        raise ValueError("Check initial cusp")
    print("s N P w m n q and derivatives",r["s"],N,P,w,m,n,q,L,L2,L3,du,duL,g,Lg)
    grad=np.array([g-du/duL*Lg,du/duL*P/(w*w)*du])
    for ds,dw in [(1.,0.),(0.,1.),(.317,-.529)]:
        predicted=grad@[ds,dw]
        for h in [1.e-4,1.e-5,1.e-6]:
            measured=(qpoint(ds*h,dw*h)-qpoint(-ds*h,-dw*h))/(2*h)
            print("direction",ds,dw,"analytic",predicted,"h",h,"central",measured,
                  "abs error",abs(predicted-measured))
            if not np.isfinite(measured) or abs(measured-predicted)>5.e-7:
                raise ValueError("Derivative check")
    cut=brentq(lambda e:qpoint(e,0.)-.15,0.,.001,xtol=1.e-13)
    print("off-target increment to reach .15","linear",(.15-q)/grad[0],"followed",cut)
    for delta in [-2.e-5,2.e-5]:
        eps=cut+delta
        changed={k:(v if k[1]==N*k[0] else v*(1+eps)) for k,v in table.items()}
        b=search(changed,w+N,N,P,nt=1024,nu=512,tol=5.e-7)
        if b["status"]!="bracket":
            raise ValueError("No global bracket")
        a,c=b["outside"][0],b["inside"][0]
        qp=qpoint(eps,0.)
        print("epsilon",eps,"cusp",qp,"global bracket",a,c,"inner right",b["inside"][1])
        if not (a<=qp<=c and b["inside"][1]>.85 and (c<.15 if delta<0 else a>.15)):
            raise ValueError("Cusp and bracket disagree")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
