"""Multiple shooting in the six-state regular chart; all lengths are arclength."""
import ctypes
from pathlib import Path

import numpy as np
from numpy.ctypeslib import ndpointer
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

dll = ctypes.CDLL(str(Path(__file__).with_name('flow.so').resolve()))
dbl = ndpointer(np.float64, flags='C_CONTIGUOUS')
ints = ndpointer(np.int32, flags='C_CONTIGUOUS')
dll.flow.argtypes=[ctypes.c_int]*3+[ctypes.c_double]+[dbl]*3+[ints]
dll.defects.argtypes=[ctypes.c_int]+[dbl]*3
dll.rhs.argtypes=[dbl]*3

def flow(states, par, dt, steps, nout=1):
    states=np.ascontiguousarray(states,dtype=float).reshape(-1,6)
    out=np.empty((len(states),nout,6))
    ok=np.empty(len(states),dtype=np.int32)
    dll.flow(len(states),nout,steps,dt,states,np.ascontiguousarray(par,dtype=float),out,ok)
    return out,ok.astype(bool)

def defects(states,par):
    states=np.ascontiguousarray(states,dtype=float).reshape(-1,6)
    out=np.empty((len(states),4))
    dll.defects(len(states),states,np.ascontiguousarray(par,dtype=float),out)
    return out

def Kval(z,par):
    w,m,x,y,S,A=z.T
    a,d,g,c=par
    u=1/w
    R=x*x+y*y
    E=R+w/4
    b=(S-w*y/2)/R
    H=2*E**2-b*S
    q=m*m+u*u
    return -2*u*u*(x*H+(b*R+E*y)*A/R)-m*(c-d*m-g*q/2)-2*c*m+d*q/2

def circle_seed(v,C,num,beta=None):
    """Start at maximum w. beta=C-v normalizes w(0)=1."""
    if beta is None: beta=C-v
    D=C*C-v*v
    h=np.pi/(2*np.sqrt(D))
    t=np.pi*np.arange(num)/num
    w=beta*(C+v*np.cos(t))/D
    wp=-2*beta*v*np.sin(t)/np.sqrt(D)
    x=wp/(2*w)
    y=C-beta/w
    m=-x/beta
    S=2*C*v*v-beta/4+C*w/4
    A=C*wp/4
    g=beta**2*(2*C*C+v*v/4)/C
    c=-2.25*C*v*v+g*(C*C+v*v)/(2*beta**2)
    return np.stack([w,m,x,y,S,A],axis=-1),np.array([-beta/2,0,g,c]),h

def b_seed(num, uc, amp, width, extra=(0.,0.,0.), E=1):
    """Choose a smooth oval, then traverse at its exact energy-law speed.
    The primary height harmonic and harmonics with zero height slope at t=0
    give the shooting phase x(0)=0; m(0)=0 fixes the translation."""
    from scipy.integrate import cumulative_trapezoid
    from scipy.interpolate import CubicSpline
    n=1024
    t=np.arange(n)*2*np.pi/n
    def D(f):
        return np.fft.ifft(1j*np.fft.fftfreq(n,1/n)*np.fft.fft(f)).real
    q1,q2,q3=extra
    logu=np.log(uc)+amp*(np.cos(t)+q1*np.cos(2*t)+q2*(np.sin(2*t)-2*np.sin(t)))
    u=np.exp(logu)
    m=width*(np.sin(t)+q3*np.sin(2*t)+q2*(1-np.cos(t)))
    w=1/u
    if min(E-w/4)<.01:raise ValueError('oval exceeds energy')
    st=np.hypot(D(m),D(u))/(2*u*np.sqrt(E-w/4))
    if st.min()<1e-5:raise ValueError('degenerate oval')
    def Ds(f):return D(f)/st
    x=-Ds(logu)/2
    y=Ds(m)/(2*u)
    S=x*Ds(y)-y*Ds(x)+(2*E-w/4)*y
    A=Ds(S)
    s=cumulative_trapezoid(np.r_[st,st[0]],np.linspace(0,2*np.pi,n+1),initial=0)
    def sample(f):
        return CubicSpline(s,np.r_[f,f[0]],bc_type='periodic')(np.arange(num)*s[-1]/num)
    val=np.stack([sample(f) for f in (w,m,x,y,S,A)],axis=-1)
    # Weighted, normalized linear least squares for c,d,g.
    X=np.stack([np.ones(n),-m,-(m*m+u*u)/2],axis=1)
    tar=Ds(A)/w
    cdg=np.linalg.lstsq(X*st[:,None]**.5,tar*st**.5,rcond=1e-10)[0]
    return val,np.r_[0.,cdg[1:],cdg[0]],s[-1]

