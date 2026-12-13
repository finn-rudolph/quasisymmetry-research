"""Test harmonic constraints at divergent logarithmic poles paired with ordinary poles."""
from flint import fmpq as Q
from functools import lru_cache
from meridian import Meridian
from transfer import raw,reduced,group
from collections import defaultdict


class Harm(Meridian):
    def __init__(self,case,data,depth=6,first=False):
        super().__init__('g J U V X W I F E R Z C A B D T a3 b3 c3 d3')
        g,J,W,I,F,E,C=self.get('g J W I F E C')
        self.F,self.g0,self.J,self.E=F,g,J,E
        self.depth=depth
        self.case=case
        self.first=first
        self.fast=(case==3)
        self.poly=1228*g**2-172*g-3 if self.fast else 8497225*g**2+14984849*g+5666416
        self.rules[:0]=[J**2+1,self.poly]
        self.G=self.inv(g)
        self.hcoef=(Q(-1,2),Q(1,2)) if self.fast else (Q(20,583),Q(0))
        Delta=self.Delta=-self.one/2-3*g
        d0=12*Delta+7 if self.fast else self.one*(8+Q(400,583))
        D=2+4*Delta-d0
        L=self.g['D'] if first else self.red((2*D+9*g+1)*self.inv(2*g+1))
        self.L0=L
        self.A=self.red(2*g*((2*g+1)*L-2*D-9*g-1))
        self.B=self.red(-g*((2*g-1)*D+6*g*g-4*g)/2)
        pp=self.red(-(6*(2*g-1)*(g+1)*L+(45*g+9)*D+106*g*g-34*g+4-36*(g+1)*W)/18)
        b02=self.red((D-pp)/2)
        b20=self.red(b02-Delta)
        C0=self.red((58*g*g+8*g+1)/6)
        # Z=n*ordinary Y, c12 determined at fast poles
        if self.fast:
            Z=self.red(3*b20+4*C-(56*Delta**2-838*Delta-487)/18)
            cond=self.red(128*Delta**2-24*Delta*Z-24*Delta*W+138*Delta-20*Z-22*W-6*b20-8*C+39)
            c12=self.solve(cond,'C')
            Z=self.sub(Z,C=c12)
        else:
            c12=C
            Z=self.red(-Q(583,2163)*Delta**2+Q(583,5768)*Delta+Q(4721,17304)*W-Q(583,5768)*b20-Q(583,4326)*C+Q(598343,1441176))
        self.Z=Z
        self.params=dict(pp=pp,b02=b02,b20=b20,c12=c12,c30=self.red(c12+C0),I2=W,I4=I,
                          b11=self.z,c21=self.z)
        self.scaled=dict(Q=2,C=3,M=2,N=4,A=6,B=6)
        self.X=[self.one,2*self.one]
        self.U=[self.one,-L]
        self.V=[self.one,2-2*L]
        self.pivots={}
        self.sources(*data)

    def inv(self,v):
        v=self.red(v)
        a,b,c=[self.coeff(self.poly,g=j) for j in range(3)]
        w=self.sub(v,g=-self.g0-b//c)
        u=self.red(w*v)
        assert u and u.is_constant(),(u,v)
        t=w//u
        assert self.red(t*v)==1
        return t

    def solve(self,v,s):
        p=self.diff(v,s)
        assert p and not self.diff(p,s),(s,v)
        w=self.red(self.g[s]-self.inv(p)*v)
        assert not self.sub(v,**{s:w})
        return w

    def sources(self,r,F):
        wt=dict(k=1,L=-1,a=1,b=1,c=2,d=2,a3=1,b3=1,c3=3,d3=3)
        nw=dict(n=1,h=-1,k=-1,L=1,X=1,I2=-1,I4=-1,a=-1,b=-1,c=-1,d=-1,a3=-1,b3=-1,c3=-1,d3=-1)
        for i in range(10):
            wt['T'+str(i)]=1
            nw['P'+str(i)]=i+1;nw['T'+str(i)]=i-1
        self.maps={}
        for k,f in F.items():
            f=r.sub(f,b11=r.z,c21=r.z) if self.first else r.sub(f,a=r.z,b=r.z,b11=r.z,c21=r.z)
            tab=defaultdict(dict)
            for m,c in f.to_dict().items():
                loss=self.scaled[k]
                deg=0
                exp=(m[r.idx['k']]-m[r.idx['L']])
                assert exp%2==0
                exp=int(exp//2)
                term=[0]*len(self.names)
                key=[]
                for i,d in enumerate(m):
                    if not d:continue
                    s=r.names[i]
                    loss-=wt.get(s,0)*d
                    deg+=nw.get(s,0)*d
                    if s in ('L','k','n','h'):continue
                    if s=='X' or s in ('a','b','c','d','a3','b3','c3','d3') or s[0] in ('P','T'):
                        key.extend([s]*int(d))
                    else:term[self.idx[s]]=d
                if loss>self.depth:continue
                assert loss>=0 and deg%4==(3 if k in 'CNA' else 0)
                term[self.idx['F']]=(deg+1)//4
                key.extend(['u' if exp>0 else 'w']*abs(exp))
                t=tab[tuple(sorted(key)),int(loss),exp]
                mm=tuple(term);t[mm]=t.get(mm,0)+c
            blocks={}
            for (key,u,exp),terms in tab.items():
                p=self.sub(self.R.from_dict(terms),**self.params)
                p=self.red(p*(self.g0 if exp>=0 else self.G)**abs(exp))
                if p:blocks[key,u]=p
            self.maps[k]=blocks

    stride=1
    def evaluate(self,j):
        scale0=self.stride
        step=Q(1,scale0)
        g,J,E,F=self.g0,self.J,self.E,self.F
        def mul(a,b):
            return [self.red(sum((a[i]*b[k-i] for i in range(k+1) if a[i] and b[k-i]),self.z)) for k in range(j+1)]
        def scale(c,a):
            return [self.red(c*u) for u in a]
        def osc(d,amp,s):
            return [self.red(amp*(J if s else 1) if not i else amp*E**d*(-J if s else 1) if i==2*d*scale0 else self.z) for i in range(j+1)]
        U,V,X=self.U[:j+1],self.V[:j+1],self.X[:j+1]
        W=[self.one]
        for h in range(1,j+1):
            W.append(self.red(-sum(U[i]*W[h-i] for i in range(1,h+1))))
        U2=mul(U,U);W2=mul(W,W)
        P=mul([-step*i*v for i,v in enumerate(U)],W)
        P=[u-v+int(i==0) for i,(u,v) in enumerate(zip(P,X))]
        env=dict(X=scale(-J,X),u=U2,w=W2,
                 a=osc(1,self.A,1),b=osc(1,self.A,0),
                 c=osc(2,self.B,1),d=osc(2,self.B,0),
                 c3=osc(3,2*g*self.B/3,1),d3=osc(3,2*g*self.B/3,0))
        assert set(self.maps) <= set('QCMN')
        if 'N' in self.maps:assert j < 3*scale0
        for i in range(10):
            env['P'+str(i)]=[self.red(J*(-J*q*step)**i*v) for q,v in enumerate(P)]
            env['T'+str(i)]=[self.red(g*(J*(1-q*step))**i*v) for q,v in enumerate(V)]
        @lru_cache(None)
        def product(key,z):
            if not key:return self.one if not z else self.z
            return self.red(sum((env[key[-1]][i]*product(key[:-1],z-i) for i in range(z+1) if env[key[-1]][i]),self.z))
        eq={}
        for k,tab in self.maps.items():
            eq[k]=self.red(sum((v*product(key,j-scale0*u) for (key,u),v in tab.items() if scale0*u<=j),self.z))
        Ric=(j*step)*X[j]-mul(X,X)[j]+int(j==0)
        if j>=scale0:Ric+=2*mul(V,W2)[j-scale0]
        if j>=4*scale0:Ric-=F*self.G**2*mul(W2,W2)[j-4*scale0]
        eq['R']=self.red(Ric)
        a,c=self.hcoef
        shape=g*(U2[j]-mul(U2,mul(X,X))[j])
        if j>=4*scale0:shape+=F*self.G*W2[j-4*scale0]
        H=g*g*mul(V,V)[j]-a*g*U2[j]-c*shape
        if j>=2*scale0:H-=F*mul(P,P)[j-2*scale0]
        Z=g**2*mul(U2,V)[j]
        if j>=scale0:Z-=g*self.Z*U2[j-scale0]
        eq['H']=self.red(H)
        eq['Z']=self.red(Z)
        return eq

    def step(self,j):
        if j>=2:
            for s in 'XUV':getattr(self,s).append(self.g[s])
        f=self.evaluate(j)
        if j<2:
            assert all(not v for k,v in f.items() if k not in 'HZ'),f
            return f
        if j>=3:
            # For H, n^2 r^2 multiplies a Laurent polynomial of degrees -2 through 2.
            # For Z, n^3 r^3 multiplies one of degrees -3 through 3.
            f['H']-=self.E**(j-2)*self.evaluate(4-j)['H'] if j<=4 else self.z
            if j>=4:f['Z']-=self.E**(j-3)*self.evaluate(6-j)['Z'] if j<=6 else self.z
        for row,s in [('R','X'),('C' if j==3 else 'Q','U'),('H' if j==3 else 'C','V')]:
            if j==2 and row=='R':
                assert not f[row]
                sol=self.g['R']
            else:
                self.pivots[j,row]=self.diff(f[row],s)
                sol=self.solve(f[row],s)
            for a in (self.U,self.V,self.X):a[-1]=self.sub(a[-1],**{s:sol})
            f={k:self.sub(x,**{s:sol}) for k,x in f.items()}
        return f
