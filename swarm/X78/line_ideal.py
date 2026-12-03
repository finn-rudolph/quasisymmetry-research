"""Guarded generic position-line and product slices, differentiating before slicing.

The four velocities remain polynomial variables. Positions are rational functions
of an independent fifth variable y. The scalar Laurent denominators below are
units on the chosen position chart. The Bishop trajectory moves freely off the
position slice during jet evaluation.
"""
import argparse
from collections import defaultdict
from functools import lru_cache
from itertools import permutations
from math import factorial
from pathlib import Path
import random
from flint import nmod_mpoly_ctx
from fibre_ideal import Taylor, rt, grouped, NAMES, LOWER
from proj6 import load_rows
from qslib import msolve

HERE=Path(__file__).resolve().parent
NAMES5=(*NAMES,'y')

class Ring:
    def __init__(self,p,places):
        self.r=nmod_mpoly_ctx.get(NAMES5,modulus=p)
        self.p=p
        self.y=self.r.gen(4)
        self.zeros=(0,)*len(places)
        self.bases=[self.y-r for r in places]
        self.zero=self.r.constant(0)
        self.one=self.r.constant(1)
    def constant(self,n):return Elem(self,self.r.constant(n%self.p),self.zeros)
    def poly(self,f):return Elem(self,f,self.zeros)
    @lru_cache(None)
    def factor(self,ex):
        out=self.one
        for base,e in zip(self.bases,ex):
            if e:out*=base**e
        return out
    def unit(self,co,ex):return Elem(self,self.r.constant(co),tuple(ex))
    def inv(self,f):
        f=f.reduced()
        assert f.n.is_constant() and f.n
        return self.unit(pow(int(f.n.leading_coefficient()),-1,self.p),[-e for e in f.ex])

class Elem:
    __slots__=('r','n','ex')
    def __init__(self,r,n,ex): self.r,self.n,self.ex=r,n,ex
    def __bool__(self):return bool(self.n)
    def __mul__(self,b):
        if isinstance(b,int):return Elem(self.r,self.n*(b%self.r.p),self.ex)
        if not self or not b:return self.r.constant(0)
        return Elem(self.r,self.n*b.n,tuple(x+y for x,y in zip(self.ex,b.ex)))
    __rmul__=__mul__
    def __add__(self,b):
        if isinstance(b,int): b=self.r.constant(b)
        if not self:return b
        if not b:return self
        if self.ex==b.ex:return Elem(self.r,self.n+b.n,self.ex)
        ex=tuple(min(x,y) for x,y in zip(self.ex,b.ex))
        def adjust(f):
            return f.n*self.r.factor(tuple(x-y for x,y in zip(f.ex,ex)))
        return Elem(self.r,adjust(self)+adjust(b),ex)
    __radd__=__add__
    def __neg__(self):return Elem(self.r,-self.n,self.ex)
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return -self+b
    def __pow__(self,k):
        assert k>=0
        return Elem(self.r,self.n**k,tuple(x*k for x in self.ex))
    def reduced(self):
        if not self:return self.r.constant(0)
        ex=list(self.ex);v=self.n
        for i,base in enumerate(self.r.bases):
            while True:
                q,rem=divmod(v,base)
                if rem:break
                ex[i]+=1
                v=q
        return Elem(self.r,v,tuple(ex))

def addrows(R,items):return sum(items,R.constant(0))

