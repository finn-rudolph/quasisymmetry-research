"""Search for symmetric projected B returns with two ordinary cusps.
One cusp is inside the half orbit. Both endpoints must be symmetry sections.
"""
import argparse,json,warnings
import numpy as np
from scipy.optimize import least_squares
from cusp_b import arc
from shooting import Kval

def global_par(V):
    h,phi,M,g=V
    c=phi/4+g/32+g*M*M/2
    return np.array([h,phi,g*M,g]),np.array([0.,0.,g,c]),h*phi/8-2*c*M-M*phi/4
def residual(V,counts,dt,scale):
    v,p,k0=global_par(V);M=V[2];ends=[]
    for side,n in zip([1,-1],counts):
        ok,Y=arc(v,side,n,dt)
        if not ok:return np.full(4,1e3),None
        ends.append(Y)
    YY=np.array(ends)
    return np.column_stack([YY[:,2]+M,YY[:,6]]).ravel()/scale,YY

def starts(n):
    rng=np.random.default_rng(399174)
    bins={}
    for i in range(n):
        h,phi,M,absg=np.exp(rng.uniform(np.log([.16,.025,.02,.035]),np.log([3.6,4.,2.,32.])))
        phi*=rng.choice([-1,1]);g=absg*rng.choice([-1,1])
        if i%6==0:M*=-1
        v=np.array([h,phi,M,g]);counts=((1,1) if i%4 else (1,2))
        r,Y=residual(v,counts,.009,np.ones(4))
        if Y is None or min(Y[:,0])<.10 or max(Y[:,1])>3.98:continue
        scale=np.tile([max(.25,abs(M),np.max(abs(Y[:,2]))),max(.25,np.max(abs(Y[:,6])))],2)
        bins.setdefault(counts,[]).append((np.linalg.norm(r/scale),i,v,counts,scale))
    return bins
def one(row,force,fp,eligible):
    mismatch,idx,V,counts,scale=row;signs=np.sign(V)
    # Logarithms maintain genuine cusps with nonzero M and nonzero g.
    lo=np.log([.12,.008,.012,.015]);hi=np.log([6.,15.,4.,90.])
    ids=np.arange(1,4) if force else np.arange(4)
    def expand(v):
        ans=V.copy();ans[ids]=signs[ids]*np.exp(v)
        if force:
            _,p,_=global_par(ans);ans[0]=2*ans[2]*(1+8*p[3]/ans[1])
        return ans
    def fun(v,dt):
        x=expand(v)
        if not .085<abs(x[0])<7.:return np.full(4,1e3+min(1e3,abs(x[0])))
        return residual(x,counts,dt,scale)[0]
    v0=np.log(abs(V[ids]))
    if force and not .085<abs(expand(v0)[0])<7.:
        fp.write(json.dumps(dict(idx=idx,force=force,eligible=eligible,skipped='forced orientation outside chart'))+'\n');return
    r=least_squares(fun,v0,args=(.009,),bounds=(lo[ids],hi[ids]),max_nfev=110,xtol=1e-12,
                    ftol=1e-12,gtol=1e-12,diff_step=3e-6,x_scale='jac')
    if max(abs(r.fun))<1e-5:
        r=least_squares(fun,r.x,args=(.0025,),bounds=(lo[ids],hi[ids]),max_nfev=45,
                        xtol=2e-13,ftol=2e-13,gtol=2e-13,diff_step=4e-7,x_scale='jac')
    ans=expand(r.x);v,p,k0=global_par(ans)
    rem,Y=residual(ans,counts,.0015,scale)
    rec=dict(idx=idx,force=force,counts=counts,eligible=eligible,start=V.tolist(),v=ans.tolist(),
             initial=mismatch,gap=max(abs(rem)),cost=np.linalg.norm(r.fun),c=p[3],K_cusp=k0)
    if Y is not None:
        Ks=[k0]
        for side,T in zip([1,-1],Y[:,0]):
            for t in np.linspace(T/24,T,24):
                ok,out=arc(v,side,0,.0015,t)
                if ok:
                    out[2]+=ans[2];Ks.append(Kval(out[None,1:],p)[0])
        rec.update(Kmax=max(abs(np.array(Ks))),times=Y[:,0].tolist())
    fp.write(json.dumps(rec)+'\n');fp.flush()

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    a=ap.parse_args();warnings.filterwarnings('ignore',category=RuntimeWarning)
    groups=starts(2200);eligible=sum(map(len,groups.values()));pool=[]
    for vals in groups.values():
        best=sorted(vals,key=lambda z:z[0])[:30];ids={z[1] for z in best}
        pool+=best+[z for z in vals if z[1] not in ids][:30]
    with open(f'runs/cusppair_{a.shard}.jsonl','w') as fp:
        for j in range(a.shard,len(pool),a.shards):
            for force in [False,True]:
                try:one(pool[j],force,fp,eligible)
                except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(idx=pool[j][1],error=str(e)))+'\n')
