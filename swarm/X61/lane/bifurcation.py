"""Locate possible symmetry-breaking of projected B orbits by the linear half map."""
import argparse,glob,json,warnings
import numpy as np
from scipy.optimize import least_squares,root
from shooting import flow,Shoot,circle_seed,adaptive,Kval
from filters import restore

def state(P):
    y,lh,S,g,c=P
    return np.array([4*(1-y*y),0.,0.,y,S,0.]),np.array([0.,0.,g,c]),np.exp(lh)
def end(P,n=640):
    z,p,h=state(P)
    last,ok=flow(z,p,h,n)
    return last[0,0] if ok[0] else None

def border(P,n=640):
    z,p,h=state(P)
    # Variations at fixed E, at the transverse horizontal section m=0.
    free=np.array([3,4,2,5]); scales=np.maximum([.14,.25,.25,.2],abs(z[free]))
    eps=3e-6*scales
    zz=np.tile(z,(8,1))
    for j,coord in enumerate(free):
        zz[j,coord]+=eps[j];zz[4+j,coord]-=eps[j]
    zz[:,0]=4*(1-zz[:,2]**2-zz[:,3]**2)
    out,ok=flow(zz,p,h,n)
    if not all(ok):return None
    B=(out[:4,0]-out[4:,0]).T/(2*eps)
    e=end(P,n)
    if e is None:return None
    w,m,x,y,S,A=e
    b=(S-w*y/2)/(x*x+y*y)
    q=(2*y-b)*y-w/4
    if abs(y)<1e-7:return None
    f=np.array([(b-2*y)*x,A,q,w*(p[3]-p[2]*(m*m+w**-2)/2)])
    M=B[free]-np.outer(f,B[1]/(2*y/w))
    blocks=[M[:2,:2],M[:2,2:],M[2:,:2],M[2:,2:]]
    return [float(np.linalg.det(B)/max(1.,np.linalg.norm(B,ord=2)**2)) for B in blocks]

def fix(P,hold,n=640,cap=60):
    """hold two indices of y,log half-period,S,g,c."""
    ids=np.delete(np.arange(5),hold)
    old=np.array(P)
    def expand(q):
        V=old.copy();V[ids]=q;return V
    sscale=max(.15,abs(old[2]));w=4*(1-old[0]**2)
    sc=[max(.3,2*old[0]*np.exp(old[1])/w),.5,max(.3,abs(old[2])/np.exp(old[1]))]
    def f(q):
        e=end(expand(q),n)
        return (e[[1,2,5]]/sc if e is not None else np.full(3,1e5))
    lo=np.array([.05,np.log(.05),-1e4,-2e5,-2e5]);hi=-lo
    hi[:2]=[.998,np.log(22.)]
    if np.any(old<lo) or np.any(old>hi):return old,1e10
    r=least_squares(f,old[ids],bounds=(lo[ids],hi[ids]),x_scale='jac',max_nfev=cap,
                    ftol=2e-12,xtol=2e-12,gtol=2e-12)
    return expand(r.x),max(abs(r.fun))

def starts():
    out=[]
    for row in map(json.loads,open('runs/ac_0.jsonl')):
        if row.get('scaled_gap',1e8)<1e-6 and abs(row['par'][0])<1e-12:
            z,p,h=restore(row,'A');s=np.sqrt(z[0,3]**2+.25)
            out.append([z[0,3]/s,np.log(h*s),z[0,4]/s**3,p[2]/s**7,p[3]/s**3])
    for f in sorted(glob.glob('runs/br_*.jsonl')):
        for row in map(json.loads,open(f)):
            if row.get('scaled_gap',1e8)<1e-6 and row['kind']=='B-oval':
                z,p,h=restore(row,'B')
                if abs(z[0,5])<1e-3:out.append([z[0,3],np.log(h/2),z[0,4],p[2],p[3]])
    return out

def one(i,P0,fp):
    P0,err=fix(P0,[0,1])
    if err>2e-8:return
    for which in [0,1]:
        for sgn in [-1,1]:
            P=P0.copy();prev=None;Q=None
            for j in range(32):
                if j:
                    Q=P.copy()
                    Q[which]+=sgn*(.012 if which==0 else .048)
                    if not .12<Q[0]<.993:break
                    Q,err=fix(Q,[0,1])
                    if err>1e-7:break
                    # Discontinuous jumps do not establish a bifurcation bracket.
                    if np.linalg.norm((Q[2:]-P[2:])/np.maximum(abs(P[2:]),.5))>2.2:break
                    old=P;P=Q
                b=border(P)
                if b is None:break
                rec=dict(i=i,j=j,which=which,sgn=sgn,P=P.tolist(),dets=b,
                         err=err,brackets=[])
                if prev is not None:
                    for k in [0,1,2,3]:
                        if prev[k]*b[k]<0:rec['brackets'].append(k)
                    if rec['brackets']:rec['prev']=old.tolist()
                fp.write(json.dumps(rec)+'\n')
                prev=b
        fp.flush()
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    a=ap.parse_args();rows=starts();warnings.filterwarnings('ignore',category=RuntimeWarning)
    with open(f'runs/bif_{a.shard}.jsonl','w') as fp:
        for i in range(a.shard,len(rows),a.shards):one(i,rows[i],fp)
