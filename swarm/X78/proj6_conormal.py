"""Conormal velocity boundary at v=1 on eta=u(u+1), using h²=0.

Here h is the velocity homogenizer. The code evaluates df in the three normals
da, d(eta-u(u+1)), dh, retaining a power series in u about an indicated place.
All full profile and position parameters can remain symbolic.
"""
import argparse
from functools import lru_cache
from math import factorial
from itertools import combinations
from flint import fmpq,fmpq_mpoly_ctx

from proj6 import rt,PARAMS
from proj6_syzygies import boundary,EXP_T,NAMES,DEG


class Jet:
    def __init__(self,order,point,prec,omega):
        self.order=order
        self.prec=prec
        self.names=('s','t','ti','c','ci','d','di')+tuple(sorted(PARAMS))
        self.R=fmpq_mpoly_ctx.get(self.names)
        self.G=dict(zip(self.names,self.R.gens()))
        if omega is not None:self.G['omF']=self.R.constant(omega)
        self.z=self.R.constant(0)
        self.one=self.R.constant(1)
        s,t,ti,c,ci,d,di=self.R.gens()[:7]
        self.x=s+point
        up=self.x;vp=self.one;eta=up*(1+up)
        init=[self.one,ti,self.z,self.z,t*c,d*ti,t*c*up,d*ti*vp,c*d*eta]
        self.state={k:[(b,self.one if k=='gb0' else self.z)] for k,b in zip(rt.STATE,init)}
        self.inv={'u0':('K0',self.one),'ub0':('Kb0',t),'q0':('Q0',ti*ci),'qb0':('Qb0',t*di)}

    def clean(self,f):
        data={}
        for ex,co in f.terms():
            if ex[0]>self.prec:continue
            ex=list(ex)
            for i in (1,3,5):
                m=min(ex[i],ex[i+1]);ex[i]-=m;ex[i+1]-=m
            k=tuple(ex)
            data[k]=data.get(k,0)+co
        return self.R.from_dict(data)

    @lru_cache(None)
    def product(self,mon,n,eh):
        if not mon: return self.R.constant(int(n==0 and eh==0))
        if len(mon)==1:return self.state[mon[0]][n][eh]
        ans=self.z
        for k in range(n+1):
            for j in range(eh+1):
                ans+=self.state[mon[0]][k][j]*self.product(mon[1:],n-k,eh-j)
        return self.clean(ans)

    def prep(self,terms,degree,imag):
        out=[[],[]]
        for n,de,mon in terms:
            wt=0;ip=imag;fac=self.R.constant(fmpq(n,de));m=[]
            for k,p in mon:
                if k=='I':ip+=p
                elif k in PARAMS:fac*=self.G[k]**p
                else:
                    if k=='J':wt+=2*p;ip-=p
                    elif k.startswith('Q'):wt+=p*int(k.lstrip('Qb'))
                    elif k in ('g0','gb0'):wt+=p
                    m.extend([k]*p)
            if degree-wt not in (0,1):continue
            assert ip%2==0
            fac*=(-1)**((ip//2)%2)
            out[degree-wt].append((tuple(m),fac))
        return out

    def ev(self,poly,n,eh):
        return self.clean(sum((c*self.product(m,n,eh-d) for d in range(eh+1) for m,c in poly[d]),self.z))

    def go(self):
        flow={k:self.prep(rt.DATA[k],d,i) for k,d,i in [('Q2',2,0),('Qb2',2,0),('ImQQ3',3,1)]}
        N=self.order+6
        ST=self.state
        for q in range(N+1):
            for inv,(k,iv) in self.inv.items():
                if not q:ST[inv]=[(iv,self.z)]
                else:
                    a=[]
                    for eh in (0,1):
                        f=sum((ST[k][i][j]*ST[inv][q-i][eh-j] for i in range(1,q+1) for j in range(eh+1)),self.z)
                        a.append(self.clean(-iv*f))
                    ST[inv].append(tuple(a))
            if q==N:break
            Q2,Qb2,Im=([self.ev(flow[k],q,v) for v in (0,1)] for k in ('Q2','Qb2','ImQQ3'))
            ST.setdefault('Q2',[]).append(Q2);ST.setdefault('Qb2',[]).append(Qb2)
            rhs=[]
            for eh in (0,1):
                P=lambda *m:self.product(tuple(m),q,eh)
                HP=lambda *m:(self.product(tuple(m),q,eh-1) if eh else self.z)
                vals=(P('g0')-2*HP('Kb0','Q0'),P('gb0')-2*HP('K0','Qb0'),
                      -2*HP('gb0','Q0'),-2*HP('g0','Qb0'),P('Q1'),P('Qb1'),Q2[eh],Qb2[eh],
                      (P('Q2','Qb1')-P('Qb2','Q1'))/2+Im[eh])
                rhs.append(vals)
            for j,k in enumerate(rt.STATE):
                ST[k].append(tuple(self.clean(v[j]/(q+1)) for v in rhs))
        for base in ('Q','Qb'):
            for j in range(2,7):
                arr=[tuple(v*(factorial(i+j)//factorial(i)) for v in ST[base+'0'][i+j]) for i in range(self.order+1)]
                if j==2:assert all(a==tuple(b) for a,b in zip(arr,ST[base+'2']))
                ST[base+str(j)]=arr
        t,ti,c,ci,d,di=self.R.gens()[1:7]
        out={}
        for name,deg,tp in zip(NAMES,DEG,EXP_T):
            terms=rt.DATA['Xi'] if name=='Xi' else rt.RES[name]
            f=self.prep(terms,deg, -1 if '_W' in name else 0)
            mult=ci*di*(ti**tp if tp>=0 else t**(-tp))
            for j in range(self.order+1):
                assert not self.ev(f,j,0),(name,j)
                out[name,j]=self.clean(mult*self.ev(f,j,1)*factorial(j))
        return out

    def normals(self,P,C):
        x=self.x
        t,ti,c,ci,d,di=self.R.gens()[1:7]
        g=(self.G['omF']-4)*ti*ci*di/16
        result={}
        for key,f in P.items():
            A=self.z;B=self.z
            for (aa,u,v,z,gg),co in f.terms():
                assert z%2==0
                zz=z//2
                b=(x+1)**u*(x-1)**v*g**gg*co
                if aa==1:A+=b*(x*(x+1))**zz
                elif aa==0 and zz:B+=b*zz*(x*(x+1))**(zz-1)
            result[key]=(self.clean(A),self.clean(B),C[key])
        return result

    def val(self,f):
        return min((e[0] for e,co in f.terms()),default=self.prec+1)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--order',type=int,default=1)
    ap.add_argument('--prec',type=int,default=7)
    ap.add_argument('--point',type=int,default=0)
    ap.add_argument('--omF',type=int)
    ns=ap.parse_args()
    jet=Jet(ns.order,ns.point,ns.prec,ns.omF)
    C=jet.go()
    P=boundary(ns.order)
    norms=jet.normals(P,C)
    best=None
    for k,l in combinations(norms,2):
        a,b,c=norms[k]; A,B,C=norms[l]
        det=jet.clean(a*B-b*A);v=jet.val(det)
        if best is None or v<best[0]:best=(v,k,l,det)
    v2,k,l,J=best
    lc=jet.R.from_dict({(0,*ex[1:]):co for ex,co in J.terms() if ex[0]==v2})
    print('leading two-minor coefficient',lc,flush=True)
    a,b,c=norms[k]; A,B,C=norms[l]
    delta1=jet.clean(b*C-c*B);delta2=jet.clean(c*A-a*C)
    ds=[jet.val(jet.clean(j*delta1+b*delta2+c*J)) for j,b,c in norms.values()]
    print('point',ns.point,'precision',ns.prec,'omega_F',ns.omF,'order',ns.order,flush=True)
    print('pivot',k,l,'two-minor order',v2,'three-minor orders',dict(zip(norms,ds)),flush=True)
    print('guaranteed conormal h-image length in original eta coordinates',min(ds)-v2,flush=True)

if __name__=='__main__':main()
