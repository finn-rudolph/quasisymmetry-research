"""Periodic and antiperiodic signed lifts of the energy sphere in case B.
The antiperiodic lift represents an odd number of ordinary stops.
"""
import argparse,json,warnings
import numpy as np
from scipy.optimize import least_squares

class Lift:
    def __init__(self,N,k,n=None,forcing='dg'):
        self.k=k;self.N=N;self.forcing=forcing
        self.twice=(k%1!=0)
        span=2 if self.twice else 1
        self.n=(n or max(96,12*N))*span
        self.t=2*np.pi*span*np.arange(self.n)/self.n
        freq=np.fft.fftfreq(self.n,span/self.n)
        freq[self.n//2]=0
        self.iw=1j*freq;self.iw[0]=0;self.P=self.iw.copy()
        np.divide(1,self.iw,out=self.P,where=self.iw!=0)
        rt=np.outer(np.arange(1,N+1),self.t)
        self.basis=np.vstack([np.sin(rt),np.cos(rt)])
        self.basis1=np.vstack([np.arange(1,N+1)[:,None]*np.cos(rt),
                              -np.arange(1,N+1)[:,None]*np.sin(rt)])
    def prim(self,f):return np.fft.ifft(self.P*np.fft.fft(f,axis=-1),axis=-1).real
    def deriv(self,f):return np.fft.ifft(self.iw*np.fft.fft(f,axis=-1),axis=-1).real
    def calc(self,v,diagnose=False):
        v=np.atleast_2d(v);ell=np.exp(v[:,0,None])
        phi=self.k*self.t+v[:,2,None]+v[:,3:]@self.basis
        phi1=(self.k+v[:,3:]@self.basis1)/ell
        co=np.cos(phi);si=np.sin(phi)
        def mean(x):return x.mean(axis=-1,keepdims=True)
        def center(x):return x-mean(x)
        z=(0. if self.twice else v[:,1,None])-ell*self.prim(co)
        r=np.tanh(z);w=4/np.cosh(z)**2;u=1/w
        # z is exactly represented by the zero-mean periodic primitive on the mesh.
        rp=-(w/4)*center(co)
        x=r*co;y=r*si
        dx=rp*co-y*phi1;dy=rp*si+x*phi1
        mp=2*u*y
        m=ell*self.prim(mp)
        m-=mean(m*w)/mean(w)
        rho2=mean((m*m+u*u)*w)/mean(w);rho=np.sqrt(rho2)
        S=r*r*phi1+(1+r*r)*y
        H=2+w*w/16-(dx-2*y*y)**2-(dy+2*x*y)**2
        X=m*w;Y=(m*m+u*u-rho2)*w/2
        def cols(F,G):
            A=ell*self.prim(F)
            return ell*self.prim(A),center(m*A+ell*self.prim(G))/rho
        ds,dt=cols(-X,-Y);gs,gt=cols(-Y,rho2*X)
        tar=np.concatenate((center(S),center(u*H)/rho),axis=1)
        mat=np.stack((np.concatenate((ds,dt),axis=1),np.concatenate((gs,gt),axis=1)),axis=-1)
        if self.forcing=='d':mat=mat[:,:,:1]
        coef=np.linalg.pinv(mat,rcond=1e-12)@tar[:,:,None]
        rem=tar-(mat@coef)[:,:,0]
        # The mean equations restore the two kinematic identities. Keep
        # finite modulation and avoid escape to the hyperbolic boundary.
        gate=np.maximum(.09-np.std(np.log(w),axis=1,keepdims=True),0.)
        height=np.maximum(np.max(abs(z),axis=1,keepdims=True)-3.2,0.)
        means=np.concatenate((mean(co),mean(mp)/rho,gate,height),axis=1)
        if not diagnose:return np.concatenate((rem/np.sqrt(self.n),3*means),axis=1)
        d=coef[0,0,0];g=(coef[0,1,0] if self.forcing=='dg' else 0.)
        A=self.deriv(S)/ell;T=u*H-m*A
        # Count transversal sign changes of the signed radius on one physical period.
        nn=self.n//(1+int(self.twice))
        zv=z[0,:nn].tolist()+[(-1 if self.twice else 1)*z[0,0]]
        return dict(mom=np.linalg.norm(rem)/np.sqrt(self.n),means=means[0].tolist(),
                norm=np.linalg.norm(np.r_[rem.ravel()/np.sqrt(self.n),3*means.ravel()]),
                d=d,g=g,wmin=w.min(),wmax=w.max(),Rmin=np.min(r*r),Rmax=np.max(r*r),
                zmin=z.min(),zmax=z.max(),stops=int(np.count_nonzero(np.diff(np.signbit(zv)))),
                drS=np.max(abs(self.deriv(A)/ell+d*X+g*Y)),
                drT=np.max(abs(self.deriv(T)/ell+d*Y-g*rho2*X)),period=(2*np.pi*ell).item(),
                kinematic_x=np.max(abs(self.deriv(np.log(w))/(2*ell)-x)),
                kinematic_m=np.max(abs(self.deriv(m)/ell-mp)))

    def solve(self,v0,freeze):
        ids=np.delete(np.arange(len(v0)),freeze)
        def expand(v):
            Z=np.broadcast_to(v0,(*v.shape[:-1],len(v0))).copy()
            Z[...,ids]=v
            return Z
        def fun(v):return self.calc(expand(v))[0]
        def jac(v):
            step=3e-7*np.maximum(1,abs(v))
            vals=self.calc(expand(np.vstack([v,v[None]+np.diag(step)])))
            return ((vals[1:]-vals[0])/step[:,None]).T
        lo=np.r_[np.log(.10),-2.3,-4*np.pi,np.full(2*self.N,-3.5)]
        hi=np.r_[np.log(3.2),2.3,4*np.pi,np.full(2*self.N,3.5)]
        r=least_squares(fun,v0[ids],jac=jac,bounds=(lo[ids],hi[ids]),x_scale='jac',
                        max_nfev=140,ftol=1e-11,xtol=1e-11,gtol=1e-11)
        return expand(r.x),r

def one(i,fp):
    rng=np.random.default_rng(917770+i)
    k=[0,1.,2.,.5,1.5,2.5][i%6]
    if (i//6)%2:k=-k
    f='d' if i%4==1 else 'dg'
    v=None
    for N in (4,8,14):
        ins=Lift(N,k,forcing=f)
        if v is None:
            v=np.r_[np.log(rng.uniform(.28,1.8)),rng.uniform(.2,1.6),rng.uniform(-2.2,2.2),
                    rng.normal(size=N)*.65/np.arange(1,N+1),rng.normal(size=N)*.65/np.arange(1,N+1)]
            if ins.twice:v[1]=0
            v[3+N]=0  # time-origin section for a nonzero fundamental harmonic
        else:
            vv=np.zeros(3+2*N);vv[:3+old]=v[:3+old];vv[3+N:3+N+old]=v[3+old:];v=vv
        fix=[3+N]
        if ins.twice or i%3==0:fix.append(1)
        if i%3==1:fix.append(0)
        if i%7==3:fix.append(3)
        v,res=ins.solve(v,fix)
        diag=Lift(N,k,384,f).calc(v,True)
        fp.write(json.dumps(dict(idx=i,k=k,force=f,fix=fix,N=N,cost=np.linalg.norm(res.fun),
                         nfev=res.nfev,v=v.tolist(),**diag))+'\n');fp.flush()
        old=N

if __name__=='__main__':
    warnings.filterwarnings('ignore',category=RuntimeWarning)
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    ap.add_argument('--count',type=int,default=72);a=ap.parse_args()
    with open(f'runs/lift_{a.shard}.jsonl','w') as fp:
        for i in range(a.shard,a.count,a.shards):
            try:one(i,fp)
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(idx=i,error=str(e)))+'\n')
