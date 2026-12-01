"""Exact ordinary-stop starts in B. Match the positive and negative arcs at x=0."""
import argparse,ctypes,json,warnings
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from shooting import dbl,Kval

lib=ctypes.CDLL(str(Path(__file__).with_name('cusp.so').resolve()))
lib.cuspflow.argtypes=[dbl,ctypes.c_int,ctypes.c_double,ctypes.c_double,ctypes.c_int,dbl]
lib.cuspstart.argtypes=[ctypes.c_double]*5+[dbl]

def arc(v,side,count=1,dt=.009,horizon=11.):
    out=np.empty(7)
    ok=lib.cuspflow(np.ascontiguousarray(v,dtype=float),side,horizon,dt,count,out)
    return bool(ok),out
def param(v):return np.r_[0.,v[2:],v[1]/4+v[3]/32]
def trials(n=2600):
    rng=np.random.default_rng(778641)
    for i in range(n):
        signs=rng.choice([-1.,1.],2);h,phi=signs*np.exp(rng.uniform(np.log([.17,.025]),np.log([4.2,4.0])))
        d,g=rng.choice([-1.,1.],2)*np.exp(rng.uniform(np.log(.03),np.log(35),2))
        if i%4==0:g=0.
        elif i%4==1:d=0.
        yield i,np.array([h,phi,d,g])

class Match:
    def __init__(self,v,counts):
        self.sign=np.sign(v[:2]);self.counts=counts
        self.v0=np.r_[np.log(abs(v[:2])),v[2:]]
        self.fix=([3] if v[3]==0. else [])
        self.ids=np.delete(np.arange(4),self.fix)
        self.dt=.01
        self.cols=[2,4,5,6] # m,y,S,A after the stored time
        _,a=arc(v,1,counts[0]);_,b=arc(v,-1,counts[1])
        self.scale=np.maximum([.35,.18,.35,.20],np.maximum(abs(a[self.cols]),abs(b[self.cols])))
    def unpack(self,y):
        v=self.v0.copy();v[self.ids]=y
        return np.r_[self.sign*np.exp(v[:2]),v[2:]]
    def fun(self,y):
        v=self.unpack(y);pa,a=arc(v,1,self.counts[0],self.dt)
        pb,b=arc(v,-1,self.counts[1],self.dt)
        r=(a[self.cols]-b[self.cols])/self.scale
        if not(pa and pb):return np.clip(np.nan_to_num(r),-1e3,1e3)+1e3
        return r
    def solve(self):
        lo=np.r_[np.log([.10,.005]),[-100.,-100.]];hi=np.r_[np.log([7.,20]),[100.,100.]]
        v=self.v0[self.ids]
        r=least_squares(self.fun,v,bounds=(lo[self.ids],hi[self.ids]),max_nfev=90,
                        diff_step=2e-6,x_scale='jac',ftol=1e-11,xtol=1e-11,gtol=1e-11)
        if np.linalg.norm(r.fun)<1e-5:
            self.dt=.003
            r=least_squares(self.fun,r.x,bounds=(lo[self.ids],hi[self.ids]),max_nfev=50,
                            diff_step=4e-7,x_scale='jac',ftol=2e-13,xtol=2e-13,gtol=2e-13)
        return self.unpack(r.x),r
def diag(v,counts,scale):
    p=param(v);K0=v[0]*v[1]/8+v[2]/32
    allK=[K0];times=[];ends=[];samps=[]
    for side,n in zip([1,-1],counts):
        ok,ev=arc(v,side,n,.0015)
        if not ok:return {'checked':False}
        times.append(ev[0]);ends.append(ev[1:])
        for t in np.linspace(ev[0]/24,ev[0],24):
            ok,Y=arc(v,side,0,.0015,t)
            if not ok:return {'checked':False}
            samps.append(Y[1:]);allK.append(Kval(Y[None,1:],p)[0])
    a,b=ends;z=np.array(samps)
    return dict(checked=True,times=times,gap=np.max(abs((a-b)[[1,3,4,5]]/scale)),
                abs_gap=max(abs(a-b)),K0=K0,spread=np.ptp(allK),wmin=min(z[:,0]),wmax=max(z[:,0]),
                Eerr=max(abs(z[:,0]/4+z[:,2]**2+z[:,3]**2-1)))
def main():
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    ap.add_argument('--screen',type=int,default=2600);ap.add_argument('--starts',type=int,default=160)
    a=ap.parse_args();warnings.filterwarnings('ignore',category=RuntimeWarning)
    # Rank successful paired events by initial mismatch, with randomized seeds
    # also retained in each of the pure-d and mixed strata.
    groups={};eligible=0
    for i,v in trials(a.screen):
        n=(1,1) if i%5 else (1,2)
        ok,A=arc(v,1,n[0]);ok2,B=arc(v,-1,n[1])
        if not(ok and ok2):continue
        if min(A[0],B[0])<.10 or max(A[1],B[1])>3.98:continue
        eligible+=1
        cols=[2,4,5,6];sc=np.maximum([.35,.18,.35,.20],np.maximum(abs(A[cols]),abs(B[cols])))
        groups.setdefault((v[3]==0.,n),[]).append((np.linalg.norm((A[cols]-B[cols])/sc),i,v,n))
    pool=[]
    for vals in groups.values():
        n0=a.starts//len(groups)
        best=sorted(vals,key=lambda r:r[0])[:n0//2]
        ids={z[1] for z in best}
        pool.extend(best+[z for z in vals if z[1] not in ids][:n0-len(best)])
    with open(f'runs/cuspB_{a.shard}.jsonl','w') as fp:
        for index in range(a.shard,len(pool),a.shards):
            cost,i,v,n=pool[index];s=Match(v,n)
            try:
                ans,res=s.solve();met=diag(ans,n,s.scale)
                fp.write(json.dumps(dict(i=i,counts=n,screen=a.screen,eligible=eligible,initial=cost,
                    start=v.tolist(),v=ans.tolist(),cost=np.linalg.norm(res.fun),nfev=res.nfev,**met))+'\n');fp.flush()
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(i=i,error=str(e)))+'\n')
if __name__=='__main__':main()
