"""Continuation imposing return and prescribed Frenet monodromy."""
import argparse
import json
from pathlib import Path
import ctypes
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares,root
from shooting import circle_seed,defects,dbl

slib=ctypes.CDLL(str(Path(__file__).with_name('spatial.so').resolve()))
slib.frameflow.argtypes=[dbl,dbl,ctypes.c_double,ctypes.c_int,dbl]
slib.frhs.argtypes=[dbl,dbl,dbl]
def half(z,par,h,n):
    Y=np.empty(18)
    ok=slib.frameflow(np.ascontiguousarray(z),np.ascontiguousarray(par),h,n,Y)
    if not ok:return None
    return Y
def closure_tests(Y):
    n0=np.array([0.,1.,0.]);N=Y[9:12];pos=Y[15:18]
    return N[1],pos@np.cross(n0,N)
def ref(z,par,h,nout=257,tol=1e-12):
    ini=np.r_[z,np.eye(3).ravel(),np.zeros(3)]
    def fun(t,Y):
        dY=np.empty(18)
        if not slib.frhs(np.ascontiguousarray(Y),par,dY):raise ValueError('chart')
        return dY
    out=solve_ivp(fun,[0,h],ini,rtol=tol,atol=tol*.02,method='DOP853',t_eval=np.linspace(0,h,nout))
    if not out.success:raise ValueError(out.message)
    return out.y.T

def circular(params,n=640):
    v,gap=np.exp(params)
    z,p,h=circle_seed(v,v+gap,1)
    return half(z[0],p,h,n)
def anchor(turn,guess,sgn=1):
    target=sgn*np.cos(np.pi*turn)
    def fun(z):
        X=circular(z)
        if X is None:return [1000,1000]
        dot,dr=closure_tests(X)
        return [dot-target,dr]
    r=least_squares(fun,np.log(guess),bounds=(np.log([.035,.03]),np.log([2,2.])),xtol=1e-13,gtol=1e-13,ftol=1e-13,max_nfev=90)
    v,gap=np.exp(r.x);z,p,h=circle_seed(v,v+gap,1)
    return np.r_[v,np.log(h),z[0,4],p[2],p[3],p[0]],np.linalg.norm(r.fun)

def orbit(params,n=640):
    v,L,S,g,c,a=params
    z=np.array([1.,0.,0.,v,S,0.]);p=np.array([a,0.,g,c])
    return z,p,np.exp(L),half(z,p,np.exp(L),n)
def solve(parameters,target,a=None,n=640,prev=None,tan=None,step=None):
    """Shooting with a fixed a or a pseudo-arclength border in scaled coordinates."""
    ini=parameters.copy()
    if a is not None:ini[-1]=a
    scales=np.maximum(abs(ini),[.1,.7,.1,.03,.03,.02])
    def fun(v):
        P=(v*scales if a is None else np.r_[v*scales[:-1],a])
        z,p,h,Y=orbit(P,n)
        if Y is None:return np.full(len(v),1000.)
        dot,dr=closure_tests(Y)
        ret=np.r_[Y[1]/max(1.,h*P[0]),Y[2],Y[5],dot-target,dr/max(1.,h)]
        if a is None:ret=np.r_[ret,np.dot((P-prev)/step[1],tan)-step[0]]
        return ret
    lo=np.r_[.045,np.log(.35),-3.,-6.,-6.,-2.]
    hi=np.r_[2.,np.log(24.),15.,8.,8.,2.]
    k=6 if a is None else 5
    r=least_squares(fun,ini[:k]/scales[:k],bounds=(lo[:k]/scales[:k],hi[:k]/scales[:k]),
                    xtol=1e-12,ftol=1e-12,gtol=1e-12,max_nfev=80)
    P=(r.x*scales if a is None else np.r_[r.x*scales[:-1],a])
    return P,max(abs(r.fun))

def summarize(P,turn,sgn,idx):
    z,p,h,_=orbit(P)
    O=ref(z,p,h)
    dot,dr=closure_tests(O[-1]);ds=defects(O[:,:6],p)
    ob=ds[:,0]/4
    R=(O[:,2:4]**2).sum(axis=1)
    theta=np.linspace(0,np.pi,len(O))
    co=[2*np.trapezoid(ob*np.cos(j*theta),theta)/np.pi for j in range(1,5)]
    return dict(idx=idx,p=P.tolist(),turn=turn,sgn=sgn,
        section=max(abs(O[-1,[1,2,5]])),dotmiss=abs(dot-sgn*np.cos(np.pi*turn)),
        triple=dr,spread=np.ptp(ob),level=np.mean(ob),harm=co,
        im=max(abs(ds[:,1])),Rmin=R.min(),Rmax=R.max(),
        wmin=O[:,0].min(),wmax=O[:,0].max())

def branch(turn,guess,sgn,fp,idx):
    target=sgn*np.cos(np.pi*turn)
    P,err=anchor(turn,guess,sgn)
    if err>1e-7:return
    P,err=solve(P,target,P[-1],n=1024)
    if err>1e-7:return
    fp.write(json.dumps(summarize(P,turn,sgn,[idx,0,0]))+'\n');fp.flush()
    # Continue in either direction; use a scaled pseudo-arclength after the first step.
    for direction in [-1,1]:
        scale=np.maximum(abs(P),[.15,.7,.12,.04,.04,.035])
        P1,err=solve(P,target,a=P[-1]+direction*.009*scale[-1],n=1024)
        if err>2e-8:continue
        P0=P.copy(); ds=.05
        for k in range(1,46):
            fp.write(json.dumps(summarize(P1,turn,sgn,[idx,direction,k]))+'\n');fp.flush()
            T=(P1-P0)/scale;T/=np.linalg.norm(T)
            good=False
            for attempt in range(6):
                pred=P1+ds*scale*T
                try:P2,err=solve(pred,target,n=1024,prev=P1,tan=T,step=(ds,scale))
                except ValueError:err=1
                if err<1e-8 and np.linalg.norm((P2-P1)/scale)<3*ds:
                    good=True;break
                ds*=.5
            if not good or ds<5e-4:break
            P0,P1=P1,P2
            ds=min(.12,ds*1.25)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    args=ap.parse_args()
    # The first circular-family anchor is the supplied 2/7 closed example up to similarity.
    specs=[(2/7,[.24,.18],s) for s in [-1,1]]
    specs += [(turn,[.27,.19],s) for turn in [1/4,1/3,2/5,3/8,1/5] for s in [-1,1]]
    with open(f'runs/closure_{args.shard}.jsonl','w') as fp:
        for i in range(args.shard,len(specs),args.shards):
            branch(*specs[i],fp,i)
