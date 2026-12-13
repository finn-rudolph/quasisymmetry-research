"""Finite-width mirror-point linear response. See tip.md.
The physical source sensitivities are the optional cache of redesign.py.
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
import time
import traceback

import trace as tr
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq,minimize,nnls
from scipy.special import roots_legendre

from audit import load
from design_input import initial,field_map,TRAIN,WIDER
from orbit import S0,GRIDS,radial_data,sample
from reversal_design import matrices

PI=np.pi


def weights(x):
    # Cardinal quadratics through the three training points in sqrt(s).
    p=np.sqrt(TRAIN)
    return np.array([np.prod([(x-v)/(u-v) for j,v in enumerate(p) if j!=i],axis=0)
                     for i,u in enumerate(p)])


class Basis:
    def __init__(self,ref,field,bound,data,grid,half,tolerance):
        co,w,F,params=radial_data(field,bound,ref,grid,ref.B00)
        self.co=co
        self.s0=S0
        self.disk=(co,w,F,params)
        self.half=half
        self.tol=tolerance
        self.w=w
        self.origin=params[2]
        self.ix=params[3]
        self.rpowers=np.arange(len(w))
        self.m=ref.m
        self.pos=ref.k>0
        self.k=ref.P*ref.k[self.pos]
        self.p=co[:,:,co.shape[2]//2]
        self.px=self.p[1:]*self.rpowers[1:,None]
        self.w0=((np.sqrt(S0)-self.origin)*self.ix)**self.rpowers@w
        self.eta=.04*abs(ref.w)/np.sqrt(ref.depth)
        self.base=self.field(S0,0.)[0]
        self.depth=self.field(S0,PI)[0]-self.base
        self.period=4*PI/(abs(self.w0)*np.sqrt(self.depth))
        self.z,self.qw=roots_legendre(half)
        scale=[]
        for i,s in enumerate(TRAIN):
            loc=field.solve(flux=s*bound[1],prev=bound)
            from precession import Surface,SIZES
            obs=Surface(field,loc,bound[1],SIZES["base"])
            if obs.flip!=ref.flip or np.max(abs(obs.c[:,self.pos]-data["c"][i,:,:,0]))>2.e-11:
                raise ValueError("Origin or reference perturbations changed")
            scale.append(obs.B00/ref.B00)
        self.pert=np.array(scale)[:,None,None,None]*data["c"]

    def retarget(self,s,ratio):
        # One geometry and radial response basis, many reference orbits.
        other=copy.copy(self)
        other.s0=s
        other.eta=self.eta*ratio
        other.base,_,_,other.w0=self.field(s,0.)
        other.depth=self.field(s,PI)[0]-other.base
        other.period=4*PI/(abs(other.w0)*np.sqrt(other.depth))
        return other

    def field(self,s,t):
        r=np.sqrt(s)
        x=(r-self.origin)*self.ix
        xp=x**self.rpowers
        mt=self.m*t
        c=np.cos(mt)
        p=xp@self.p
        b=p@c
        bs=(xp[:-1]@self.px)@c*(.5*self.ix/r)
        bt=-p@(self.m*np.sin(mt))
        return b,bs,bt,xp@self.w

    def trajectory(self,q):
        y=self.base+q*self.depth
        left=brentq(lambda t:self.field(self.s0,t)[0]-y,-PI,0.,xtol=2.e-15)
        def rhs(tau,a):
            s,t,phi,xi=a
            B,Bs,Bt,w=self.field(s,t)
            A=self.eta*(xi*xi/B+.5/y)
            return [-A*Bt,w*xi*B+A*Bs,xi*B,-.5*B*w*Bt/y]
        def event(tau,a):
            return a[3]
        event.terminal=3 # include the initial mirror.
        sol=solve_ivp(rhs,[0.,2.6*self.period],[self.s0,left,0.,0.],rtol=self.tol,
                      atol=self.tol*.01,events=event,dense_output=True,method="DOP853",
                      max_step=self.period/20.)
        if not sol.success or len(sol.t_events[0])!=3:
            raise ValueError("Unresolved projected bounce")
        mirrors=sol.y_events[0]
        err=max(abs(mirrors[:,0]-self.s0))
        if err>1.e-7 or mirrors[1,1]<=0. or abs(mirrors[2,1]-left)>1.e-7:
            raise ValueError("Projection periodicity check failed")
        return y,sol,err

    def features(self,q,full=False):
        y,sol,mirror=self.trajectory(q)
        times=sol.t_events[0]
        shifts=sol.y_events[0][:,2]
        spans=np.diff(times)
        tau=times[:-1,None]+.5*spans[:,None]*(self.z+1)
        s,t,phi,xi=sol.sol(tau.ravel())
        if s.min()<=min(TRAIN) or s.max()>=max(TRAIN) or np.max(abs(t))>=PI:
            raise ValueError("Reference outside training bracket or well")
        r=np.sqrt(s)
        radial=((r[:,None]-self.origin)*self.ix)**self.rpowers
        phase=np.exp(1j*np.outer(t,self.m))
        B=np.sum((radial@self.p)*phase.real,axis=1)
        energy=np.max(abs(xi*xi+B/y-1.))
        if energy>1.e-7:
            raise ValueError("Bounce energy error")
        A=xi*xi/B+.5/y
        wt=(.5*spans[:,None]*self.qw).ravel()*A
        phi_modes=np.exp(1j*np.outer(phi,self.k))
        def block(c):
            # Integrals against all 3 radial functions at once.
            L=radial[c].T if full else weights(r[c])
            B=(phase[c][None,:,:]*(L*wt[c])[:,:,None]).transpose(0,2,1)
            W=B@phi_modes[c]
            matrix=self.co[:,:,self.pos,None] if full else self.pert
            return np.einsum("rmk,rmkd->kd",W,matrix,optimize=False)
        a=block(slice(0,self.half))
        b=a+block(slice(self.half,None))
        factor=(1j*self.eta/self.w0)*self.k[:,None]
        info=np.array([s.min(),s.max(),mirror,energy,times[-1],shifts[-1]])
        return a*factor,b*factor,shifts[-1],info


def quadratic(a,b,delta,k,n):
    z=np.exp(1j*k*delta)
    ph=np.ones_like(z)
    s=np.zeros_like(z)
    cross=np.zeros_like(z)
    diag=np.zeros(z.shape)
    for _ in range(n):
        cross+=np.conj(ph)*s
        diag+=abs(s)**2
        s+=ph
        diag+=abs(s)**2
        ph*=z
    h=a.conj().T@((cross/n)[:,None]*b)
    G=a.conj().T@a+b.conj().T@((diag/n)[:,None]*b)+h+h.conj().T
    return .5*(G.real+G.real.T)


def fit(basis,nq,counts):
    x,wt=roots_legendre(nq)
    q=WIDER[0]+.5*(WIDER[1]-WIDER[0])*(x+1.)
    sums={n:0. for n in counts}
    inputs=[]
    for i,z in enumerate(q):
        a,b,d,info=basis.features(z)
        for n in counts:
            sums[n]+=.5*wt[i]*quadratic(a,b,d,basis.k,n)
        inputs.append(info)
        if (i+1)%32==0:
            print("pitch",i+1,"of",nq,flush=True)
    vals=np.array(inputs)
    ranges=dict(smin=vals[:,0].min(),smax=vals[:,1].max(),mirror=vals[:,2].max(),
                energy=vals[:,3].max(),period=[vals[:,4].min(),vals[:,4].max()],
                advance=[vals[:,5].min(),vals[:,5].max()])
    return sums,ranges


def constrained(G,data,joint,caps):
    radius=joint["radius"]
    Q=data["Q"]
    T=np.zeros((Q.shape[0]+1,Q.shape[1]+1))
    T[0,0]=1.
    T[1:,1:]=radius*Q
    init=Q.T@joint["coeff"]/radius
    F=T.T@G@T/G[0,0]
    F=.5*(F+F.T)
    ev=np.linalg.eigvalsh(F)
    if ev[0]<-1.e-11*ev[-1]:
        raise ValueError("Indefinite tip form")
    def fun(x):
        y=np.r_[1.,x]
        return y@F@y,2*(F@y)[1:]
    ball=np.eye(len(init)+1)
    ball[0,0]=0.
    lim=[ball]
    if caps:
        for k in ["E","response"]:
            B=T.T@data["gram_"+k]@T/(1.10*joint["pred"][k])**2
            lim.append(.5*(B+B.T))
    lim=np.stack(lim)
    def g(x):
        y=np.r_[1.,x]
        return np.einsum("i,kij,j->k",y,lim,y)-1.
    def dg(x):
        return 2*(lim@np.r_[1.,x])[:,1:]
    safe=.99995*init
    assert max(g(safe))<0
    result=minimize(fun,safe,method="SLSQP",jac=True,
                    constraints={"type":"ineq","fun":lambda x:-g(x),"jac":lambda x:-dg(x)},
                    options={"maxiter":500,"ftol":5.e-14})
    x=result.x
    if not np.all(np.isfinite(x)) or max(g(x))>1.e-7:
        raise ValueError("Infeasible tip proposal")
    if max(g(x))>0.:
        lo,hi=0.,1.
        for _ in range(55):
            t=.5*(lo+hi)
            if max(g(x*(1.-t)+safe*t))<=0.:
                hi=t
            else:
                lo=t
        x=x*(1-hi)+safe*hi
    p,grad=fun(x)
    active=g(x)>-1.e-6
    lam=np.zeros(len(lim))
    if np.any(active):
        lam[active]=nnls(dg(x)[active].T,-grad)[0]
    deriv=grad+lam@dg(x)
    gap=deriv@x+np.linalg.norm(deriv)-lam@g(x)
    log=dict(value=p,residuals=g(x).tolist(),multipliers=lam.tolist(),gap=gap,
             eigenvalues=[ev[0],ev[-1]],iterations=int(result.nit),message=str(result.message))
    if p<=0 or gap>1.e-5 or max(g(x))>5.e-12:
        print(log)
        raise ValueError("Optimizer gap or feasibility failure")
    return radius*Q@x,log


def result(case,lib,args):
    start=time.perf_counter()
    key=case["key"]
    data=matrices(case)
    f,bound=initial(key,lib,True)
    dense,error=field_map(f,bound,31,47)
    ref=sample(f,bound)
    basis=Basis(ref,f,bound,data,GRIDS[args.grid],args.half,args.tol)
    print(key,"width",basis.eta,"reference",basis.w0,basis.depth,
          "setup",time.perf_counter()-start,flush=True)
    counts=sorted({1,4,8,16,32,args.turns})
    mats,stats=fit(basis,args.nq,counts)
    print(key,"projected checks",stats,"time",time.perf_counter()-start,flush=True)
    G=mats[args.turns]
    def cost(x):
        v=np.r_[1.,x]
        return {n:float(np.sqrt(v@H@v)) for n,H in mats.items()}
    joint=next(d for d in case["rows"] if d["budget"]==2 and d["score"]=="joint")
    rows=[]
    for tag in ["tip","tipcap"]:
        x,quality=constrained(G,data,joint,tag=="tipcap")
        dc=data["V"]@x
        y=np.r_[1.,x]
        pred={k[5:]:np.sqrt(y@H@y) for k,H in data.items() if k.startswith("gram_")}
        row=dict(score=tag,budget=2.,radius=joint["radius"],source=dc.tolist(),coeff=x.tolist(),
                 solver=quality,pred=pred,length=np.linalg.norm(x),dense_length=np.linalg.norm(dense@dc),
                 linear=(data["params"][:,1:]@x).tolist(),tip=cost(x))
        print(key,tag,"tip",row["tip"],"E",pred["E"],"D",pred["response"],
              "gap",quality["gap"],"residuals",quality["residuals"],flush=True)
        rows.append(row)
    existing=next(v for v in load("restored_steps") if v["key"]==key)
    others={d["score"]:cost(d["coeff"]) for d in existing["rows"]}
    origin=cost(np.zeros(len(data["V"][0])))
    print(key,"elapsed",time.perf_counter()-start,"start",origin,flush=True)
    return dict(key=key,edge=case["edge"],source_hash=case["source_hash"],projection=args.grid,
                nq=args.nq,half=args.half,tol=args.tol,turns=args.turns,eta=basis.eta,normal=ref.B00,
                start=origin,existing=others,ranges=stats,rows=rows)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--nq",type=int,default=96)
    p.add_argument("--half",type=int,default=512)
    p.add_argument("--grid",choices=GRIDS,default="base")
    p.add_argument("--tol",type=float,default=1.e-10)
    p.add_argument("--turns",type=int,default=32)
    p.add_argument("--keys",nargs="+",default=["QA0","QH0"])
    p.add_argument("--out",default="tip_steps.json")
    args=p.parse_args()
    path=tr.HERE/args.out
    if path.parent!=tr.HERE or path.suffix!=".json":
        raise ValueError("Lane JSON only")
    lib=tr.library()
    cases=load("redesign_steps_fine")
    print("params",vars(args),flush=True)
    data=[result(next(v for v in cases if v["key"]==key),lib,args) for key in args.keys]
    path.write_text(json.dumps(data,indent=1,allow_nan=False)+"\n")
    print("DONE",len(data),"fields",sum(len(c["rows"]) for c in data),"proposals")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