def poly_orbit(p,kind,seed,n=2,maxj=8,lower=LOWER,anchor=(2,3,5)):
    rng=random.Random(seed)
    i=rt.sqrt_m1(p)
    if kind=='product':
        R=Ring(p,[0]);t=R.constant(anchor[0]);c=R.unit(1,[1]);d=R.unit(anchor[1]*anchor[2],[-1])
    elif kind=='coordinate':
        R=Ring(p,[0]);t=R.constant(anchor[0]);c=R.constant(anchor[1]);d=R.unit(1,[1])
    elif kind=='pencil':
        root=rng.randrange(1,65000);slope=rng.randrange(1,65000)
        R=Ring(p,[0,root])
        t,c,d=R.constant(anchor[0]),R.unit(1,[1,0]),R.unit(slope,[0,1])
    else:
        roots=rng.sample(range(1,64),3);R=Ring(p,roots)
        def pos(idx):
            ex=[0,0,0];ex[idx]=1
            return R.unit(rng.randrange(1,61),ex)
        t,c,d=(pos(k) for k in range(3))
    a,u,v,e=[R.poly(x) for x in R.r.gens()[:4]]
    inv=lambda x:pow(x%p,-1,p)
    ti=R.inv(t);q=t*c;qb=d*ti
    vals=(1,ti,a,(a+t)*ti,q,qb,q*u,qb*v,c*d*e*inv(i))
    state={k:[R.constant(v) if isinstance(v,int) else v] for k,v in zip(rt.STATE,vals)}
    low=dict(zip(rt.CONSTS4,lower));ts=Taylor(state,R,p,low)
    rhs_poly={k:ts.prepare(rt.DATA[k],i) for k in ('Q2','Qb2','ImQQ3')}
    for order in range(n+maxj+1):
        for unit,k in dict(u0='K0',ub0='Kb0',q0='Q0',qb0='Qb0').items():
            if order==0:state[unit]=[R.inv(state[k][0])]
            else:
                tot=addrows(R,(state[k][b]*state[unit][order-b] for b in range(1,order+1)))
                state[unit].append((-tot*state[unit][0]).reduced())
        if order==n+maxj:break
        q2,b2,im=[ts.evaluate(rhs_poly[k],order).reduced() for k in ('Q2','Qb2','ImQQ3')]
        state.setdefault('Q2',[]).append(q2)
        state.setdefault('Qb2',[]).append(b2)
        P=lambda *ks:ts.product(tuple(ks),order)
        rhs=(P('g0')-2*P('Kb0','Q0'),P('gb0')-2*P('K0','Qb0'),
             low['hF']*P('K0')-2*P('gb0','Q0'),low['hF']*P('Kb0')-2*P('g0','Qb0'),
             P('Q1'),P('Qb1'),q2,b2,(P('Q2','Qb1')-P('Qb2','Q1'))*inv(2*i)+im)
        for k,f in zip(rt.STATE,rhs):state[k].append((f*inv(order+1)).reduced())
    for base in ('Q','Qb'):
        for j in range(2,maxj+1):
            state[base+str(j)]=[state[base+'0'][b+j]*(factorial(b+j)//factorial(b)) for b in range(n+1)]
    return (t,c,d),R,ts,i

def det(mat,R):
    n=len(mat)
    ans=R.constant(0)
    for perm in permutations(range(n)):
        sign=(-1)**sum(perm[i]>perm[j] for j in range(n) for i in range(j))
        term=R.constant(sign)
        for j in range(n): term*=mat[j][perm[j]]
        ans+=term
    return ans.reduced()

def make(p,kind,seed,need_six=True,more=False,lower=LOWER,anchor=(2,3,5),audit=False,need_h5=False,h5_audit_points=(),alternate_quartic=None):
    (t,c,d),R,ts,i=poly_orbit(p,kind,seed,lower=lower,anchor=anchor)
    zero=R.constant(0);one=R.constant(1);a=R.poly(R.r.gen(0));b=a+t
    h=lower[0];Da=h-a*a-2*t*c;Db=h-b*b+2*t*d
    a1=Da*R.inv(t);b1=Db*R.inv(t)
    alt=R.inv(t);A=a-2*c;B=b-2*d
    xi,dxi,d2xi=[ts.evaluate(ts.prepare(rt.DATA['Xi'],i),k).reduced() for k in (0,1,2)]
    rows={}
    for label,n in [('L5_W12',2),('L5_W21',2),('L5_H22',1)]:
        for j,coefs in enumerate(grouped(rt.RES[label],ts,i,rt.NEW,n)):
            out={k:zero for k in ('',*rt.NEW)}
            for (name,e),f in coefs.items():out[name]+=(f*xi**e).reduced()
            rows[label,j]=out
    keys=[(label,j) for j in (0,1) for label in ('L5_W12','L5_W21')]
    mat=[[rows[key][k] for k in rt.NEW_W] for key in keys]
    den=det(mat,R)
    nums={}
    for j,k in enumerate(rt.NEW_W):
        mm=[line[:] for line in mat]
        for o,key in enumerate(keys):mm[o][j]=-rows[key]['']
        nums[k]=det(mm,R)
    def fill(row):
        return (den*row['']+addrows(R,(nm*row[k] for k,nm in nums.items()))).reduced()
    H=rows['L5_H22',0]
    # Every upper except Xi now shares denominator den (H22 pivot is a position unit).
    hnum=-fill(H)*R.inv(H['hFFFF'])
    G=[dxi,*[fill(rows[n,2]) for n in ('L5_W12','L5_W21')],
       (fill(rows['L5_H22',1])+hnum*rows['L5_H22',1]['hFFFF']).reduced()]
    pos_units=R.factor((1,)*len(R.bases))
    guard=(Da*Db).reduced().n*pos_units
    clean=lambda f: primitive(f,guard,p)
    equations={name:clean(f) for name,f in zip(('X','U','V','L'),G)}
    equations['X2']=clean(d2xi)
    if need_six or need_h5:
        raw6=load_rows()
        upnames={**nums,'hFFFF':hnum}
        # Bucket once. Frozen level-five upper values have common denominator den.
        # Inspect supported profile products before choosing the clearing power.
        wu={}
        for j in (1,2,3):
            label=f'L6_W{j}{4-j}'
            bucket=defaultdict(list)
            for nu,de,m in raw6[label]:
                if any(k.startswith('n') for k,e in m):continue
                assert all(k!='hFFFFF' for k,e in m)
                upper=tuple((k,e) for k,e in m if k in upnames or k=='hFFF')
                bucket[upper].append((nu,de,[(k,e) for k,e in m if k not in upnames and k!='hFFF']))
            wu[j]=bucket
        top=max(sum(e for k,e in um if k!='hFFF') for bkt in wu.values() for um in bkt)
        assert top>=1
        def collect(j,order):
            ko=factorial(j)*factorial(4-j)*pow(2*i,-1,p)
            ans=zero
            for um,terms in wu[j].items():
                cf=den**(top-sum(e for k,e in um if k!='hFFF'))
                for k,e0 in um:cf*= (xi if k=='hFFF' else upnames[k])**e0
                ans+=ts.evaluate(ts.prepare(terms,i),order)*cf
            return (ko*t**j*ans).reduced()
        val={j:collect(j,0) for j in (1,2,3)}
        P=(collect(2,1)-2*(A+B)*val[2]-2*a1*(val[3]-val[2])-2*b1*(val[2]-val[1])).reduced()
        equations['Psi']=clean(P)
        if need_h5:
            from line6_scalar import scalar, audit as audit_scalar
            h5data=scalar(R,ts,i,t,a,b,raw6,xi,upnames,den,top,val,collect,a1,b1,A,B)
            equations['Dh5']=clean(h5data[0])
            samples=h5_audit_points or ([(37,43,47,53,59)] if audit else [])
            for sample in samples:audit_scalar(R,ts,i,t,c,d,lower,sample,h5data)
        if alternate_quartic:
            equations.update(alternate_quartic(R,ts,i,t,a,b,raw6,xi,upnames,den,top,val,clean,collect,a1,b1,A,B))
        if more:
            u,v=[R.poly(R.r.gen(k)) for k in (1,2)]
            Dc,Dd=c*(u+B-A),d*(v+A-B)
            DA,DB=Da-2*Dc,Db-2*Dd
            da1=(-2*a*Da+2*t*c*(2*A-u))*alt+(A+B)*a1
            db1=(-2*b*Db+2*t*d*(v-2*B))*alt+(A+B)*b1
            first={};second={}
            for j in (1,2,3):
                r=(4-j)*A+j*B
                dr=(4-j)*DA+j*DB
                dv=collect(j,1)
                first[j]=dv-r*val[j]
                if j!=2:second[j]=2*collect(j,2)-2*r*dv+(r*r-dr)*val[j]
            ab=first[1]-3*a1*(val[2]-val[1])
            ba=first[3]-3*b1*(val[3]-val[2])
            outer1=b1*(second[1]-3*da1*(val[2]-val[1])-3*a1*(first[2]-first[1])-b1*first[1]+4*a1*ab)-db1*ab
            outer3=a1*(second[3]-4*b1*ba+a1*first[3]-3*db1*(val[3]-val[2])-3*b1*(first[3]-first[2]))-da1*ba
            equations['Nu']=clean(outer1)
            equations['Nv']=clean(outer3)
            if audit:
                from proj6_point import evaluate
                coords=[37,43,47,53,59]
                def at(f):
                    value=int(f.n(*coords))
                    for base,e0 in zip(R.bases,f.ex):
                        value=value*pow(int(base(*coords)),e0,p)%p
                    return value
                tv,cv,dv=map(at,(t,c,d))
                aa,uu,vv,ee=coords[:4]
                jraw=ee*cv*dv*pow(i,-1,p)%p
                ans=evaluate([tv,cv,dv,aa,uu,vv,jraw],lower,p)
                up=[at(xi),*[at(nums[k])*pow(at(den),-1,p)%p for k in rt.NEW_W],at(hnum)*pow(at(den),-1,p)%p]
                assert up==[int(v0[0]) for v0 in ans[1]]
                rr=[int(y[0]) for y in ans[5]]
                scale=pow(at(den),top,p)
                nr=lambda j: 2*i*pow(tv,-j,p)*pow(factorial(j)*factorial(4-j),-1,p)%p
                middle=rr[0]*pow(nr(2),-1,p)%p
                refs=[middle,at(b1)*(2*rr[1]*pow(nr(1),-1,p)-3*at(a1)*middle)%p,
                      at(a1)*(2*rr[2]*pow(nr(3),-1,p)+3*at(b1)*middle)%p]
                observed=[at(z)*pow(scale,-1,p)%p for z in (P,outer1,outer3)]
                assert refs==observed,(refs,observed)
                print('raw Bishop independent evaluation',coords,'positions',tv,cv,dv,
                      'middle and outer values',refs,'all identities checked',flush=True)
    return R.r,equations,guard, (t,c,d)

def primitive(f,guard,p):
    a=f.reduced().n
    while a:
        g=a.gcd(guard)
        if g.is_constant():break
        a=a//g
    return a*pow(int(a.leading_coefficient()),-1,p) if a else a

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=65521)
    ap.add_argument('--kind',choices=['product','coordinate','pencil','line'],default='product')
    ap.add_argument('--seed',type=int,default=7802)
    ap.add_argument('--profile-seed',type=int)
    ap.add_argument('--audit',action='store_true')
    ap.add_argument('--extra',default='Psi,X2');ap.add_argument('--weight',type=int,default=1)
    a=ap.parse_args();extra=[x for x in a.extra.split(',') if x]
    more=bool({'Nu','Nv'} & set(extra))
    lower=LOWER;anchor=(2,3,5)
    if a.profile_seed is not None:
        rng=random.Random(a.profile_seed)
        lower=tuple(rng.randrange(1,65000) for _ in range(7))
        anchor=tuple(rng.randrange(1,65000) for _ in range(3))
    R,eq,guard,pos=make(a.prime,a.kind,a.seed,'Psi' in extra or more,more,lower,anchor,a.audit,need_h5='Dh5' in extra)
    names=['X','U','V','L',*extra]
    print('p',a.prime,'kind',a.kind,'seed',a.seed,'positions',[(str(f.n),f.ex) for f in pos],
          'roots encoded in guard',guard,'profile seed',a.profile_seed,'params',lower,'anchor',anchor,flush=True)
    for n in names:print(n,len(eq[n]),eq[n].total_degree(),eq[n].degrees(),flush=True)
    profile='' if a.profile_seed is None else f'_p{a.profile_seed}'
    path=HERE/'scratch'/('line_%s_%d_%d%s_%s_g%d.in'%(a.kind,a.prime,a.seed,profile,'_'.join(extra),a.weight))
    msolve.write_input(path,[eq[n] for n in names],a.prime,variables=NAMES5,guards=[guard],guard_weight=a.weight)
    print('input',path.name,'bytes',path.stat().st_size,flush=True)
if __name__=='__main__':main()
