"""Target-specific correction to the trajectory screen. See target.md."""
from __future__ import annotations

import argparse
import json
import sys
import traceback

import trace as tr
import numpy as np
from decision import TRAIN,WG
from prescreen import follow,seeds,T


def primitive(f,R,Z):
    # Radial homotopy on the geometric section, in physical (R,Z) coordinates.
    dR=R-f.axis
    phi=f.evaluate(0.,f.axis+f.y[:,None]*dR,f.y[:,None]*Z)[2]
    density=(f.weights*f.y)@phi
    return density*Z,-density*dR


def winding(save,weights,nt,nfp,turns):
    # Pair two disjoint and interlaced sets of angles. No coincident samples.
    z=save["z"]
    if nt%2 or len(weights)%nt:
        raise ValueError("Require an even angular grid")
    n=(z.shape[1]-1)//(nfp*turns)
    # Use 16 and 32 (or more) subintervals per period.
    skip=max(1,n//32)
    index=np.unique(np.r_[np.arange(0,z.shape[1],skip), z.shape[1]-1])
    if len(index)%2==0:
        index=np.r_[index[:-2],index[-1]]
    points=z[:,index]
    left,right=points[::2],points[1::2]
    delta=left[:,None,:]-right[None,:,:]
    if np.min(abs(delta))<=1.e-11:
        raise ValueError("Coincident samples in winding")
    def turns_per_pair(values):
        increments=np.angle(values[:,:,1:]*values[:,:,:-1].conj())
        return increments.sum(axis=-1)/(T*turns),np.max(abs(increments))
    A,ma=turns_per_pair(delta)
    B,mb=turns_per_pair(delta[:,:,::2])
    if ma>1.5 or np.max(abs(A-B))>1.e-7:
        raise ValueError(f"Unresolved pair winding {ma:.4g} {mb:.4g}")
    wl,wr=weights[::2],weights[1::2]
    return dict(winding=float(wl@A@wr/(wl.sum()*wr.sum())),maxstep=ma,
                winding_check=np.max(abs(A-B)))


def moment(f,psi,nt,panels,positions,actual=None,turns=2):
    R,Z=positions
    save={}
    (y,a,b,v2,ds,bp),checks=follow(f,R,Z,panels,turns,save)
    # Simpson in geometric longitude. ds includes the Jacobian and step.
    if (ds.shape[1]-1)%2:
        raise ValueError("Even number of panels required")
    ds[:,1:-1:2]*=4
    ds[:,2:-1:2]*=2
    ds/=3
    dot=lambda c,d:np.sum(ds*c*d,axis=1)
    aa,bb=dot(a,a),dot(b,b)
    k=dot(a,b)/aa
    bx=b-k[:,None]*a
    dd=dot(bx,bx)
    rank=np.min(dd/bb)
    if not np.isfinite(rank) or rank<1.e-8:
        raise ValueError(f"Rank check {rank}")
    pz=-dot(bx,y)/dd
    pr=-dot(a,y)/aa-k*pz
    r=y+a*pr[:,None]+b*pz[:,None]
    flux=T*psi*np.repeat(WG,nt)/nt
    if actual is None:
        center=f.evaluate(0.,np.array([f.axis]),np.zeros(1))[2,0]
        flux*=bp/center
    J=flux@np.sum(ds*v2,axis=1)
    L=np.sqrt((flux@dot(r,r))/J)
    lr,lz=primitive(f,R,Z)
    Q=flux@(lr**2/aa+(lz-k*lr)**2/dd)
    shift=lambda vr,vz: (flux@(lr*vr+lz*vz))/(np.pi*psi**2)
    d=shift(pr,pz)
    sigma=np.pi*psi**2/np.sqrt(J*Q)
    pair=winding(save,flux,nt,f.nfp,turns)
    out=dict(rank=rank,d=d,L=L,sigma=sigma,J=J,
             flux_defect=flux.sum()/(T*psi)-1,**pair,checks=checks)
    if actual is not None:
        Rt,Zt,iota=actual
        out["iota_bar"]=np.sum(2*WG*TRAIN**2*iota)
        for target,key in [(f.helicity,"match"),(0 if f.helicity else f.nfp,"wrong")]:
            speed=target-np.repeat(iota,nt)
            u,v=speed*Rt,speed*Zt
            err=y+a*u[:,None]+b*v[:,None]
            E=np.sqrt((flux@dot(err,err))/J)
            hc=aa*(u-pr+k*(v-pz))**2+dd*(v-pz)**2
            estimate=np.sqrt(L**2+flux@hc/J)
            signed=shift(u,v)
            out[key]=dict(E=E,normal_eq_rel=abs(estimate/E-1),
                          mean_defect=abs(signed-(target-out["iota_bar"])),
                          cs_ratio=np.hypot(L,sigma*(signed-d))/E)
    if not np.all(np.isfinite([d,L,sigma,J,rank])):
        raise ValueError("Unresolved moment")
    return out


def test(field,nt,panels,psi):
    edge=field.solve(launch=field.edge)
    rings=[field.solve(flux=x*x*psi,prev=edge) for x in TRAIN]
    records=[field.analyze(*ring,projections=True,winding=True) for ring in rings]
    iota=np.array([q["iota"] for q in records])
    a=np.stack([ring[0] for ring in rings]).T
    _,_,r,z,rt,zt=field.space(nt)
    get=lambda matrix: (matrix@a).T.flatten()
    R,Z,Rt,Zt=map(get,[r,z,rt,zt])
    proper=moment(field,psi,nt,panels,[R,Z],(Rt,Zt,iota))
    proxy=moment(field,psi,nt,panels,seeds(field,psi,nt,0.)[:2,:3*nt])
    norm=WG*np.square([q["projection"]["scale"] for q in records])
    vol=lambda key:np.sqrt((norm@np.square([q[key] for q in records]))/norm.sum())
    N=field.helicity
    other=field.nfp if N==0 else 0
    ref=vol("E")
    wrong=vol("second_E")
    result=dict(N=N,other=other,nt=nt,panels=panels,psi=psi,iota0=field.iota,
                iota=iota.tolist(),iota_bar=proper["iota_bar"],width=.05,E=ref,Ewrong=wrong,
                Jref=(T**2)*2*psi*norm.sum(),proper=proper,proxy=proxy)
    if np.max(abs(iota-field.iota))>result["width"]:
        raise ValueError("Transform interval failure at a tested surface")
    for experiment in (proper,proxy):
        L,d,sigma=(experiment[k] for k in ("L","d","sigma"))
        modes={"profile":result["iota_bar"], "pair":experiment["winding"], "band":field.iota}
        for key,estimate in modes.items():
            width=result["width"] if key=="band" else 0.
            score=lambda n:np.hypot(L,sigma*max(0.,abs(n-d-estimate)-width))
            experiment[key]=dict(helicity=estimate+d,match_ratio=score(N)/ref,wrong_ratio=score(other)/wrong)
    return result


def summarize(data):
    print("Case, L/E, true-transform ratio, pair ratio, band ratio, "
          "wrong L/Ewrong, wrong profile, pair, band, delta-N(profile), delta-N(pair)")
    for arm in ["proper","proxy"]:
        print("\n",arm)
        for b in data:
            q=b["rows"][-1]
            d=q[arm]
            print(b["case"],*(f"{v:.6g}" for v in [d["L"]/q["E"],
                  *(d[k]["match_ratio"] for k in ["profile","pair","band"]),
                  d["L"]/q["Ewrong"],*(d[k]["wrong_ratio"] for k in ["profile","pair","band"]),
                  d["profile"]["helicity"]-q["N"],d["pair"]["helicity"]-q["N"]]))
        for r in [0,1]:
            qs=[b["rows"][r] for b in data]
            ds=[q[arm] for q in qs]
            maxdiff=lambda fun:max(abs(fun(q,d)) for q,d in zip(qs,ds,strict=True))
            print("grid",r,"nu",qs[0]["nt"],"panels",qs[0]["panels"])
            for key,func in {
                "deltaN_band_center":lambda q,d:q["iota0"]+d["d"]-q["N"],
                "winding_iota_bar":lambda q,d:d["winding"]-q["iota_bar"],
                "max sampled shear shift":lambda q,d:np.max(abs(np.array(q["iota"])-q["iota0"])),
                "Jrel":lambda q,d:d["J"]/q["Jref"]-1,
                "flux_defect":lambda q,d:d["flux_defect"],
                "maxstep":lambda q,d:d["maxstep"],
                "winding_check":lambda q,d:d["winding_check"],
                "variational_det":lambda q,d:d["checks"]["det_error"]
            }.items():
                print(key,maxdiff(func))
            print("min rank",min(d["rank"] for d in ds))
            if arm=="proper":
                print("geometric trace E discrepancy vs fitted",
                      maxdiff(lambda q,d:d["match"]["E"]/q["E"]-1))
                for key in ["normal_eq_rel","mean_defect","cs_ratio"]:
                    print("max both targets",key,max(d[m][key] for d in ds for m in ["match","wrong"]))
        for k in ["L","sigma","J","d","winding"]:
            print("max relative change",k,max(abs(b["rows"][0][arm][k]/b["rows"][1][arm][k]-1) for b in data))
    print("DONE",len(data),"paired comparisons")


def main():
    p=argparse.ArgumentParser()
    p.add_argument("cases",nargs="*",default=list(tr.CASES))
    p.add_argument("--out",default="moment.json")
    p.add_argument("--summary",action="store_true")
    args=p.parse_args()
    path=tr.HERE/args.out
    if path.parent!=tr.HERE or path.suffix!=".json":
        raise ValueError("JSON in lane")
    if args.summary:
        summarize(json.loads(path.read_text()))
        return
    kernel=tr.library()
    saved={r["case"]:r for r in json.loads((tr.HERE/"pilot.json").read_text())}
    data=[]
    for name in args.cases:
        rows=[]
        psi=next(v["fine"]["psi"] for v in saved[name]["data"] if v["x"]==1.)
        for fine,nt,panels in [(False,16,256),(True,32,448)]:
            field=tr.Field(name,kernel,fine)
            if field.digest!=saved[name]["sha256"]:
                raise ValueError("Source hash mismatch")
            out=test(field,nt,panels,psi)
            print(name,nt,"d=%.8g sigma=%.5g"%(out["proper"]["d"],out["proper"]["sigma"]),
                  "N estimates fitted, ellipse",*(f'{out[k]["pair"]["helicity"]:.6g}' for k in ("proper","proxy")),
                  flush=True)
            rows.append(out)
        data.append(dict(case=name,rows=rows))
    path.write_text(json.dumps(data,indent=1,allow_nan=False)+"\n")
    print("DONE",len(data),"fields, paired trials")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

