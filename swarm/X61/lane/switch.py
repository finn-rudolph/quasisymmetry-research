"""Switch from symmetric B returns at candidate odd unit multipliers."""
import argparse,glob,json,warnings
import numpy as np
from scipy.optimize import brentq
from bifurcation import border,fix,end,state
from shooting import Shoot,flow,Kval,adaptive

def brackets():
    return [r for f in sorted(glob.glob('runs/bif_*.jsonl')) for l in open(f)
            if 1 in (r:=json.loads(l))['brackets']]
def get_root(rec,n=960):
    p,q=np.array(rec['P']),np.array(rec['prev']);which=rec['which']
    def evaluate(t):
        P,err=fix(q+t*(p-q),[0,1],n=n,cap=100)
        dets=border(P,n)
        if dets is None or err>1e-8:raise ValueError('failed on interpolated branch')
        return P,dets[1]
    try:t=brentq(lambda t:evaluate(t)[1],0.,1.,xtol=2e-9)
    except ValueError:return (p+q)/2,1e6
    V,det=evaluate(t)
    return V,abs(det)

def branch_seed(P,eps=1.,M=20,n=1600):
    z,p,h=state(P);S=z[4]
    scales=np.array([.32,max(.12,abs(S)/h)])
    zz=np.tile(z,(4,1))
    for j,k in enumerate([2,5]):
        zz[j,k]+=1e-5*scales[j];zz[j+2,k]-=1e-5*scales[j]
    zz[:,0]=4*(1-zz[:,2]**2-zz[:,3]**2)
    Y,ok=flow(zz,p,h,n)
    if not all(ok):raise ValueError('half variation failed')
    B=((Y[:2,0]-Y[2:,0])/(2e-5))[:,[3,4]].T
    kern=np.linalg.svd(B)[2][-1]*scales
    # Reversal doubles the half-period trajectory; avoid unstable propagation
    # over twice the shooting interval when constructing the base mesh.
    hh,ok=flow(z,p,h,n//(M//2),M//2)
    if not ok[0]:raise ValueError('base mesh failed')
    past=np.vstack([z,hh[0]])
    refl=np.array([1.,-1.,-1.,1.,1.,-1.])
    nodes=np.vstack([past,past[-2:0:-1]*refl])
    return (nodes,p,2*h),kern

class MSection(Shoot):
    """Gauge d=0; m=0 is the phase section and x(0) is free."""
    def pack(self,z,par,h):
        v=super().pack(z,par,h);v[2]=z[0,2];return v
    def unpack(self,v):
        z,p,h=super().unpack(v)
        z[0,2]=v[2];z[0,0]=4*(1-z[0,2]**2-z[0,3]**2);p[1]=0.
        return z,p,h

def features(s,v):
    z,p,h=s.unpack(v)
    sam,ok=flow(z,p,h/s.M,12,16)
    if not all(ok):return {}
    allz=np.concatenate([z[:,None,:],sam[:,:-1]],axis=1).reshape(-1,6)
    w,m=allz[:,:2].T
    dc=p[1]+p[2]*np.sum(w*m)/np.sum(w)
    # Normalization has the same parameter dimension for d and rho*g.
    rho=np.sqrt(np.sum(w*((m-np.sum(w*m)/np.sum(w))**2+1/w**2))/np.sum(w))
    return dict(centered_d=dc,relative_d=abs(dc)/max(1e-20,np.hypot(dc,p[2]*rho)),rho=rho)

def run(i,rec,fp):
    P,err=get_root(rec)
    if err>3e-4:
        fp.write(json.dumps(dict(i=i,stage='root-failed',err=err))+'\n');return
    seed,ker=branch_seed(P)
    nodes,par,h=seed;g=par[2]
    s=MSection('B',seed,steps=64)
    # Fix the section coordinate where the odd mode has its larger normalized component.
    xvar,Avar=ker
    anchor=2 if abs(xvar)/.32>.4*abs(Avar)*h/max(.4,abs(nodes[0,4])) else 6
    delta=(xvar if anchor==2 else Avar)
    fixed=1-rec['which']
    v=s.z0.copy()
    fp.write(json.dumps(dict(i=i,stage='switch',P=P.tolist(),err=err,kernel=ker.tolist(),
                             source=[rec['i'],rec['which'],rec['sgn'],rec['j']],anchor=anchor))+'\n')
    for j,ep in enumerate([.015,.04,.09,.18,.34,.55,.85,1.2,1.75,2.5,3.5,5.,7.]):
        if j==0:
            v[2]=ep*xvar;v[6]=ep*Avar
        v[anchor]=s.z0[anchor]+ep*delta
        v,r=s.solve(v,freeze=[fixed,anchor],maxeval=100,tol=2e-12)
        met=s.metrics(v,nout=16,refine=8);extra=features(s,v)
        fp.write(json.dumps(dict(i=i,stage='orbit',amp=ep,M=s.M,v=v.tolist(),ss=s.ss.tolist(),
               cost=np.linalg.norm(r.fun),anchor=anchor,fix=fixed,**extra,**met))+'\n');fp.flush()
        if met.get('scaled_gap',1e15)>3e-5 or np.linalg.norm(r.fun)>1e-6:break
if __name__=='__main__':
    warnings.filterwarnings('ignore',category=RuntimeWarning)
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    a=ap.parse_args();rs=brackets()
    with open(f'runs/switch_{a.shard}.jsonl','w') as fp:
        for i in range(a.shard,len(rs),a.shards):
            try:run(i,rs[i],fp)
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(i=i,stage='error',error=str(e)))+'\n')
