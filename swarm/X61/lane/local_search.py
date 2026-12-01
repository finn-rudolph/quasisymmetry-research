"""Newton search for the first finite jet compatibility conditions at a section.
The next coefficients and a finite piece of actual flow are withheld.
"""
import argparse,ctypes,json,warnings
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from shooting import dbl,defects,flow
lib=ctypes.CDLL(str(Path(__file__).with_name('local.so').resolve()))
lib.jets.argtypes=[ctypes.c_int,dbl,ctypes.c_double,dbl]
def coefficients(mode,v,scale):
    out=np.empty(16)
    lib.jets(int(mode!='A'),np.ascontiguousarray(v),scale,out)
    return out
def local_check(mode,v,scale):
    y,q,A,a,d,g,c=v
    z=np.array([1.,0.,0.,y,y*(2*y*y+.25-q),A]);par=np.array([a,d,g,c])
    times=[-scale,scale]
    vals=[defects(z,par)[0]];ok=True
    for dt in times:
        ss,valid=flow(z,par,dt,60,6)
        if not valid[0]:ok=False;break
        vals+=list(defects(ss[0],par))
    if not ok:return None
    j=0 if mode=='A' else 2
    return np.ptp(np.array(vals)[:,j])/(4 if j==0 else 1)

def one(mode,i,fp):
    rng=np.random.default_rng(12400+1000*['A','Bs','Bg0','B'].index(mode)+i)
    y=np.exp(rng.uniform(np.log(.16),np.log(1.35)))
    sgn=1 if mode=='A' and i%2 else -1
    q=sgn*np.exp(rng.uniform(-3.,.3))
    v=np.r_[y,q,rng.normal()*.22,rng.normal()*.35,rng.normal()*.7,rng.normal()*.7,rng.normal()*.4]
    if mode=='A':v[2]=v[4]=0;ids=[0,1,3,5,6];orders=np.arange(2,11,2);extra=[12,14]
    elif mode=='Bs':v[2:5]=0;ids=[0,1,5,6];orders=np.arange(1,8,2);extra=[9,11,13]
    elif mode=='Bg0':v[3]=v[5]=0;ids=[0,1,2,4,6];orders=np.arange(1,6);extra=[6,7,8,9]
    else:v[3]=0;ids=[0,1,2,4,5,6];orders=np.arange(1,7);extra=[7,8,9,10]
    # Keep nonzero acceleration and, in three strata, nonzero active forcing.
    lo=np.array([.12,-2.,-4.,-5.,-8.,-8.,-8.])
    hi=np.array([1.7,2.,4.,5.,8.,8.,8.])
    if sgn==1:lo[1]=.025
    else:hi[1]=-.025
    force_index={'A':3,'Bs':5,'Bg0':4,'B':4}[mode]
    if v[force_index]>=0:
        lo[force_index]=.014;v[force_index]=max(.016,v[force_index])
    else:
        hi[force_index]=-.014;v[force_index]=min(-.016,v[force_index])
    if mode=='B' and i%2:
        if v[2]>0:lo[2]=.022;v[2]=max(v[2],.023)
        else:hi[2]=-.022;v[2]=min(v[2],-.023)
    tscale=np.clip(.6*y/(.2+abs(q)+y*y),.18,.92)
    def expand(pp):
        vv=v.copy();vv[ids]=pp;return vv
    def fun(pp):
        J=coefficients(mode,expand(pp),tscale)
        return np.arcsinh(J[orders])
    r=least_squares(fun,v[ids],bounds=(lo[ids],hi[ids]),x_scale='jac',
                    max_nfev=230,ftol=2e-13,xtol=2e-13,gtol=2e-13)
    ans=expand(r.x)
    co=coefficients(mode,ans,tscale)
    ret=dict(mode=mode,i=i,scale=tscale,nfev=r.nfev,v=ans.tolist(),
             first=max(abs(co[orders])),held=max(abs(co[extra])),
             first_unit=max(abs(co[orders]/tscale**orders)),
             held_unit=max(abs(co[extra]/tscale**np.array(extra))))
    if ret['first']<1e-5:
        ret['arc_spread']=local_check(mode,ans,tscale)
    fp.write(json.dumps(ret)+'\n');fp.flush()
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['A','Bs','Bg0','B'])
    ap.add_argument('shard',type=int);ap.add_argument('shards',type=int);ap.add_argument('--count',type=int,default=180)
    args=ap.parse_args();warnings.filterwarnings('ignore',category=RuntimeWarning)
    with open(f'runs/local_{args.mode}_{args.shard}.jsonl','w') as fp:
        for i in range(args.shard,args.count,args.shards):
            try:one(args.mode,i,fp)
            except ValueError as e:fp.write(json.dumps(dict(i=i,error=str(e)))+'\n')
