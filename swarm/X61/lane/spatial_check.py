"""Independent repeated-period Frenet integration for the rejected high-precision orbit."""
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.spatial.distance import cdist
from closure import ref

def run(nhalf,npts):
    P=list(map(float,json.load(open('runs/precision.json'))['P']))
    y,h,S,g,c,a=P;z=np.array([1.,0.,0.,y,S,0.]);par=np.array([a,0.,g,c])
    out=ref(z,par,h,nhalf+1,tol=4e-14)
    half_profile=out[:,[0,3]].copy();half_profile[:,0]=np.sqrt(half_profile[:,0])
    profile=np.concatenate((half_profile,half_profile[-2::-1]),axis=0)
    kt=CubicSpline(np.linspace(0,2*h,2*nhalf+1),profile,bc_type='periodic')
    def fun(s,Y):
        T,N,B=Y[:9].reshape(3,3);k,t=kt(s%(2*h))
        return np.r_[k*N,-k*T+t*B,-t*N,T]
    L=8*h;sample=np.linspace(0,L,npts+1);ini=np.r_[np.eye(3).ravel(),np.zeros(3)]
    sol=solve_ivp(fun,[0,L],ini,rtol=1.2e-13,atol=1e-14,method='DOP853',t_eval=sample)
    if not sol.success:raise RuntimeError(sol.message)
    pts=sol.y[9:,:-1].T;t=sample[:-1]
    dist=np.inf
    for i in range(0,npts,160):
        diff=abs(t[i:i+160,None]-t[None])
        d=cdist(pts[i:i+160],pts)
        d[np.minimum(diff,L-diff)<.65]=np.inf
        dist=min(dist,d.min())
    print(json.dumps(dict(nhalf=nhalf,npts=npts,length=L,gap=np.linalg.norm(sol.y[9:,-1]),
           frame=np.linalg.norm(sol.y[:9,-1]-ini[:9]),min_nonlocal=dist,
           meshstep=L/npts,maxk=max(half_profile[:,0]),Rmin=np.min(out[:,2]**2+out[:,3]**2),
           Rmax=np.max(out[:,2]**2+out[:,3]**2))))
if __name__=='__main__':
    run(512,4096);run(1024,8192)
