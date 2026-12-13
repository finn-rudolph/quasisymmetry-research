"""Numerical model check of drift.md. Read bounce.md before interpreting.
All coefficients are real due to stellarator symmetry. Continuous surfaces
are not certified. q means fractional well height, not electric charge.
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

import trace as tr
import numpy as np
from scipy.fft import fft2,ifft,ifft2
from numpy.polynomial.legendre import leggauss
from decision import PAIRS,paths,mixture

T=2*np.pi
RADII=[.25,.6,.9]      # normalized toroidal flux
BAND=(.15,.85)
GRIDS={
    "base": (384,192,2048,512,48),
    "fine": (768,256,4096,896,96),
    "check": (1536,288,6144,1024,192),
}
SIZES={"scalar":(0,0),"small":(2,6),"wide":(5,36)}


def library():
    with tempfile.TemporaryDirectory(dir=tr.HERE) as temp:
        obj=str(tr.HERE/temp/"bounce.so")
        subprocess.run(["gcc","-O3","-march=native","-fopenmp","-fPIC","-shared",
                        "-fno-math-errno",str(tr.HERE/"bounce.c"),"-lm","-o",obj],check=True)
        fn=ctypes.CDLL(obj).bounce
        typ=np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
        fn.argtypes=[ctypes.c_int]*4+[typ]*6
        fn.restype=ctypes.c_int
        return fn


def data(field,record,band=BAND,theta=np.pi/8):
    # B/B00 - 1 in t=chi-chi_min, eta=P phi.  Fourier sign ++.
    P,H=field.nfp,field.helicity//field.nfp
    w=record["iota"]-field.helicity
    m=np.arange(-tr.POL,tr.POL+1)
    nu=np.arange(-tr.TOR,tr.TOR+1)
    c=record["strengths"]
    K=tr.TOR+abs(H)*tr.POL
    k=np.arange(-K,K+1)
    co=np.zeros((len(m),len(k)))
    co[np.arange(len(m))[:,None],K+H*m[:,None]-nu]=c
    if co[tr.POL+1,K]>0:
        co*=((-1.)**m)[:,None]   # minimum of target part at t=0
    if np.max(abs(co-co[::-1,::-1]))>1.e-13:
        raise ValueError("Reality failure")
    # Check a single regular well for the entire pitch band at all line labels.
    mode=2*co[tr.POL+1:,K]
    h=np.arange(1,len(mode)+1)
    target=lambda t:mode@np.cos(h*t)
    lo,hi=target(0.),target(np.pi)
    amin=-mode[0]-np.sum(h[1:]**2*abs(mode[1:]))
    levels=lo+np.array(band)*(hi-lo)
    mask=k!=0
    amp=np.sum(abs(co[:,mask]))
    slope=np.sum(abs(co[:,mask]*(m[:,None]+k[mask]*P/w)))
    gap=min(levels[0]-target(theta),target(np.pi-theta)-levels[1])-amp
    deriv=amin*np.sin(theta)-slope
    if not (gap>0 and deriv>0 and lo>-.6 and hi>lo):
        raise ValueError(f"Check well hypotheses {gap} {deriv} {lo} {hi}")
    stats=dict(minimum=lo,maximum=hi,gap=gap/(hi-lo),deriv=deriv/(hi-lo),off_bound=amp)
    return (P,w,m,k,co,levels),stats


def angular(co,m,k,shape):
    mat=np.zeros(shape,dtype=complex)
    mat[m[:,None],k]=co
    return ifft2(mat,norm="forward",overwrite_x=True,workers=2).real


def H(x):
    return .25*x+x**3/6+x**5/20,.0*x+x**3/6+x**5/10,x**5/5


def variational(P,w,v,LK,LX,X0,X1,X2):
    # Cosine basis suffices in a reflection-symmetric field. The residual
    # from the sine part would have opposite parity and is orthogonal.
    wt=v*v/np.mean(v*v)
    H0,H1,H2=wt*X0,wt*X1,wt*X2
    base=np.mean(H0*LK*LK)
    f0,f1,f2,g0,g1=[fft2(t,norm="forward",workers=2)
                      for t in [H0*LX**2,H1*LX,H2,H0*LK*LX,H1*LK]]
    M,K=SIZES["wide"]
    m,k=np.array([(j,l) for j in range(M+1) for l in range(-K,K+1) if j>0 or l>=0]).T
    om=m*w+k*P
    plus=(m[:,None]+m,k[:,None]+k)
    diff=(m[:,None]-m,k[:,None]-k)
    A=.5*(f0[plus].real+f0[diff].real)
    A+=.5*(f2[diff].real-f2[plus].real)*(om[:,None]*om)
    cross=-.5*(f1[plus].imag+f1[diff].imag)*om[:,None]
    A+=cross+cross.T
    b=g0[m,k].real-g1[m,k].imag*om
    ans=dict(band=np.sqrt(base)/abs(w))
    normal=0.
    for label,(M,K) in SIZES.items():
        which=np.where((m<=M)&(abs(k)<=K))[0]
        sub=A[np.ix_(which,which)]
        scale=np.sqrt(np.diag(sub))
        B=sub/scale[:,None]/scale
        rhs=b[which]/scale
        e,U=np.linalg.eigh(.5*(B+B.T))
        keep=e>1.e-10*e[-1]
        if e[0]<-1.e-8*e[-1] or not np.all(np.isfinite(e)):
            raise ValueError("Gram matrix invalid")
        x=np.zeros_like(b)
        x[which]=-U[:,keep]@((U[:,keep].T@rhs)/e[keep])/scale
        # A second evaluation by forming the actual optimized residual,
        # including the angular derivatives, on the full grid.
        mat=np.zeros(v.shape,dtype=complex)
        for sign in [1,-1]:
            mat[sign*m,sign*k]+=x*.5
        u=ifft2(mat,norm="forward",workers=2).real
        mat.fill(0.)
        for sign in [1,-1]:
            mat[sign*m,sign*k]+=-.5j*sign*om*x
        z=ifft2(mat,norm="forward",workers=2).real
        p=LK+u*LX
        val=np.mean(H0*p*p+2*H1*p*z+H2*z*z)
        if val<0 or val>base*(1+1.e-6):
            raise ValueError("Least squares increased known cost")
        normal=max(normal,abs((base+x@b)/val-1))
        ans[label]=np.sqrt(val)/abs(w)
    ans.update(normal=normal,gram_min=e[0],gram_max=e[-1],rank=int(keep.sum()))
    return ans


def scores(spec,grid,record):
    P,w,m,k,c,(lo,hi)=spec
    shape=grid[:2]
    B=1+angular(c,m,k,shape)
    K=angular(1j*P*k*c,m,k,shape)
    X=angular(1j*(w*m[:,None]+P*k)*c,m,k,shape)
    v=1/B
    LK,LX=K*v,X*v
    E=np.sqrt(np.mean((v*LK)**2)/np.mean(v*v))
    # Upper allowance for the angular maximum of the truncated series.
    dx=np.pi*abs(m[:,None])/shape[0]+np.pi*abs(k)/shape[1]
    cap=min(1+np.sum(abs(c)),B.max()+.5*np.sum(abs(c)*dx**2))
    cutoff=lambda y:np.sqrt(np.maximum(0.,(y-B)/y))
    h=H(cutoff(cap))[0]
    U=np.sqrt(np.mean(h*(v*LK)**2)/np.mean(v*v))/abs(w)
    xlo,xhi=cutoff(1.+lo),cutoff(1.+hi)
    band=[a-b for a,b in zip(H(xhi),H(xlo),strict=True)]
    ans=variational(P,w,v,LK,LX,*band)
    p=np.mean(v*v*(xhi-xlo))/np.mean(v*v)
    ans.update(prob=p,E=E,Ediv=E/abs(w),trapped=U,
               E_diff=abs(E/record["E"]-1),rmsB=record["rmsB"]/np.sqrt(2.),
               v2=np.mean(v*v),cap_err=cap-B.max())
    return ans


def along_lines(spec,grid,shift=0.):
    P,w,m,k,c,levels=spec
    _,n,ng,*_=grid
    t=np.linspace(-np.pi,np.pi,ng+1)
    modes=(np.exp(1j*np.outer(t,m))@c)*np.exp(1j*P/w*np.outer(t,k))
    if shift:
        modes*=np.exp(1j*T*shift*k/n)
    samples=np.zeros((n,len(t)),dtype=complex)
    def values(z):
        samples[k]=z.T
        return np.ascontiguousarray(ifft(samples,axis=0,norm="forward",workers=2).real)
    return values(modes),values(1j*P*k*modes)


def direct(spec,grid,fn,ans,shift=0.):
    P,w,m,k,c,(lo,hi)=spec
    _,nu,ng,nb,nq=grid
    b,Kb=along_lines(spec,grid,shift)
    z,weights=leggauss(nq)
    y=.5*((hi-lo)*z+(hi+lo))
    angles=(np.arange(nb)+.5)*np.pi/nb
    results=np.zeros((nu,nq,5))
    errors=fn(nu,ng,nq,nb,b,Kb,y,np.cos(angles),np.sin(angles),results)
    if errors or not np.all(np.isfinite(results)):
        raise ValueError(f"Unresolved bounce, {errors} errors")
    action,time_b,C,S,guard=results.transpose(2,0,1)
    # Differentiate action along u=phi at well center. dA/du = -C.
    harm=np.fft.fftfreq(nu,1./nu)
    dJ=np.fft.ifft(1j*P*harm[:,None]*np.fft.fft(action,axis=0),axis=0).real
    # This uses direct integrals, not differentiated endpoint locations.
    directed=np.linalg.norm(dJ+C)/np.linalg.norm(C)
    mass=weights*(hi-lo)/2/(1+y)**2
    mean=lambda values: np.mean(values,axis=0)@mass/(4*np.pi*ans["v2"])
    prob=mean(time_b)
    D=np.sqrt(mean(C*C/time_b))/abs(w)
    D2=np.sqrt(mean(dJ*dJ/time_b))/abs(w)
    bound=np.sqrt(mean(S))/abs(w)
    j=action/np.mean(action,axis=0)-1
    if D>bound*(1+1.e-6):
        raise ValueError("Cauchy inequality violation")
    # Sub-bands are additional stress checks, not a common quadrature.
    subset=[np.sqrt(mean((C*C/time_b)*(z<-.33)))/abs(w),
            np.sqrt(mean((C*C/time_b)*(abs(z)<=.33)))/abs(w),
            np.sqrt(mean((C*C/time_b)*(z>.33)))/abs(w)]
    return dict(D=D,D_action=D2,D_diff=abs(D2/D-1),action_error=directed,
                action_rms=np.sqrt(.5*weights@np.mean(j*j,axis=0)),contrib=subset,
                prob_direct=prob,prob_diff=abs(prob/ans["prob"]-1),
                band_direct=bound,band_diff=abs(bound/ans["band"]-1),guard=np.min(guard))


def trial(f,edge,launch,grid,fn,shift):
    first=f.solve(launch=launch)
    edge_curve=f.solve(flux=edge,prev=first)
    records=[]
    for s in RADII:
        ring=f.solve(flux=s*edge,prev=edge_curve)
        q=f.analyze(*ring,strengths=True)
        spec,stats=data(f,q)
        ans=scores(spec,grid,q)
        stats.update(direct(spec,grid,fn,ans,shift))
        stats.update(ans,t=s,iota=q["iota"],Jerr=q["Jerr"],specErr=q["specErr"],tail=q["tail"])
        records.append(stats)
    return records


def main():
    p=argparse.ArgumentParser()
    p.add_argument("pairs",nargs="*",default=list(PAIRS))
    p.add_argument("--js",nargs="+",type=int,default=list(range(17)))
    p.add_argument("--grid",choices=list(GRIDS),default="base")
    p.add_argument("--set",nargs=5,type=int)
    p.add_argument("--shift",type=float,default=0.,help="Offset in line-label mesh steps.")
    p.add_argument("--out",default="bounce.json")
    args=p.parse_args()
    output=tr.HERE/args.out
    if output.parent!=tr.HERE or output.suffix!=".json":
        raise ValueError("JSON output required in lane")
    grid=args.set or GRIDS[args.grid]
    fine=args.grid!="base"
    print("grid",grid,"fine tori",fine,"band",BAND,"radii",RADII,"shift",args.shift,flush=True)
    kernel,fn=tr.library(),library()
    results=[]
    for tag in args.pairs:
        a,b,edge=paths(tag,kernel,fine)
        launch=np.sqrt(a.edge*b.edge) if tag!="D" else .25
        rows=[]
        for j in args.js:
            start=time.perf_counter()
            f=mixture(a,b,j/16.)
            records=trial(f,edge,launch,grid,fn,args.shift)
            rows.append(dict(j=j,rings=records))
            rms=lambda k:np.sqrt(np.mean([q[k]**2 for q in records]))
            print(tag,j,"D=%.6g wide=%.6g band=%.6g E=%.6g"%(rms("D"),rms("wide"),rms("band"),rms("E")),
                  "dJ discrepancy=%.2g H discrepancy=%.2g"%
                  (max(r["action_error"] for r in records),max(r["band_diff"] for r in records)),
                  "%.2fs"%(time.perf_counter()-start),flush=True)
        results.append(dict(pair=tag,psi=edge,grid=grid,fine=fine,band=BAND,rows=rows,shift=args.shift))
    output.write_text(json.dumps(results,indent=1,allow_nan=False)+"\n")
    print("DONE",len(results),"paths",len(args.js),"candidates each")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

