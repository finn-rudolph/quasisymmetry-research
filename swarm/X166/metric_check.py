"""Internal checks against explicit asymmetric action integration and path code."""
from __future__ import annotations

import argparse
import sys
import traceback

import trace as tr
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import roots_legendre

from audit import load
from metric import build,from_real,summarize
import bounce
import response


def invariance(data,nq,nb):
    table=from_real(data["modes"])
    iota,N=data["iota"],data["N"]
    base=build(table,iota,N,data["band"],nq,nb)
    cost,g=base.cost_gradient()
    phase={(m,n):z*np.exp(1j*(.74*m+.19*n)) for (m,n),z in table.items()}
    shear={(m,n+3*m):z for (m,n),z in table.items()}
    scaled={k:15.3*v for k,v in table.items()}
    for name,test,i,j in [("translation",phase,iota,N),("homology",shear,iota+3,N+3),
                          ("units",scaled,iota,N)]:
        r=build(test,i,j,data["band"],nq,nb)
        diff=abs(r.cost_gradient()[0]/cost-1)
        print("invariance",name,"cost relative change",diff)
        assert diff<1.e-8
    grad=base.real_gradient(data["modes"])
    rows=np.array(data["modes"],dtype=object)
    errs=[]
    for m,n,a,b in grad:
        idx=next(i for i,row in enumerate(rows) if tuple(row[:2])==(m,n))
        for j,val in enumerate([a,b]):
            h=2.e-6
            scores=[]
            for sgn in [-1.,1.]:
                temp=rows.copy()
                temp[idx,2+j]+=sgn*h
                t=from_real(temp.tolist())
                scores.append(base.cost_gradient([t[key] for key in base.keys])[0])
            errs.append(abs((scores[1]-scores[0])/(2*h)-val))
    err=max(errs)/np.linalg.norm(g)
    assert err<1.e-10
    print("all",len(errs),"cos/sin gradient entries, max discrepancy over complex norm",err)
    exact={p:z for p,z in table.items() if N*p[0]==p[1]}
    r=build(exact,iota,N,data["band"],nq,nb)
    assert r.cost_gradient()[0]==0.
    print("target only, zero cost on zero-dimensional input")
    for test,rate in [({p:z for p,z in table.items() if p!=(0,2)},iota),
                      (table,N),({p:(z if p in exact else z*1000) for p,z in table.items()},iota)]:
        try:
            build(test,rate,N,data["band"],nq,nb)
        except ValueError as e:
            print("expected rejection",str(e))
        else:
            raise ValueError("Missing input guard")
    return np.sqrt(cost),base.center


def action_test(data,center,eps,nq,nb,nline):
    # Evaluate physical b without any harmonic re-indexing. Get the actual
    # half action and its derivative in the label from a separate FFT.
    N=data["N"]
    w=data["iota"]-N
    def strength(t,alpha,scale):
        phi=alpha+t/w
        theta=t+center+N*phi
        y=0.
        for m,n,a,b in data["modes"]:
            h=m*theta-n*phi
            y=y+(1. if m*N==n else scale)*(a*np.cos(h)+b*np.sin(h))
        return y
    lo=minimize_scalar(lambda x: strength(x,0.,0.),bounds=(-1.,1.),method="bounded",
                       options={"xatol":1.e-13})
    hi=minimize_scalar(lambda x:-strength(x,0.,0.),bounds=(2.,4.),method="bounded",
                       options={"xatol":1.e-13})
    assert lo.success and hi.success
    L,R=lo.fun+np.array(data["band"])*(-hi.fun-lo.fun)
    q,dq=roots_legendre(nq)
    y=.5*((R-L)*q+R+L)
    dy=.5*(R-L)*dq
    alpha=2*np.pi*(np.arange(nline)+.31)[:,None]/nline
    ends=[]
    for sign in [-1,1]:
        left,right=np.zeros((nline,nq)),np.full((nline,nq),np.pi)
        assert np.all(strength(left,alpha,eps)<y)
        assert np.all(strength(sign*right,alpha,eps)>y)
        for i in range(53):
            mid=.5*(left+right)
            m=strength(sign*mid,alpha,eps)>y
            right=np.where(m,mid,right)
            left=np.where(m,left,mid)
        ends.append(sign*.5*(left+right))
    span=.5*(ends[1]-ends[0])
    mid=.5*(ends[0]+ends[1])
    # Gauss quadrature after a sine substitution, distinct from the
    # midpoint quadrature and projected cosine matrix used in the score.
    t,dt=roots_legendre(nb)
    t*=np.pi/2
    dt*=np.pi/2*np.cos(t)
    J=np.zeros_like(mid)
    period=np.zeros_like(mid)
    for pos,weight in zip(np.sin(t),dt,strict=True):
        b=strength(mid+span*pos,alpha,eps)
        speed=np.sqrt((y-b)/y)
        J+=span*weight*speed/b
        period+=span*weight/(b*speed)
    freq=np.fft.fftfreq(nline,1./nline)
    dJ=np.fft.ifft(1j*freq[:,None]*np.fft.fft(J,axis=0),axis=0).real
    t=2*np.pi*np.arange(192)/192
    v2=np.mean(strength(t,2*np.pi*np.arange(256)[:,None]/256-t/w,eps)**(-2))
    D2=(dy/y**2)@np.mean(dJ*dJ/period,axis=0)/(4*np.pi*w*w*v2)
    return np.sqrt(D2)


def fields(nq,nb):
    lib=tr.library()
    for key in ["QA0","QH0","B2","QW"]:
        f=tr.Field(key,lib,True)
        q=f.analyze(*f.solve(launch=f.edge),strengths=True)
        spec,_=bounce.data(f,q)
        W,p=response.kernel(spec,nq,nb)
        D=np.linalg.norm(response.signal(W,spec[4][:,spec[3]>0]))
        table={(i-tr.POL,(j-tr.TOR)*f.nfp):z*q["B00"]
               for (i,j),z in np.ndenumerate(q["strengths"])}
        table[0,0]=q["B00"]
        r=build(table,q["iota"],f.helicity,pitch_nodes=nq,bounce_nodes=nb)
        val=r.cost_gradient()[0]
        diff=abs(np.sqrt(val)/D-1.)
        print("field",key,"D",D,"relative response and probability discrepancies",
              diff,abs(r.probability/p-1))
        assert diff<1.e-7 and abs(r.probability/p-1)<1.e-7


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--fine",action="store_true")
    args=p.parse_args()
    data=load("example")
    nq,nb,nline=(128,512,128) if args.fine else (80,288,96)
    print("quadrature",nq,nb,nline)
    score,center=invariance(data,nq,nb)
    print("score",score)
    for eps in [1.,.125,.015625]:
        D=action_test(data,center,eps,nq,nb//2,nline)
        diff=abs(D/(eps*score)-1)
        print("off factor",eps,"direct",D,"relative discrepancy",diff,flush=True)
    assert diff<1.e-3
    fields(nq,nb)
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
