"""Test the odd half-map on doubled B families with multiple-shooting variational transport."""
import argparse,glob,json,warnings
import numpy as np
from scipy.optimize import brentq
from shooting import circle_seed,flow
from doubles import Double
from switch import MSection,features

def object_from(r):
    s=Double(circle_seed(.5,1.,r['M']),r['idx'],steps=80)
    s.ss=np.array(r['ss']);s.delta=r['delta']
    return s
def odd(s,v):
    z,p,h=s.unpack(v)
    n=len(z);dim=5
    vscale=np.maximum(np.array([.35,.25,.25,.3,.3]),s.ss[1:])
    eps=2e-6*vscale
    grid=np.tile(z[:,None,:],(1,2*dim,1))
    for i,k in enumerate(range(1,6)):
        grid[:,i,k]+=eps[i];grid[:,i+dim,k]-=eps[i]
    grid[:,:,0]=4*(1-grid[:,:,2]**2-grid[:,:,3]**2)
    oss,ok=flow(grid.reshape(-1,6),p,h/n,96)
    if not all(ok):raise ValueError('multiple-shot tangent failed')
    last=oss[:,0,1:].reshape(n,2*dim,dim)
    mats=((last[:,:dim]-last[:,dim:])/(2*eps[None,:,None])).transpose(0,2,1)
    M=np.eye(5)
    for a in mats:M=a@M
    G=M[np.ix_([2,3],[1,4])]*vscale[[1,4]][None,:]/vscale[[2,3],None]
    sing=np.linalg.svd(G)
    return np.linalg.det(G)/max(1.,sing[1][0]**2),sing[2][-1]*vscale[[1,4]]
def pairs():
    groups={}
    for f in sorted(glob.glob('runs/double_*.jsonl')):
        for l in open(f):
            r=json.loads(l)
            if r.get('scaled_gap',1e8)>1e-6 or r.get('cost',1e8)>1e-7:continue
            s=object_from(r)
            try:r['det']=odd(s,np.array(r['v']))[0]
            except ValueError:continue
            groups.setdefault(r['i'],[]).append(r)
    return [(p,q) for rr in groups.values() for p,q in zip(rr,rr[1:]) if p['det']*q['det']<0]

def one(i,p,q,fp):
    s=object_from(p);s.steps=96
    a=np.array(p['v']);b=np.array(q['v'])
    def ev(t):
        v=(1-t)*a+t*b
        s.delta=p['delta']*(1-t)+q['delta']*t
        v,r=s.solve(v,freeze=[2,p['hold']],maxeval=60,tol=3e-13)
        if max(abs(r.fun))>2e-7:raise ValueError('root branch correction failed')
        de,k=odd(s,v)
        return de,v,k
    t=brentq(lambda t:ev(t)[0],0.,1.,xtol=2e-9)
    de,v,ker=ev(t)
    if abs(de)>2e-6:raise ValueError('discontinuous bracket')
    z,par,h=s.unpack(v)
    out,ok=flow(z[-1],par,h/s.M,192)
    if not ok[0]:raise ValueError('end')
    end=out[0,0].copy();end[[1,2,5]]=0
    base=np.vstack([z,end,z[:0:-1]*np.array([1,-1,-1,1,1,-1])])
    B=MSection('B',(base,par,2*h),steps=72)
    anchor=2 if abs(ker[0])/s.ss[2]>abs(ker[1])/s.ss[5] else 6
    dv=ker[0 if anchor==2 else 1]
    vv=B.z0.copy()
    for j,ep in enumerate([.012,.03,.07,.14,.26,.42,.68,1.,1.4,2.]):
        if j==0:vv[2],vv[6]=ker*ep
        vv[anchor]=ep*dv
        vv,r=B.solve(vv,freeze=[p['hold'],anchor],maxeval=120,tol=2e-12)
        met=B.metrics(vv,nout=16,refine=6)
        fp.write(json.dumps(dict(i=i,amp=ep,source=[p['i'],p['amp'],q['amp']],det=de,M=B.M,
             v=vv.tolist(),ss=B.ss.tolist(),cost=np.linalg.norm(r.fun),**features(B,vv),**met))+'\n');fp.flush()
        if met.get('scaled_gap',1e8)>3e-5 or np.linalg.norm(r.fun)>2e-6:break
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    a=ap.parse_args();warnings.filterwarnings('ignore',category=RuntimeWarning)
    rs=pairs()
    with open(f'runs/asym_{a.shard}.jsonl','w') as fp:
        for i in range(a.shard,len(rs),a.shards):
            try:one(i,*rs[i],fp)
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(i=i,error=str(e)))+'\n')
