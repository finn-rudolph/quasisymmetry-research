"""Dense geometry and held-out residuals for the two rejected quarter-turn examples."""
import json
from decimal import getcontext
import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial.distance import cdist
from closure import ref,slib
from shooting import defects,Kval
from precision_b import integrate

def repeat(x,Q,v):
    points=[]
    rotation=np.eye(3);shift=np.zeros(3)
    for j in range(4):
        points.append(x@rotation.T+shift)
        shift+=rotation@v;rotation=rotation@Q
    return np.concatenate(points),np.linalg.norm(shift),np.linalg.norm(rotation-np.eye(3))
def shape_A():
    y,h,S,g,c,a=map(float,json.load(open('runs/precision.json'))['P'])
    p=np.array([a,0.,g,c]);st=np.array([1.,0.,0.,y,S,0.])
    half=ref(st,p,h,1025,tol=4e-14)
    n=half[-1,9:12].copy();n/=np.linalg.norm(n)
    Rh=2*np.outer(n,n)-np.eye(3);r0=np.diag([-1.,1.,-1.]);ph=half[-1,15:]
    dh=ph-Rh@ph
    x=np.vstack((half[:,15:],half[-2:0:-1,15:]@Rh.T+dh))
    XYZ,gap,err=repeat(x,Rh@r0,dh)
    ob=defects(half[:,:6],p)[:,0]/4
    ob=np.r_[ob,ob[-2::-1]]-ob[0]
    return XYZ,ob,h*8,max(np.sqrt(half[:,0])),gap,err
def shape_B():
    getcontext().prec=70
    P=json.load(open('runs/precision_b.json'))['P']
    T=float(P[-1]);p=np.array([0.,0.,float(P[4]),float(P[5])])
    anch,_=integrate(P,256,48,64)
    def fun(t,z):
        v=np.empty(18)
        if not slib.frhs(np.ascontiguousarray(z),p,v):raise ValueError('chart')
        return v
    rows=[]
    for j,src in enumerate(anch[:-1]):
        st=np.array(src,dtype=float);st[0]**=2
        s=solve_ivp(fun,[0,T/64],st,method='DOP853',t_eval=np.linspace(0,T/64,33)[:-1],
                    rtol=1e-13,atol=3e-15)
        if not s.success:raise ValueError(s.message)
        rows.extend(s.y.T)
    Y=np.array(rows);last=np.array(anch[-1],dtype=float)
    Q=last[6:15].reshape(3,3).T
    XYZ,gap,err=repeat(Y[:,15:],Q,last[15:])
    K=Kval(Y[:,:6],p);K=np.r_[K,K[0]]-K[0]
    return XYZ,K,4*T,max(np.sqrt(Y[:,0])),gap,err

def nonlocal_gap(X,L):
    n=len(X);t=L*np.arange(n)/n;dist=np.inf
    for i in range(0,n,128):
        dt=abs(t[i:i+128,None]-t)
        dd=cdist(X[i:i+128],X)
        dd[np.minimum(dt,L-dt)<.65]=np.inf
        dist=min(dist,dd.min())
    return dist
if __name__=='__main__':
    output={}
    for name,fun in [('A',shape_A),('B',shape_B)]:
        X,R,L,b,gap,fe=fun()
        rec=dict(case=name,points=len(X),length=L,maxk=b,gap=gap,frame=fe,
                 min_nonlocal=nonlocal_gap(X,L),min_half_grid=nonlocal_gap(X[::2],L),
                 obsmin=R.min(),obsmax=R.max())
        print(json.dumps(rec))
        output['xyz'+name]=X;output['res'+name]=R
    np.savez_compressed('runs/profiles.npz',**output)
