"""Source response basis and regular-well checks for redesign.md."""
from __future__ import annotations

import copy
import json
import sys
import traceback

import trace as tr
import numpy as np
from scipy.linalg import eigh

import bounce
from decision import flux


TRAIN=(.25,.60,.90)
HOLD=(.185,.41,.74,.98)
WIDER=(.09,.91)


def initial(key,library,fine):
    data={d["case"]:d for d in json.loads((tr.HERE/"pilot.json").read_text())}
    f=tr.Field(key,library,fine)
    if f.digest!=data[key]["sha256"]:
        raise ValueError("Input digest changed")
    edge=flux(data,key)
    seed=f.solve(launch=f.edge)
    boundary=f.solve(flux=edge,prev=seed)
    return f,boundary


def field_map(f,boundary,nr=16,nt=24):
    """Derivative of B divided by fixed |Bref| on original core boundary.
    Match the actual stellarator-symmetric source operations in trace.Field.
    No normalization by the number of components, so the vector norm counts.
    """
    phi=np.pi/f.nfp*(np.arange(nt)+.5)/nt
    p=boundary[0]
    j=np.arange(1,f.order+1)
    ang=np.outer(2*np.pi*np.arange(nr)/nr,j)
    R0=p[0]+np.cos(ang)@p[1:f.order+1]
    Z0=np.sin(ang)@p[f.order+1:-1]
    R,Z=f.flow(R0,Z0,grid=np.r_[phi,f.T])[:2,:,:-1]
    blocks=2*f.nfp
    n=f.weight.size//blocks
    mat=[]
    errors=[]
    for i,ph in enumerate(phi):
        cs,sn=np.cos(ph),np.sin(ph)
        x=np.stack([R[:,i]*cs,R[:,i]*sn,Z[:,i]],axis=1)
        vec=f.src[None,:,:]-x[:,None,:]
        inv=np.linalg.norm(vec,axis=2)**(-3)
        grad=(vec*inv[:,:,None]).reshape(nr,blocks,n,3)
        S=(grad[:,::2]-grad[:,1::2]).sum(axis=1)
        B=np.einsum("nsc,s->nc",S,f.weight[:n])
        B+=f.G*np.array([-sn,cs,0])[None,:]/R[:,i,None]
        _,br,bp,bz=f.evaluate(ph,R[:,i],Z[:,i])[:4]
        errors.append(np.max(abs(B-np.stack([cs*br-sn*bp,sn*br+cs*bp,bz],axis=1))))
        S/=np.linalg.norm(B,axis=1)[:,None,None]
        mat.append(S.transpose(0,2,1))
    return np.array(mat).reshape(-1,n)/np.sqrt(nt*nr),float(max(errors))


def basis(f,boundary,ndim):
    A,err=field_map(f,boundary)
    if err>1.e-11:
        raise ValueError("Inconsistent source map")
    n=A.shape[1]
    eig,U=eigh(A.T@A,subset_by_index=(n-ndim-1,n-1))
    scales=np.sqrt(eig[::-1])
    V=U[:,::-1][:,:ndim]/scales[:ndim]
    # Canonical signs for componentwise finite differences.
    V*=np.sign(V[abs(V).argmax(axis=0),np.arange(ndim)])
    AV=A@V
    metric=float(np.max(abs(AV.T@AV-np.eye(ndim))))
    if metric>1.e-8:
        raise ValueError("Source normalization failed")
    return V,dict(orthogonality=metric,field_error=err,scales=scales.tolist())


def modify(f,basis,x):
    new=copy.copy(f)
    new.guess=f.axis
    dc=basis@x
    new.weight=f.weight+np.tile(np.r_[dc,-dc],f.nfp)
    new.axis,new.zratio,new.iota=new.find_axis()
    return new


def preflight():
    lib=tr.library()
    for key in ["QA0","QH0"]:
        f,edge=initial(key,lib,True)
        V,stat=basis(f,edge,32)
        print(key,"edge",edge[1],"transform",f.iota,"source norm",np.linalg.norm(f.weight))
        print("source basis",V.shape,stat)
        print("surface   gap    derivative  size   range   iota   Jerr   E")
        for s in [*TRAIN,*HOLD]:
            ring=f.solve(flux=s*edge[1],prev=edge)
            q=f.analyze(*ring,strengths=True)
            a,d=bounce.data(f,q,WIDER)
            print(s,d["gap"],d["deriv"],d["off_bound"],d["maximum"]-d["minimum"],
                  q["iota"],q["Jerr"],q["E"])
    print("DONE")


if __name__=="__main__":
    try:
        preflight()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
