"""Optimize invertible diagonal velocity rescaling on the same thrice-punctured pencil."""
from collections import defaultdict
from random import Random
import argparse
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import csr_matrix
from flint import nmod_poly
from line6_reduce import originals,NAMES,LABELS,stats

def collect(f,p,root):
    groups=defaultdict(dict)
    for e,cf in f.terms():groups[tuple(map(int,e[:-1]))][int(e[-1])]=int(cf)
    rows=[]
    for m,co in groups.items():
        lo,hi=min(co),max(co)
        ps=[co.get(j,0) for j in range(hi+1)]
        q=nmod_poly(ps,p);b=nmod_poly([-root,1],p);p0=nmod_poly([0,1],p)
        vr=0;reduced=q//(p0**lo)
        while not reduced(root):
            reduced=reduced//b;vr+=1
        rows.append((m,(lo,vr,-hi),reduced))
    return rows

def optimize(data,inf):
    nr=len(data);n=8+3*nr
    mats=[];rhs=[]
    for idx,terms in enumerate(data.values()):
        for j in range(3):
            for m,v,_ in terms:
                row=[0]*n
                if j<2:row[4*j:4*j+4]=[-x for x in m]
                else:row[:8]=[*m,*m]
                row[8+3*idx+j]=-1
                mats.append(row);rhs.append(v[j]-(sum(m) if j==inf else 0))
    res=milp(c=[0]*8+[1]*(3*nr),integrality=[1]*8+[0]*(3*nr),bounds=Bounds([-6]*8+[-np.inf]*(3*nr),[6]*8+[np.inf]*(3*nr)),
             constraints=LinearConstraint(csr_matrix(mats),-np.inf,rhs),options={'time_limit':12})
    if res.x is None:raise RuntimeError(res.message)
    shifts=np.rint(res.x[:8]).astype(int)
    shifts=np.array([shifts[:4],shifts[4:],-shifts[:4]-shifts[4:]])
    degrees={}
    for name,terms in data.items():
        m=np.array([t[0] for t in terms]);v=np.array([t[1] for t in terms]);new=v+m@shifts.T
        d=[max(-new[:,j]+(m.sum(axis=1) if j==inf else 0)) for j in range(3)]
        degrees[name]=int(sum(d))
    return res,shifts,degrees

def change(R,terms,inf,sh,p,root):
    lam=nmod_poly([0,1],p);one=nmod_poly([1],p)
    n,d=((one,lam) if inf==0 else (one+root*lam,lam) if inf==1 else (lam,one))
    forms=[n,n-root*d,d]
    orders=[tuple(v[j]+sum(int(a)*int(b) for a,b in zip(m,sh[j])) for j in range(3)) for m,v,free in terms]
    mins=[min(t[j] for t in orders) for j in range(3)]
    out={}
    for (m,v,F),ordr in zip(terms,orders):
        deg=F.degree()
        h=sum((int(F[j])*n**j*d**(deg-j) for j in range(deg+1)),nmod_poly([],p))
        for z,k,low in zip(forms,ordr,mins):h*=z**(k-low)
        for j,coef in enumerate(h):
            if coef:out[m+(j,)]=int(coef)
    return R.from_dict(out)

def run(p):
    R,polys,gs,_=originals(p)
    root=Random(79231).randrange(1,65000)
    data={k:collect(v,p,root) for k,v in polys.items()}
    base_cost=sum(f.total_degree() for f in polys.values())
    choices=[]
    for inf in (0,1,2):
        res,sh,degs=optimize(data,inf)
        print('infinity at',('0','root','infinity')[inf],'solver',res.message,'bound',res.mip_dual_bound,'shifts',sh.tolist(),'degrees',degs,'total',sum(degs.values()),'baseline',base_cost,flush=True)
        choices.append((sum(degs.values()),inf,sh,degs))
    _,inf,sh,degs=min(choices,key=lambda z:z[0])
    for k,terms in data.items():
        f=change(R,terms,inf,sh,p,root)
        assert f.total_degree()==degs[k]
        print('transformed row',k,stats(f),'original',stats(polys[k]),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('prime',type=int,default=65537,nargs='?');run(p.parse_args().prime)
