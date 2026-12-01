"""Search both moments and continue toward g=0 on genuinely asymmetric B returns."""
import argparse,glob,json,warnings
import numpy as np
from scipy.interpolate import CubicSpline
from shooting import Shoot,circle_seed,flow
from switch import MSection,features
from filters import Filter

def seeds():
    groups={}
    for f in sorted(glob.glob('runs/asym_*.jsonl')):
        for l in open(f):
            r=json.loads(l)
            if (r.get('scaled_gap',1e6)<1e-6 and r.get('cost',1e6)<1e-7 and
                r.get('relative_d',0)>1e-3 and r['Rmin']>1e-4):
                groups.setdefault(r['i'],[]).append(r)
    return [max(rr,key=lambda z:z['relative_d']) for rr in groups.values()]
def change_phase(row,M=28):
    b=MSection('B',circle_seed(.5,1.,row['M']))
    z,p,h=b.unpack(np.array(row['v']))
    O,ok=flow(z,p,h/b.M,12,32)
    if not all(ok):raise ValueError('sampling')
    ZZ=np.concatenate([z[:,None,:],O[:,:-1]],axis=1).reshape(-1,6)
    Z=np.vstack((ZZ,ZZ[0]))
    tt=np.linspace(0,h,len(Z))
    spl=CubicSpline(tt,Z,axis=0,bc_type='periodic')
    roots=CubicSpline(tt,Z[:,2],bc_type='periodic').roots(extrapolate=False)
    rs=spl(roots);candidates=np.where(rs[:,3]>.03)[0]
    if not len(candidates):raise ValueError('phase')
    # Favor a transverse section where the new d is appreciably nonzero.
    scores=abs(spl(roots,1)[:,2])*abs(rs[:,1])
    t=roots[candidates[np.argmax(scores[candidates])]]
    ZZ=spl((t+np.arange(M)*h/M)%h)
    offset=ZZ[0,1]
    ZZ[:,1]-=offset;ZZ[0,2]=0.
    p=p.copy();p[3]-=p[1]*offset+p[2]*offset**2/2;p[1]+=p[2]*offset
    ZZ[:,0]=4*(1-(ZZ[:,2:4]**2).sum(axis=1))
    return ZZ,p,h
def record(fp,s,v,r,mode,i,tag):
    met=s.metrics(v,nout=16,refine=8)
    fp.write(json.dumps(dict(mode=mode,i=i,tag=tag,M=s.M,v=v.tolist(),ss=s.ss.tolist(),
                    cost=np.linalg.norm(r.fun),**features(s,v),**met))+'\n');fp.flush()
    return met
def one(i,row,fp):
    s=Shoot('B',change_phase(row),steps=72);v,r=s.solve(freeze=[0,1],maxeval=50,tol=1e-12)
    met=record(fp,s,v,r,'phase',i,row['i'])
    if met.get('scaled_gap',1e8)>2e-5 or np.linalg.norm(r.fun)>1e-6:return
    base=v.copy()
    # Two coordinate slices: d fixed in this section gauge or torsion fixed initially.
    for anchor in [2,0]:
        vv=base.copy()
        for ratio in [.90,.76,.60,.44,.31,.20,.12,.06,.025,0.]:
            vv[3]=base[3]*ratio
            vv,r=s.solve(vv,freeze=[anchor,3],maxeval=110,tol=2e-12)
            met=record(fp,s,vv,r,'g-cont',i,[anchor,ratio])
            if np.linalg.norm(r.fun)>1e-6 or met.get('scaled_gap',1e8)>1e-5:break
    # Test the real moment all around the orbit, then in square point filters.
    s.real_scale=max(.25,np.std(s.observation(*s.unpack(base)[:2])))
    vv=base.copy()
    for weight in [.02,.14,1.]:
        s.weight=weight
        vv,r=s.solve(vv,maxeval=130,bounds={0:(.055,.998),1:(np.log(.25),np.log(25))})
        record(fp,s,vv,r,'full',i,weight)
    for j in [0,1]:
        z,p,h=s.unpack(base)
        F=Filter('B',(z,p,h),([s.M//8,s.M//3] if j==0 else [s.M//4,s.M*5//8]),0,steps=64)
        vv,r=F.solve(maxeval=160,bounds={0:(.055,.998),1:(np.log(.25),np.log(25))})
        record(fp,F,vv,r,'point',i,j)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    a=ap.parse_args();warnings.filterwarnings('ignore',category=RuntimeWarning)
    rows=seeds()
    with open(f'runs/asymsearch_{a.shard}.jsonl','w') as fp:
        for i in range(a.shard,len(rows),a.shards):
            try:one(i,rows[i],fp)
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(i=i,error=str(e)))+'\n')
