"""Independent integral form of BOTH Case B moments, with the energy law exact.
The solver's independent variable is a loop parameter t, not arclength.
The double-stop chart analytically cancels the vanishing speed factors.
"""
import argparse
import json
import warnings
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

class Geometry:
    def __init__(self,chart,N,n=None,force='dg',weight=1.,fixed_d=None):
        self.chart=chart;self.N=N;self.n=n or max(128,12*N)
        self.force=force;self.weight=weight;self.fixed_d=fixed_d
        self.t=2*np.pi*(np.arange(self.n)+.5)/self.n
        self.freq=np.fft.fftfreq(self.n,1/self.n)
        self.freq[self.n//2]=0 if self.n%2==0 else self.freq[self.n//2]
        self.freq=self.freq[None,:]
        self.invfreq=np.zeros_like(self.freq,dtype=complex)
        np.divide(1,1j*self.freq,out=self.invfreq,where=self.freq!=0)
        self.cs=np.cos(self.t);self.sn=np.sin(self.t)
        cs=np.cos(np.outer(np.arange(1,N+1),self.t))
        sn=np.sin(np.outer(np.arange(1,N+1),self.t))
        self.basis=(np.vstack((sn,cs)) if chart=='regular' else
                    np.vstack((np.ones(self.n),sn,cs[1:])))
        self.nvar=len(self.basis)+2

    def D(self,f):
        return np.fft.ifft(1j*self.freq*np.fft.fft(f,axis=-1),axis=-1).real
    def primitive(self,f):
        return np.fft.ifft(self.invfreq*np.fft.fft(f,axis=-1),axis=-1).real

    def calc(self,co,diagnose=False):
        co=np.atleast_2d(co)
        t=self.t;ct=self.cs;stheta=self.sn
        l,h=co[:,0,None],co[:,1,None]
        z=co[:,2:]@self.basis
        if self.chart=='regular':
            amp=np.exp(h);uc=.25+np.exp(l)
            # l specifies the margin at the lowest height (maximum w).
            u=uc*np.exp(amp*(1+ct));R=1-1/(4*u)
            m=uc*np.exp(amp)*amp*z
            mt=self.D(m);ut=-u*amp*stheta
            st=np.sqrt(mt**2+ut**2)/(2*u*np.sqrt(R))
        else:
            # u=1/4 at both stops. u_t and m_t each carry a factor cos t.
            Q=np.exp(l);q=Q*np.exp(h*ct)
            u=(1+q*ct**2)/4
            U=-q*stheta*(2+h*ct)*.25  # u_t / cos t
            # The unperturbed n=m_t/cos t is the exact geodesic oscillation.
            ubase=(1+Q*ct**2)/4;radius=(1+Q)/4
            B=np.sqrt(Q*(radius+ubase)/4)
            nbase=B-Q**2*stheta**2/(16*B)
            n=nbase+np.sqrt(Q*(1+Q))/4*z
            mt=ct*n;ut=ct*U;m=self.primitive(mt)
            R=q*ct**2/(1+q*ct**2)
            st=np.sqrt(n*n+U*U)*np.sqrt((1+q*ct**2)/q)/(2*u)
        def mean(f):return np.mean(f,axis=1,keepdims=True)
        def center(f):return f-mean(st*f)/mean(st)
        w=1/u
        m=m-mean(m*w*st)/mean(w*st)
        rho2=mean((m*m+u*u)*w*st)/mean(w*st);rho=np.sqrt(rho2)
        x=-ut/(2*u*st);y=mt/(2*u*st)
        dx=self.D(x)/st;dy=self.D(y)/st
        S=x*dy-y*dx+(1+R)*y
        H=2+w*w/16-(dx-2*y*y)**2-(dy+2*y*x)**2
        X=m*w;Y=(m*m+u*u-rho2)*w/2
        def columns(F,G):
            A=center(self.primitive(st*F))
            return center(self.primitive(st*A)),center(m*A+self.primitive(st*G))/rho
        ds,dt=columns(-X,-Y);gs,gt=columns(-Y,rho2*X)
        sh=center(S);th=center(u*H)/rho
        # Small two-column least-squares solve in the quadrature norm.
        # Use SVD on the small matrix, since the straight-path limit can lose rank.
        W=np.sqrt(st/mean(st))
        tar=np.concatenate((sh*W,th*W),axis=1)
        mat=np.stack((np.concatenate((ds*W,dt*W),axis=1),
                      np.concatenate((gs*W,gt*W),axis=1)),axis=-1)
        if self.force=='d':mat=mat[:,:,:1]
        if self.force=='g':mat=mat[:,:,1:]
        weights=np.r_[np.ones(self.n),np.full(self.n,self.weight)][None,:]
        if self.fixed_d is None:
            coef=np.linalg.pinv(mat*weights[:,:,None],rcond=1e-12)@(tar*weights)[:,:,None]
        else:
            coef=np.full((len(tar),1,1),self.fixed_d)
        rem=tar-(mat@coef)[:,:,0]
        objective=rem*weights/np.sqrt(self.n)
        if not diagnose:return objective
        d,g=(coef[0,:,0] if self.force=='dg' else
             ([coef[0,0,0],0.] if self.force=='d' else [0.,coef[0,0,0]]))
        F=-d*X-g*Y;G=-d*Y+g*rho2*X
        A=self.D(S)/st
        T=u*H-m*A
        if diagnose=='states':
            return np.column_stack([t,u[0],m[0],st[0],w[0],x[0],y[0],S[0],A[0]]),d,g
        return dict(norm=np.linalg.norm(rem[0])/np.sqrt(self.n),fitnorm=np.linalg.norm(objective),
                    ampS=np.ptp(S),ampT=np.ptp(T),period=2*np.pi*st.mean(),
                    drS=np.max(abs(self.D(A)/st-F)),
                    drT=np.max(abs(self.D(T)/st-G)),
                    d=d,g=g,wmin=w.min(),wmax=w.max(),
                    mspan=np.ptp(m),min_st=st.min(),max_st=st.max(),
                    Rmin=R.min(),Emiss=np.max(abs(x*x+y*y+w/4-1)),
                    primitive_S=max(abs(rem[0,:self.n]/W[0])),
                    primitive_T=max(abs(rem[0,self.n:]/W[0]))*rho.item())

    def solve(self,ini,freeze=(),maxeval=100,amp_bounds=(.12,1.3)):
        idx=np.delete(np.arange(len(ini)),freeze)
        def expand(v):
            V=np.broadcast_to(ini,(*v.shape[:-1],len(ini))).copy()
            V[...,idx]=v
            return V
        def fun(v):return self.calc(expand(v))[0]
        def jac(v):
            eps=1e-6*np.maximum(1,abs(v))
            vv=np.vstack((v,v[None,:]+np.diag(eps)))
            rem=self.calc(expand(vv))
            return ((rem[1:]-rem[0])/eps[:,None]).T
        lo=np.r_[[-4.3,np.log(amp_bounds[0])],np.full(len(ini)-2,-5.)]
        hi=np.r_[[1.8,np.log(amp_bounds[1])],np.full(len(ini)-2,5.)]
        if self.chart=='stops':
            lo[:2]=[-2.3,-.75];hi[:2]=[2.3,.75]
        sol=least_squares(fun,ini[idx],jac=jac,bounds=(lo[idx],hi[idx]),
                          x_scale='jac',max_nfev=maxeval,ftol=1e-11,xtol=1e-11,gtol=1e-11)
        return expand(sol.x),sol

def prolong(v,old,new):
    out=np.zeros(new.nvar);out[:2]=v[:2]
    a,b=old.N,new.N
    if old.chart=='regular':
        out[2:2+a]=v[2:2+a];out[2+b:2+b+a]=v[2+a:]
    else:
        out[2:3+a]=v[2:3+a];out[3+b:3+b+a-1]=v[3+a:]
    return out

def one(i,chart,fp):
    rng=np.random.default_rng(44090+i+int(chart=='regular')*19923)
    force=['dg','d','g'][i%3]
    old=Geometry(chart,4,force=force)
    v=np.zeros(old.nvar)
    if chart=='regular':
        v[:2]=np.log([rng.uniform(.06,1.4),rng.uniform(.17,1.)])
        v[2]=rng.uniform(.55,1.6)
        v[3:]=rng.normal(size=len(v)-3)*.14
    else:
        v[0]=np.log(rng.uniform(.18,5.5))
        if i%4:
            v[1]=rng.uniform(-.4,.4)
            v[2:]=rng.normal(size=len(v)-2)*.17
    fix=[0,1] if i%4==0 else ([0] if i%4==1 else ([1] if i%4==2 else []))
    # Some regular runs fix the first horizontal harmonic to preserve orbit width.
    if chart=='regular' and i%2==0:fix=fix+[2]
    for N in (4,8,14):
        inst=Geometry(chart,N,force=force)
        if N!=old.N:v=prolong(v,old,inst)
        pre=inst.calc(v,True)
        v,r=inst.solve(v,freeze=fix,maxeval=100)
        finer=Geometry(chart,N,512,force)
        met=finer.calc(v,True)
        fp.write(json.dumps(dict(idx=i,chart=chart,force=force,fix=fix,N=N,ini_norm=pre['norm'],
                     nfev=r.nfev,mesh_norm=np.linalg.norm(r.fun),v=v.tolist(),**met))+'\n');fp.flush()
        old=inst

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('chart',choices=['regular','stops'])
    ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    ap.add_argument('--count',type=int,default=48)
    args=ap.parse_args(); warnings.filterwarnings('ignore',category=RuntimeWarning)
    Path('runs').mkdir(exist_ok=True)
    with open(f'runs/geom_{args.chart}_{args.shard}.jsonl','w') as fp:
        for i in range(args.shard,args.count,args.shards):
            try:one(i,args.chart,fp)
            except (ValueError,np.linalg.LinAlgError) as e:
                fp.write(json.dumps(dict(idx=i,error=str(e)))+'\n')
