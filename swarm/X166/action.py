"""Test return-map action for the helicity correction. See action.md.

The 'section' calculation uses only the field and geometric boundary.
Fitted surfaces supply a test boundary and separate reference answers.
"""
from __future__ import annotations

import argparse
import json
import sys
import traceback

import trace as tr
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from prescreen import follow,T
from moment import primitive


def circle(nt):
    return np.arange(nt)*(T/nt)


def outline(f,p,nt):
    """Export a physical boundary at uniform scaled polar angles.

    Only the radial lengths are passed on. No angle parameterization,
    transform, flux or radial derivative enters the section calculation.
    """
    k=f.zratio
    m=np.arange(1.,f.order+1)
    def curve(u):
        R=p[0]-f.axis+np.cos(m*u)@p[1:f.order+1]
        Z=np.sin(m*u)@p[f.order+1:-1]
        return R+1j*Z/k
    def polar(u):
        return u+np.angle(curve(u)*np.exp(-1j*u))
    pts=np.linspace(0,T,257)
    orien=np.diff([polar(u) for u in pts])
    if np.min(orien)<T/256/10 or np.max(orien)>T/256*10:
        raise ValueError("Check scaled polar representation")
    roots=[0.] + [brentq(lambda u:polar(u)-v,0.,T,xtol=1.e-15,rtol=1.e-15)
                   for v in circle(nt)[1:]]
    return np.array([abs(curve(u)) for u in roots])


def primitive_increment(values,delta):
    # Spectral quadrature of lambda along the lifted boundary arc.
    n=len(values)
    m=np.fft.fftfreq(n,1./n)
    coeff=np.fft.fft(values,norm="forward")
    f=coeff.copy()
    f[0]=0.
    f[1:]/=1j*m[1:]
    ang=circle(n)
    A=lambda u: np.real(np.exp(1j*u[:,None]*m)@f)
    return coeff[0].real*delta+A(ang+delta)-A(ang)


def section(f,rho,nr,panels,turns=2):
    nt=len(rho)
    u=circle(nt)
    k=f.zratio
    nodes,weights=leggauss(nr)
    t=.5*(nodes+1)
    lengths=np.r_[t,1.][:,None]*rho[None,:]
    R=np.r_[f.axis+(lengths*np.cos(u)).ravel(),f.axis]
    Z=np.r_[(k*lengths*np.sin(u)).ravel(),0.]
    inner=slice(0,nr*nt)
    edge=slice(nr*nt,(nr+1)*nt)
    save={}
    data,checks=follow(f,R,Z,panels,turns,save)
    y,g1,g2,v2,ds,bp=data
    samples=save["z"]
    end=samples[:,-1]
    a,b,c,d=save["return_jac"]
    # Physical section quadrature with no use of the actual interior tori.
    dA=(.5*weights*t)[:,None]*(-k)*(rho**2)[None,:]*(T/nt)
    flux=dA.ravel()*bp[inner]
    lr,lz=primitive(f,R,Z)
    er,ez=primitive(f,end.real,-end.imag)
    # Area function on the boundary. The polar radial derivative cancels.
    L0=(lr[edge]*Z[edge]-lz[edge]*(R[edge]-f.axis)) / ((R[edge]-f.axis)**2+Z[edge]**2)
    lam=L0*(-k)*rho**2
    psi=lam.mean()
    if abs(flux.sum()/(T*psi)-1)>1.e-5:
        raise ValueError("Unresolved section flux")
    # Boundary winding in a periodic frame relative to the traced axis.
    skip=panels//32
    points=samples[edge,::skip]-samples[-1,::skip]
    points=points.real-1j*points.imag/k
    diff=np.angle(points[:,1:]*np.conj(points[:,:-1]))
    delta=diff.sum(axis=1)
    sparse=np.angle(points[:,2::2]*np.conj(points[:,:-2:2])).sum(axis=1)
    if np.max(abs(diff))>1.5 or np.max(abs(sparse-delta))>1.e-8:
        raise ValueError("Check winding lift")
    mode=np.fft.fftfreq(nt,1./nt)
    radial=np.real(np.exp(1j*(u+delta)[:,None]*mode)@np.fft.fft(rho,norm="forward"))
    boundary_error=np.max(abs(radial-abs(points[:,-1])))/np.mean(rho)
    arc=primitive_increment(lam,delta)
    deriv=np.fft.ifft(1j*mode*np.fft.fft(R[edge]-f.axis)).real

    def mean_rotation(gauge):
        # lambda + gauge dR. The integral sees both the return Jacobian
        # and the additive endpoint correction on the lifted boundary arc.
        arc_g=arc+gauge*(end[edge].real-R[edge])
        circ=T*np.mean((lam+gauge*deriv)*arc_g)
        pullR=a*(er+gauge)+c*ez
        pullZ=b*(er+gauge)+d*ez
        # In clockwise (R,Z), omega = B_phi dZ wedge dR.
        wedge=dA.ravel()@(pullZ*(lr+gauge)-pullR*lz)[inner]
        return (circ-wedge)/((T*psi)**2*turns), circ/((T*psi)**2*turns), wedge/((T*psi)**2*turns)
    rot,term1,term2=mean_rotation(0.)
    rot2=mean_rotation(.5*psi/np.mean(rho))[0]
    # Quadratic statement of target.md using the local radial primitive.
    ds[:,1:-1:2]*=4
    ds[:,2:-1:2]*=2
    ds/=3
    dot=lambda x,y:np.sum(ds*x*y,axis=1)
    aa,bb=dot(g1,g1),dot(g2,g2)
    ortho=dot(g1,g2)/aa
    h=g2-g1*ortho[:,None]
    hh=dot(h,h)
    rank=np.min(hh/bb)
    if not np.isfinite(rank) or rank<1.e-8:
        raise ValueError(f"Lost column rank {rank}")
    pz=-dot(h,y)/hh
    pr=-dot(g1,y)/aa-ortho*pz
    resid=y+g1*pr[:,None]+g2*pz[:,None]
    J=flux@np.sum(ds*v2,axis=1)[inner]
    Q=flux@(lr**2/aa+(lz-ortho*lr)**2/hh)[inner]
    L=np.sqrt((flux@dot(resid,resid)[inner])/J)
    sens=np.pi*psi**2/np.sqrt(J*Q)
    shift=flux@(lr*pr+lz*pz)[inner]/(np.pi*psi**2)
    face=flux.sum()/(T*psi)
    return dict(nt=nt,nr=nr,panels=panels,psi=psi,fluxrel=face-1,closure=boundary_error,
                maxstep=np.max(abs(diff)),stepcheck=np.max(abs(sparse-delta)),
                mean_iota=rot,rotation_gauge_check=rot2-rot,boundary_term=term1,area_term=term2,
                d=shift,N=shift+rot,sigma=sens,J=J,L=L,rank=rank,checks=checks)


