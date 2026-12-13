"""High-angle diagonal h=C/G, m=Y/G. The variable named m is freed
for the parameter k_0 in lhigh.py. Use lhigh.py for the actual test.
"""
from lcomb import Reduced
from disk import Ring
from flint import fmpq
from math import comb
class Diag(Ring):
    def __init__(self,src,root=0):
        super().__init__('L il G g e ie i j u b m I P P1 A1 a H31 H22 H13 H04 H41 H32 H23 H14 H05 C Y H40 H50')
        self.src=src
        L,il,G,g,e,ie,i,j,u,b,m=self.get('L il G g e ie i j u b m')
        self.L,self.il,self.G,self.gi,self.e,self.ie,self.i,self.j=L,il,G,g,e,ie,i,j
        self.root=root
        self.rules=[L*il-1,G*g-1,e*ie-1,i*i+1]
        if root<2:
            self.den=(5,2) if root==0 else (1,12)
            a0,b0=self.den
            self.rules.extend([L*j-(b0*j+1)/a0,il*j-(a0*j-il)/b0])
        else:self.den=None
        U0=[self.zero,-L/2,-L/4][root]
        B0=[self.zero,self.zero,-L**2/16][root]
        self.var=[u,b]
        self.base=[U0,B0]
        def conv(p,factor,wt,boost):
            groups={}
            for mon,c in p.to_dict().items():
                d=wt
                mu=[0]*len(self.names)
                def add(k,j):mu[self.idx[k]]+=j
                for idx,q0 in enumerate(mon):
                    if not q0:continue
                    q=int(q0)
                    name=src.names[idx]
                    if name=='K':add('L',q);add('G',q)
                    elif name=='r':add('il',q);add('g',q)
                    elif name=='iG':add('g',q)
                    elif name in ('p0','t0','H','A'):
                        d-=q*(2 if name=='A' else 1)
                        if name!='p0':add('i',q)
                        if name=='A':add('G',q);add('b',q)
                        if name=='H':add('u',q)
                    else:add(name,q)
                mu[self.idx['C']]+=d
                if mu[self.idx['m']]:
                    mu[self.idx['Y']]=mu[self.idx['m']]
                    d+=mu[self.idx['m']]
                    mu[self.idx['m']]=0
                d+=mu[self.idx['g']]-mu[self.idx['G']]-boost
                mu[self.idx['G']]=mu[self.idx['g']]=0
                if d>6:continue
                assert d>=0
                yy=int(mon[src.idx['t0']])
                assert yy<=1
                key=(d,yy)
                v=groups.setdefault(key,{})
                v[tuple(mu)]=v.get(tuple(mu),0)+c
            result={}
            for (d,yy),tab in groups.items():
                k0=self.red(factor*self.ctx.from_dict(tab))
                k0=self.sub(k0,u=u+U0,b=b+B0)
                for k in range(1+(6-d if yy else 0)):
                    if k:k0=self.red(k0*self.g['C']**2*fmpq(2*k-3,2*k))
                    result[d+k]=result.get(d+k,self.zero)+k0
            return result
        sel=[src.B,src.rel['C'],src.rel['D'],src.rel['b']]
        if 'E' in src.rel:sel.append(src.rel['E'])
        self.eq=[conv(p,f,k,c) for p,f,k,c in zip(sel,[e,self.one,-i,e,e],[4,5,5,5,6],[1,-1,0,1,2])]
        self.M=[tuple(self.sub(self.diff(f[0],w),u=0,b=0) for w in ['u','b']) for f in self.eq]
        assert all(not self.sub(f[0],u=0,b=0) for f in self.eq)
        self.det=self.red(self.M[0][0]*self.M[1][1]-self.M[0][1]*self.M[1][0])
        if root<2:
            detj=self.red(self.det*j)
            assert len(detj)==1
            self.idet=self.sub(detj,L=il,il=L,G=g,g=G,e=ie,ie=e,i=-i)
            self.idet=self.red(self.idet*j)/self.red(detj*self.idet).to_dict().popitem()[1]
            assert self.red(self.det*self.idet)==1
    def apply(self,order):
        u=[self.zero];b=[self.zero]
        for n in range(1,order+1):
            u.append(self.zero);b.append(self.zero)
            memo={(0,0,0):self.one}
            def pp(j,k,d):
                if d<j+k or d and not j+k:return self.zero
                if (j,k,d) not in memo:
                    f=u if j else b
                    memo[j,k,d]=self.red(sum((f[l]*pp(j-1,k,d-l) if j else f[l]*pp(j,k-1,d-l) for l in range(1,2+d-j-k)),self.zero))
                return memo[j,k,d]
            out=[]
            for rows in self.eq:
                acc=self.zero
                for d,w0 in rows.items():
                    if d>n:continue
                    for j in range(1+n-d):
                        for k in range(1+n-d-j):
                            cf=self.coeff(w0,u=j,b=k)
                            if not cf:continue
                            acc+=cf*pp(j,k,n-d)
                out.append(self.red(acc))
            M=self.M
            a,c=out[:2]
            u[n]=self.red(c*M[0][1]-a*M[1][1])
            b[n]=self.red(a*M[1][0]-c*M[0][0])
            if self.root<2:
                u[n]=self.red(u[n]*self.idet);b[n]=self.red(b[n]*self.idet)
            else:
                assert order==1
                out=[p*self.det for p in out]
            R=[self.red(row+aa*u[n]+bb*b[n]) for row,(aa,bb) in zip(out,M)]
            assert not R[0] and not R[1]
            yield n,u[n],b[n],R[2:]
from lproject import convert,s,I,L,x,y,w,e
C,Y,K=s.symbols('C Y K')
I0,P,a,H22=s.symbols('I P a H22')
def show():
    src=Reduced(full=True)
    r=Diag(src)
    print('det',r.det)
    Lr,er,Pr,ar=r.get('L e P a')
    env=dict(L=L,il=1/L,i=I,j=1/(5*L-2),C=C,Y=Y)
    for n,u,b,F in r.apply(4):
        fd,fb,fe=F
        d=r.red(fd-9*Lr*fb/2)
        print('order',n,len(u),len(b),list(map(len,F)),len(d))
        for name,f in [('d',d),('b',fb),('E',fe)]:
            t=r.sub(f,H22=er*(2*Pr-ar)/4)
            print(name,len(t))
            if t and len(t)<10:
                print(s.factor(convert(r,t,**env)))
if __name__=='__main__':show()
