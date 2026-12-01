"""Case A Fourier search constrained to exact section or interior stops.
The section jet condition is imposed exactly; the interior jet condition is a residual.
"""
import argparse,json,warnings
import numpy as np
from scipy.optimize import least_squares
from geometry_a import Symmetric

class Stop:
    def __init__(self,kind,N,j0,jpi,angle,n=None):
        self.kind=kind;self.N=N;self.j0=j0;self.jpi=jpi;self.angle=angle
        self.base=Symmetric(N,n)
        k=np.arange(1,N+1);cs=np.cos(k*angle);sn=np.sin(k*angle)
        self.k=k
        self.W=np.stack(([(-1.)**k-1,k*k] if kind=='one' else
                         ([(-1.)**k-1,k*k,(-1.)**k*k*k] if kind=='two' else
                          [(-1.)**k-1,k*sn])))
        self.M=np.array([k]) if kind=='one' else (np.stack([k,(-1.)**k*k]) if kind=='two' else np.stack([sn,k*cs]))
        self.nw=len(self.W);self.nm=len(self.M)
        self.invW=np.linalg.inv(self.W[:,:self.nw]);self.invM=np.linalg.inv(self.M[:,:self.nm])
        self.mix=4+N-self.nw
        self.nvar=self.mix+N-self.nm
    def expand(self,v):
        v=np.atleast_2d(v)
        om=np.exp(v[:,0]);ell=v[:,3]
        W=v[:,4:self.mix];M=v[:,self.mix:]
        if self.kind=='interior':target=np.stack([ell,np.zeros(len(ell))],axis=1)
        else:
            tar=[ell,np.full(len(om),self.j0)/(2*om**2)]
            if self.kind=='two':tar.append(self.jpi*np.exp(ell)/(2*om**2))
            target=np.stack(tar,axis=1)
        wi=(target-W@self.W[:,self.nw:].T)@self.invW.T
        mi=-(M@self.M[:,self.nm:].T)@self.invM.T
        return np.column_stack([v[:,:3],wi,W,mi,M])
    def residual(self,v):
        full=self.expand(v);res=self.base.calc(full)
        if self.kind!='interior':return res
        k=self.k;ang=self.angle;W=full[:,3:3+self.N];M=full[:,3+self.N:]
        om=np.exp(full[:,0]);w=np.exp(W@(np.cos(k*ang)-1))
        dx=-om**2*(W@(k*k*np.cos(k*ang)))/2
        dy=-w*om**2*(M@(k*k*np.sin(k*ang)))/2
        return np.column_stack((res,dx*dx+dy*dy+w*dx/4))
    def solve(self,v0,freeze):
        ids=np.delete(np.arange(len(v0)),freeze)
        def expand(v):
            Z=np.broadcast_to(v0,(*v.shape[:-1],len(v0))).copy();Z[...,ids]=v;return Z
        def fun(v):return self.residual(expand(v))[0]
        def jac(v):
            eps=2e-7*np.maximum(.05,abs(v))
            rem=self.residual(expand(np.vstack([v,v+np.diag(eps)])))
            return ((rem[1:]-rem[0])/eps[:,None]).T
        lo=np.r_[np.log(.18),-8.,-40.,-1.8,np.full(self.nvar-4,-1.5)]
        hi=np.r_[np.log(3.2),8.,40.,1.8,np.full(self.nvar-4,1.5)]
        if v0[1]>0:lo[1]=.012
        else:hi[1]=-.012
        r=least_squares(fun,v0[ids],jac=jac,bounds=(lo[ids],hi[ids]),x_scale='jac',
                        max_nfev=150,ftol=1e-11,xtol=1e-11,gtol=1e-11)
        return expand(r.x),r

def one(i,fp):
    typ=['one','two','interior'][i%3]
    rng=np.random.default_rng(511197+i)
    ang=rng.uniform(.22,.78)*np.pi
    j0=(i//3)%2;jpi=(i//6)%2
    v=None
    for N in [5,9,15]:
        ins=Stop(typ,N,j0,jpi,ang)
        if v is None:
            v=np.zeros(ins.nvar);v[:4]=[np.log(rng.uniform(.48,1.65)),rng.choice([-1,1])*rng.uniform(.05,.65),
                                        rng.uniform(-.5,.5),rng.choice([-1,1])*rng.uniform(.13,.75)]
            v[4:ins.mix]=rng.normal(size=N-ins.nw)*.5/np.arange(ins.nw+1,N+1)**3
            v[ins.mix:]=rng.normal(size=N-ins.nm)*.5/np.arange(ins.nm+1,N+1)**2
            v[ins.mix]=rng.choice([-1,1])*rng.uniform(.055,.18)
            weights=np.clip(ins.base.calc(ins.expand(v),True)['norms'],[.25,.4,.4],[3.,6.,8.])
        else:
            vn=np.zeros(ins.nvar);vn[:old.mix]=v[:old.mix]
            vn[ins.mix:ins.mix+old.N-old.nm]=v[old.mix:];v=vn
        ins.base.weights=weights
        # Maintain a nonzero horizontal mode or the endpoint height contrast.
        fix=[ins.mix] if i%2 else [3]
        if i%5==0:fix=[3,ins.mix]
        v,r=ins.solve(v,fix)
        diag=Symmetric(N,384).calc(ins.expand(v),True)
        fp.write(json.dumps(dict(i=i,kind=typ,N=N,j0=j0,jpi=jpi,angle=ang,fix=fix,cost=np.linalg.norm(r.fun),
                 v=v.tolist(),weights=weights.tolist(),nfev=r.nfev,**diag))+'\n');fp.flush()
        old=ins
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    a=ap.parse_args();warnings.filterwarnings('ignore',category=RuntimeWarning)
    with open(f'runs/stopA_{a.shard}.jsonl','w') as fp:
        for i in range(a.shard,72,a.shards):
            try:one(i,fp)
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(i=i,error=str(e)))+'\n')