def adaptive(states,par,dt,nout,rtol=2e-11):
    allout=[]
    par=np.ascontiguousarray(par)
    def f(t,z):
        v=np.empty(6)
        if not dll.rhs(np.ascontiguousarray(z),par,v):raise ValueError('outside regular chart')
        return v
    for st in states:
        sol=solve_ivp(f,[0,dt],st,rtol=rtol,atol=rtol*.03,
                      method='DOP853',t_eval=np.linspace(0,dt,nout+1))
        if not sol.success:raise ValueError(sol.message)
        allout.append(sol.y.T)
    return np.array(allout)

class Shoot:
    """Input vector: globals y0, log(time), a or d, g, c, S0, (A0 in B),
    followed by interior shooting nodes. In A, w0=1. In B, E=1."""
    def __init__(self,case,seed,steps=24,real_weight=0,scale=None):
        self.case=case
        self.M=len(seed[0])
        self.steps=steps
        self.weight=real_weight
        z,par,h=seed
        self.tscale=h
        self.gdim=6+(case=='B')
        self.nstate=6 if case=='A' else 5
        self.cols=np.arange(6) if case=='A' else np.array([1,2,3,4,5])
        self.endcols=np.array([1,2,5]) if case=='A' else self.cols
        self.ss=np.maximum(np.max(abs(z),axis=0),[.3,.4,.2,.2,.15,.10])
        self.z0=self.pack(z,par,h)
        self.real_scale=scale
        if scale is None:
            v=self.observation(z,par)
            self.real_scale=max(.2,np.std(v),.02*np.max(abs(v)))
        self.last=None

    def encode(self,z):
        if self.case=='A':
            o=z.copy(); o[:,0]=np.log(z[:,0]);return o
        o=z[:,1:].copy()
        o[:,1:3]*=2/np.sqrt(z[:,0,None])
        return o

    def decode(self,nodes):
        if self.case=='A':
            z=nodes.copy()
            z[:,0]=np.exp(nodes[:,0]);return z
        v=nodes[:,1:3]
        w=4/(1+np.sum(v*v,axis=1))
        z=np.column_stack((w,nodes))
        z[:,2:4]=v*np.sqrt(w[:,None])/2
        return z

    def pack(self,z,par,h):
        return np.r_[z[0,3],np.log(h),par[0 if self.case=='A' else 1],par[2:4],z[0,4],
                     ([] if self.case=='A' else [z[0,5]]),self.encode(z[1:]).ravel()]

    def unpack(self,v):
        y,L,ad,g,c,S=v[:6]
        if self.case=='A':
            st=[1,0,0,y,S,0];p=[ad,0,g,c]
        else:
            st=[4*(1-y*y),0,0,y,S,v[6]];p=[0,ad,g,c]
        return np.vstack((st,self.decode(v[self.gdim:].reshape(-1,self.nstate)))),np.array(p),np.exp(L)

    def observation(self,z,par):
        if self.case=='A':
            return defects(z,par)[:,0]/4
        return Kval(z,par)

    def local(self,z,par,h):
        out,ok=flow(z,par,h/self.M,self.steps)
        last=out[:,-1,:]
        # Provide a finite barrier for failed trial steps. No failed arc qualifies.
        clipped=np.clip(np.nan_to_num(last,posinf=1e6,neginf=-1e6),-1e6,1e6)
        clipped[~ok] += 1e3*self.ss
        if self.weight:
            obs=np.clip(np.nan_to_num(self.observation(z,par),nan=1e12),-1e12,1e12)
        else:obs=np.zeros(len(z))
        return clipped/self.ss,obs

    def pieces(self,v,need_jac):
        z,par,h=self.unpack(v)
        M=self.M; ns=self.nstate; gd=self.gdim
        base,obs=self.local(z,par,h)
        block=base-np.roll(z,-1,axis=0)/self.ss
        r=np.r_[block[:-1,self.cols].ravel(),block[-1,self.endcols]]
        if self.weight:r=np.r_[r,self.weight*(obs-obs.mean())/self.real_scale]
        if not need_jac:return r

        # Variables in a column of the interior node array affect disjoint IVPs.
        # Perturb that column at all nodes simultaneously, then scatter blocks.
        bjac=np.zeros((M,6,len(v))); ojac=np.zeros((M,len(v)))
        for j in range(gd+ns*(M>1)):
            vv=v.copy()
            if j<gd:
                ids=np.array([j])
            else:
                ids=np.arange(j,len(v),ns)
            eps=3e-7*np.maximum(1,abs(v[ids]));vv[ids]+=eps
            zz,pp,hh=self.unpack(vv)
            result,observ=self.local(zz,pp,hh)
            diff=result-base; do=observ-obs
            dst=(zz-z)/self.ss
            if j<gd:
                bjac[:,:,j]=(diff-np.roll(dst,-1,axis=0))/eps[0];ojac[:,j]=do/eps[0]
            else:
                ar=np.arange(1,M)
                bjac[ar,:,ids]=diff[1:]/eps[:,None]
                bjac[ar-1,:,ids]-=dst[1:]/eps[:,None]
                ojac[ar,ids]=do[1:]/eps
        J=np.concatenate((bjac[:-1,self.cols].reshape(-1,len(v)),bjac[-1,self.endcols]))
        if self.weight:J=np.vstack((J,self.weight*(ojac-ojac.mean(axis=0))/self.real_scale))
        return J

    def solve(self,v=None,freeze=(),maxeval=100,bounds=None,tol=1e-10):
        ini=self.z0.copy() if v is None else v.copy()
        idx=np.delete(np.arange(len(ini)),freeze)
        def expand(u):
            vv=ini.copy();vv[idx]=u;return vv
        lo=np.full(len(ini),-np.inf);hi=-lo.copy()
        lo[1],hi[1]=np.log([.08,50])
        if self.case=='B':lo[0],hi[0]=-.9995,.9995
        else:
            lo[self.gdim::6],hi[self.gdim::6]=np.log([.008,100.])
        if bounds:
            for i,(l,h) in bounds.items():lo[i],hi[i]=l,h
        res=least_squares(lambda u:self.pieces(expand(u),False),ini[idx],
                 jac=lambda u:self.pieces(expand(u),True)[:,idx],bounds=(lo[idx],hi[idx]),
                 max_nfev=maxeval,xtol=tol,gtol=tol,ftol=tol,x_scale='jac')
        vec=expand(res.x)
        return vec,res

    def metrics(self,v,refine=4,nout=8,independent=False):
        z,par,h=self.unpack(v)
        if independent:
            sam=adaptive(z,par,h/self.M,nout)
            last=sam[:,-1]; samples=sam[:,:-1].reshape(-1,6)
        else:
            out,ok=flow(z,par,h/self.M,max(1,self.steps*refine//nout),nout)
            if not all(ok):return {'gap':1e20}
            last=out[:,-1];samples=np.concatenate((z[:,None],out[:,:-1]),axis=1).reshape(-1,6)
        gap=last-np.roll(z,-1,axis=0)
        vgap=np.r_[gap[:-1,self.cols].ravel(),gap[-1,self.endcols]]
        normgap=np.r_[(gap/self.ss)[:-1,self.cols].ravel(),(gap/self.ss)[-1,self.endcols]]
        ob=self.observation(samples,par)
        R=samples[:,2]**2+samples[:,3]**2
        return dict(gap=max(abs(vgap)),scaled_gap=max(abs(normgap)),spread=np.ptp(ob),
                    obs_std=np.std(ob),obs_scale=self.real_scale,level=np.mean(ob),
                    Rmin=min(R),Rmax=max(R),wmin=min(samples[:,0]),wmax=max(samples[:,0]),
                    mrange=np.ptp(samples[:,1]),h=h,y=z[0,3],par=par.tolist())
