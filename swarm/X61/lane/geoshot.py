"""Use pure-d shape fits as starting data for regular period-map Newton."""
import argparse,glob,json,warnings
import numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator
from shooting import Shoot
from geometry_b import Geometry
from survey import report

def make(row,M,eps,exact_radius=False):
    G=Geometry(row['typ'],row['N'],1024,'d',weight=0.,fixed_d=row['d_fixed'])
    Z,d,g=G.calc(np.array(row['v']),'states')
    t,u,m,st,w,x,y,S,A=Z.T
    if row['typ']=='stops':
        # Open both stops before regular shooting. Exact E still holds.
        u=u+eps**2/4;m=m+eps*np.mean(u)*np.sin(2*t+.2)
        def D(f):return G.D(f[None,:])[0]
        w=1/u;R=1-w/4
        st=np.hypot(D(u),D(m))/(2*u*np.sqrt(R))
        x=-D(np.log(u))/(2*st);y=D(m)/(2*u*st)
        S=(x*D(y)-y*D(x))/st+(1+R)*y;A=D(S)/st
    z=np.stack([w,m,x,y,S,A],axis=1)
    tt=np.r_[0,np.cumsum(np.pi/G.n*(st+np.roll(st,-1)))]
    per=tt[-1]
    spl=CubicSpline(tt,np.vstack([z,z[0]]),bc_type='periodic')
    roots=CubicSpline(tt,np.r_[x,x[0]],bc_type='periodic').roots(extrapolate=False)
    zs=spl(roots);ok=np.where((abs(zs[:,3])>.08)&(abs(zs[:,3])<.998))[0]
    if not len(ok):raise ValueError('no admissible x section')
    t0=roots[ok[np.argmax(abs(spl(roots[ok],1)[:,2]))]]
    times=(t0+per*np.arange(M)/M)%per
    nodes=spl(times);offset=nodes[0,1]
    if exact_radius:
        # On long, nonuniformly sampled loops a cubic Cartesian interpolant
        # can overshoot the unit p disk. Interpolate positive w monotonically
        # and reconstruct the radius from energy in that case.
        ws=PchipInterpolator(tt,np.r_[w,w[0]])(times)
        nodes[:,2:4]*=(np.sqrt(1-ws/4)/np.hypot(nodes[:,2],nodes[:,3]))[:,None]
    # Recenter through the chosen section; base c = d times the weighted mean m.
    bar=np.sum(m*w*st)/np.sum(w*st)
    if abs(d)<.005:d=.075
    nodes[:,1]-=offset;nodes[0,2]=0
    nodes[:,0]=4*(1-(nodes[:,2:4]**2).sum(axis=1))
    return nodes,np.array([0.,d,0.,d*(bar-offset)]),per
def one(i,row,fp):
    s=Shoot('B',make(row,28,.12),steps=48)
    for anchor in [0,2]:
        v,r=s.solve(freeze=[anchor,3],maxeval=180,tol=2e-12)
        if np.linalg.norm(r.fun)<1e-6:
            s.steps=128;v,r=s.solve(v,freeze=[anchor,3],maxeval=40,tol=2e-12)
        report(fp,'pure-d-shot',i,s,v,r,True,[row['i'],row['typ'],anchor])
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    a=ap.parse_args();warnings.filterwarnings('ignore',category=RuntimeWarning)
    rows=[r for f in sorted(glob.glob('runs/pured_*.jsonl')) for l in open(f) if (r:=json.loads(l)).get('N')==14]
    with open(f'runs/geoshot_{a.shard}.jsonl','w') as fp:
        for i in range(a.shard,len(rows),a.shards):
            try:one(i,rows[i],fp)
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(i=i,error=str(e)))+'\n')