def reference(field,edge,psi,n=6):
    z,w=leggauss(n)
    s=(1+z)/2
    rings=[field.solve(flux=t*psi,prev=edge) for t in s]
    q=[field.analyze(*torus,projections=True,winding=True) for torus in rings]
    rot=np.dot(w*s,[u["iota"] for u in q])
    norm=.5*w*np.array([u["projection"]["scale"]**2 for u in q])
    vol=lambda key: np.sqrt((norm@np.square([u[key] for u in q]))/norm.sum())
    return dict(iota=rot,E=vol("E"),wrong=vol("second_E"),psi=psi,
                J=2*(T**2)*psi*norm.sum(),n=n)


def trial(kernel,config,name,psi):
    grid=[]
    for fine,nt,nr,panels in config:
        field=tr.Field(name,kernel,bool(fine))
        edge=field.solve(launch=field.edge)
        p=field.solve(flux=psi,prev=edge)[0]
        # From here until appending, only use the curve and the physical field.
        rho=outline(field,p,nt)
        d=section(field,rho,nr,panels)
        grid.append(d)
        print(name,nt,nr,panels,"mean rot=%.12g N=%.10g gauge=%.2g closure=%.2g"%
              (d["mean_iota"],d["N"],d["rotation_gauge_check"],d["closure"]),flush=True)
    ref=reference(field,edge,psi)
    target=field.helicity
    other=0 if target else field.nfp
    for row in grid:
        fn=lambda h: np.hypot(row["L"],row["sigma"]*(row["N"]-h))
        row.update(ratio=fn(target)/ref["E"],wrong_ratio=fn(other)/ref["wrong"],
                   retained=row["L"]/ref["E"],rotation_difference=row["mean_iota"]-ref["iota"],
                   J_difference=row["J"]/ref["J"]-1,N_difference=row["N"]-target)
    return dict(case=name,ref=ref,grid=grid,target=target,other=other)


def summary(data):
    print("case Eref L/E ratio wrong_ratio N_difference rotation_difference gauge closure")
    for d in data:
        q=d["grid"][-1]
        print(d["case"],"%.5g"%d["ref"]["E"],*(f"{q[k]:.8g}" for k in ["retained","ratio",
              "wrong_ratio","N_difference","rotation_difference","rotation_gauge_check","closure"]))
    for group in zip(*(d["grid"] for d in data),strict=True):
        print("grid",group[0]["nt"],group[0]["nr"],group[0]["panels"])
        for k in ["rotation_difference","rotation_gauge_check","closure","fluxrel","J_difference","stepcheck",
                  "maxstep","rank","retained","ratio","wrong_ratio","N_difference","area_term"]:
            vec=np.array([q[k] for q in group])
            print(k,min(vec),max(vec))
        print("det_error",max(q["checks"]["det_error"] for q in group))
        print("psi rel",max(abs(q["psi"]/d["ref"]["psi"]-1) for q,d in zip(group,data,strict=True)))
    if len(data[0]["grid"])>1:
        for key in ["L","ratio","wrong_ratio","mean_iota","d","sigma"]:
            print("max relative change last two grids",key,max(abs(d["grid"][-2][key]/d["grid"][-1][key]-1) for d in data))
    print("DONE action summaries",len(data))


def main():
    p=argparse.ArgumentParser()
    p.add_argument("cases",nargs="*",default=list(tr.CASES))
    p.add_argument("--out",default="action.json")
    p.add_argument("--summary",action="store_true")
    p.add_argument("--grid",nargs=4,type=int,action="append")
    args=p.parse_args()
    path=tr.HERE/args.out
    if path.parent!=tr.HERE or path.suffix!=".json":
        raise ValueError("JSON in lane")
    if args.summary:
        summary(json.loads(path.read_text()))
        return
    grids=args.grid or [(0,16,6,256),(1,32,9,448)]
    kernel=tr.library()
    record={q["case"]:q["rows"][-1]["psi"] for q in json.loads((tr.HERE/"moment.json").read_text())}
    results=[trial(kernel,grids,case,record[case]) for case in args.cases]
    path.write_text(json.dumps(results,indent=1,allow_nan=False)+"\n")
    print("DONE",len(results),"fields",len(grids),"grids")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

