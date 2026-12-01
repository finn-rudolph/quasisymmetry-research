"""Periodic arclength Fourier search in case A, including singular trajectories.
Use periodic primitives of E', J and the real balance (21) from X59.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

class Symmetric:
    def __init__(self,N,n=None):
        self.N=N;self.n=n or max(128,12*N)
        self.t=2*np.pi*np.arange(self.n)/self.n
        order=np.arange(1,N+1)[:,None]
        self.cs=np.cos(order*self.t)
        self.sn=np.sin(order*self.t)
        k=np.fft.fftfreq(self.n,1/self.n)
        if self.n%2==0:k[self.n//2]=0
        self.iw=1j*k
        self.P=np.zeros(self.n,dtype=complex)
        np.divide(1,self.iw,out=self.P,where=k!=0)
        self.r=order.ravel()
        self.nvar=3+2*N
        self.weights=np.ones(3)
    def D(self,f,j=1):
        return np.fft.ifft((self.iw**j)*np.fft.fft(f,axis=-1),axis=-1).real
    def primitive(self,f,j=1):
        return np.fft.ifft((self.P**j)*np.fft.fft(f,axis=-1),axis=-1).real

    def fields(self,v):
        v=np.atleast_2d(v)
        om=np.exp(v[:,0,None]);a=v[:,1,None];g=v[:,2,None]
        W=v[:,3:3+self.N];M=v[:,3+self.N:]
        logw=W@(self.cs-1)
        w=np.exp(logw);u=1/w
        x=-om*((W*self.r)@self.sn)/2
        dx=-om**2*((W*self.r**2)@self.cs)/2
        m=M@self.sn
        y=w*om*((M*self.r)@self.cs)/2
        dy=2*x*y-w*om**2*((M*self.r**2)@self.sn)/2
        R=x*x+y*y;E=R+w/4
        S=x*dy-y*dx+(E+R)*y
        H=2*E**2+w*w/16-(dx-2*y*y)**2-(dy+2*x*y)**2
        q=m*m+u*u;V=a*m
        rest=w*(-g*q/2+3*V*(dy+2*x*y))-a*(3*dx+(x*x-11*y*y)/2)
        c=-rest.mean(axis=1,keepdims=True)/w.mean(axis=1,keepdims=True)
        phi=w*c+rest
        F=3*V**2+1.5*a**2*q+3*a*u*u*(S+2*E*y)
        B0=u*u*(H-2*y*S)
        B1=(2*x*u*u*H+2*u*u*(dy-4*x*y)*S+g*m*q/2-3*c*m
            +u*V*(2*dx-4*x*x+2*y*y+6*E)+a*u*u*(2*dy-6*x*y)-25*V/8)
        return locals()

    def calc(self,v,diagnose=False):
        z=self.fields(v)
        w,m,E,S,c,phi,B0,B1,F,om,a=(z[k] for k in 'w m E S c phi B0 B1 F om a'.split())
        def center(f):return f-f.mean(axis=1,keepdims=True)
        r1=center(E)-self.primitive(w*a*m)/om
        r2=center(S)-self.primitive(phi,2)/om**2
        r3=center(B0)+self.primitive(B1)/om-self.primitive(F,2)/om**2
        if not diagnose:return np.concatenate([r/wt for r,wt in zip((r1,r2,r3),self.weights)],axis=1)/np.sqrt(self.n)
        x,y,u,g=(z[k] for k in ['x','y','u','g'])
        f=2*F.mean()
        p=x+1j*y
        stream=Path('degenerate_axis.md').read_text().split('Phat = ')[1].split('```')[0].strip()
        loc=dict(u=u,m=m,aF=a,aG=0.,dFG=0.,dGG=g,eta=0.,aFF=0.,aFFF=f,I=1j)
        for j in range(5):
            pj=(p if j==0 else om**j*(self.D(x,j)+1j*self.D(y,j)))
            loc['p'+str(j)]=pj;loc['q'+str(j)]=pj.conjugate()
        P=eval(compile(stream,'degenerate_axis.md','eval'),{'__builtins__':{}},loc)
        Idef=om*self.D(E)*u-a*m
        real_expected=8*(f/2+om**2*self.D(B0,2)+om*self.D(B1)-F)
        return dict(norms=[np.sqrt(np.mean(r**2)) for r in [r1,r2,r3]],
            Id=max(abs((om*self.D(Idef))[0])),I=max(abs(Idef[0])),
            Jmiss=np.max(abs((om**2*self.D(S,2)-phi)*u)),
            Pr=np.max(abs(P.real)),Pi=np.max(abs(P.imag)),
            real_identity_error=np.max(abs(P.real-real_expected)),
            wmin=w.min(),wmax=w.max(),Rmin=z['R'].min(),Rmax=z['R'].max(),
            mspan=np.ptp(m),c=c.item(),f=f,period=2*np.pi/om.item())

    def solve(self,ini,freeze,anchor,maxeval=120,bounds=None):
        idx=np.delete(np.arange(len(ini)),freeze)
        def expand(v):
            V=np.broadcast_to(ini,(*v.shape[:-1],len(ini))).copy()
            V[...,idx]=v
            return V
        lo=np.r_[np.log(.12),-20.,-150.,np.full(self.N,-2.4),np.full(self.N,-12.)];hi=-lo
        hi[0]=np.log(5.)
        if anchor is not None:
            j,sgn=anchor
            if sgn>0:lo[j]=.075
            else:hi[j]=-.075
        if bounds is not None:lo[0],hi[0]=np.log(bounds)
        def fun(v):return self.calc(expand(v))[0]
        def jac(v):
            step=2e-7*np.maximum(1,abs(v))
            rem=self.calc(expand(np.vstack([v,v[None,:]+np.diag(step)])))
            return ((rem[1:]-rem[0])/step[:,None]).T
        res=least_squares(fun,ini[idx],jac=jac,bounds=(lo[idx],hi[idx]),x_scale='jac',
                          ftol=1e-11,xtol=1e-11,gtol=1e-11,max_nfev=maxeval)
        return expand(res.x),res

def coeffs(inst,w,m):
    return np.r_[2*np.mean(np.log(w)*inst.cs,axis=1),2*np.mean(m*inst.sn,axis=1)]

def geo(inst,B):
    v0=np.sqrt(np.cosh(B)-1)
    def fun(t,Y):return [Y[1],-np.sinh(Y[0])/2]
    def turn(t,Y):return Y[1]
    turn.direction=-1;turn.terminal=True
    s=solve_ivp(fun,[0,6],[0.,v0],rtol=3e-13,atol=3e-14,method='DOP853',events=turn)
    per=4*s.t_events[0][0];om=2*np.pi/per
    z=solve_ivp(fun,[0,per],[0.,v0],rtol=3e-13,atol=3e-14,method='DOP853',t_eval=inst.t/om).y[0]
    return np.r_[np.log(om),0.,0.,coeffs(inst,np.cosh(z),np.tanh(z))]

def circle(inst,y,delta):
    C=y+delta;D=C*C-y*y;om=2*np.sqrt(D);B=delta
    w=B*(C+y*np.cos(inst.t))/D
    m=y*np.sin(inst.t)/(np.sqrt(D)*w)
    return np.r_[np.log(om),-B/2,B**2*(2*C*C+y*y/4)/C,coeffs(inst,w,m)]

def longer(v,N,N1):
    z=np.zeros(3+2*N1)
    z[:3+N]=v[:3+N]
    z[3+N1:3+N1+N]=v[3+N:]
    return z

def one(i,fp):
    rng=np.random.default_rng(412365+i)
    typ=i%3
    old=Symmetric(5)
    if typ==0:
        B=rng.uniform(.8,2.1)
        ini=geo(old,B);anchor=(4,-1)
    elif typ==1:
        y=rng.uniform(.18,1.);delta=rng.uniform(.14,.8)
        ini=circle(old,y,delta);anchor=(3,1)
    else:
        ini=np.zeros(old.nvar);ini[0]=np.log(rng.uniform(.32,1.8))
        ini[1:3]=rng.uniform(-.6,.6,2)
        ini[3:8]=rng.normal(size=5)*.43/np.arange(1,6)**1.8
        ini[3]=rng.choice([-1,1])*rng.uniform(.18,.95)
        ini[8:]=rng.normal(size=5)*.7/np.arange(1,6)**1.8
        anchor=(3,np.sign(ini[3]))
    v=ini.copy()
    for N in [5,10,16]:
        ins=Symmetric(N)
        if N!=old.N:v=longer(v,old.N,N)
        # Preserve the scale of each equation within a continuation.
        if N==5:
            norms=ins.calc(v,True)['norms']
            weights=np.maximum(norms,[.18,.24,.24])
        ins.weights=weights
        fix=([anchor[0],0] if i%4==0 else ([anchor[0]] if i%4==1 else ([0] if i%4==2 else [])))
        if i%7==2:fix=fix+[3+N] # lock width for some of the random loops
        v,res=ins.solve(v,fix,anchor)
        finer=Symmetric(N,384)
        fp.write(json.dumps(dict(idx=i,typ=typ,N=N,fix=fix,anchor=anchor,v=v.tolist(),
                     nfev=res.nfev,cost=np.linalg.norm(res.fun),weights=weights.tolist(),
                     **finer.calc(v,True)))+'\n');fp.flush()
        old=ins
if __name__=='__main__':
    import warnings
    warnings.filterwarnings('ignore',category=RuntimeWarning)
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    ap.add_argument('--count',type=int,default=72);args=ap.parse_args()
    with open(f'runs/geoA_{args.shard}.jsonl','w') as fp:
        for i in range(args.shard,args.count,args.shards):
            try:one(i,fp)
            except (ValueError,np.linalg.LinAlgError) as e:
                fp.write(json.dumps(dict(idx=i,error=str(e)))+'\n')
