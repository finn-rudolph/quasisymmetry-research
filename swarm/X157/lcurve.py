"""Puiseux pole calculations at w=infinity, s^2=-4/w."""
from disk import Disk,Ring
from flint import fmpq
from math import comb
class Pole(Ring):
    def __init__(self,top=4,order=8):
        self.src=src=Disk('L',top)
        src.run()
        names=['s','c','ic','E','Y','Z','W','I','P','P1','P2','A1','A2','a','u']
        names+=[n for n in src.names if n.startswith('H')]
        super().__init__(names)
        self.s,self.c,self.ic,sE,Y,Z,W,I,P,UU=self.get('s c ic E Y Z W I P u')
        self.e=-self.c**2
        self.rules=[self.c*self.ic-1]
        self.order=order
        self.assign={}
        self.records={}
        self.build(sE,Y,Z,W)
    def trim(self,p,N=None):
        if N is None:N=self.order
        if not p:return self.zero
        if p.degrees()[0]>N:p=divmod(p,self.s**(N+1))[1]
        return self.red(p)
    def dj(self,p,k=0):
        return self.s*self.diff(p,'s')-k*p
    def coeffs(self,p,j):
        return self.coeff(p,s=j)
    def tn(self,p,N=None):
        return self.trim(p,N)
    def at(self,p,j):
        return self.red(self.coeffs(p,j))
    def build(self,sE,Y,Z,W):
        s,c,ic,e=self.s,self.c,self.ic,self.e
        I,P,X22,X13,X04=self.get('I P H22 H13 H04')
        th=self.one;it=self.one;E=-2*c;m=-ic;y=Y
        self.cond={}
        for j in range(1,self.order+1):
            m+=self.at((self.one-y*s*s/2)*it,j-1)*s**j/j
            th+=self.at(s*E-s*s*y*y-th*th,j)*s**j/2
            it-=self.at(th*it,j)*s**j
            if j==1:
                assert not self.at(m*it,1)
                E+=sE*s
            else:E+=2*e*self.at(m*it,j)*s**j/(j-1)
            # A coefficient at j = -j(j-2)(j-3) y_j + previously known.
            S=self.trim(-s*th*th*self.diff(y,'s')-y*th*(th-s*self.diff(th,'s'))+(self.one+2*s*E)*y,j)
            A=self.trim(th*self.dj(S,2)+3*e*(-4*s*m*y+s*s*th)/2,j)
            phi=-4*s*s*(X22/2+3*X13*m/2+3*X04*m*m)-3*X04*s**6/4+e*s*s*(-8*y-4*(2*I+P/2-self.one/2)-I*I*s*s+1+s*E)/4
            defect=self.at(th*self.dj(A,3)-phi,j)
            if j in [2,3]:
                self.cond[j]=defect
                y+=[Z,W][j-2]*s**j
            else:
                y+=defect*s**j/(j*(j-2)*(j-3))
        self.th=th;self.it=it;self.E=E;self.m=m;self.y=y
        N=self.order
        assert not self.trim(th*it-1)
        assert not self.trim(th**2-1-s*E+s*s*y*y)
        assert not self.trim(th*self.dj(E,1)-2*e*m)
        assert not self.trim(th*self.dj(m)-s*(1-s*s*y/2))
        S=self.trim(-s*th*th*self.diff(y,'s')-y*th*(th-s*self.diff(th,'s'))+(self.one+2*s*E)*y)
        A=self.trim(th*self.dj(S,2)+3*e*(-4*s*m*y+s*s*th)/2)
        assert self.trim(th*self.dj(A,3)-phi)==self.cond[2]*s**2+self.cond[3]*s**3
        self.series={'K':(2,-4*self.one),'r':(-2,-self.one/4),'s':(0,-m),'h':(0,self.one),'d':(0,self.zero),'e':(0,e)}
        for q,v,t in [('p',-th,1),('t',y,0)]:
            for j in range(9):
                self.series[q+str(j)]=(t,v)
                v=self.trim(th*self.dj(v,t))
                t+=1
        for n,g in self.g.items():
            if n not in self.series:self.series[n]=(0,g)
    def subcoef(self,p):
        return self.sub(p,**self.assign)
    def force(self,n,v):
        v=self.subcoef(v)
        piv=self.diff(v,n)
        cv=self.coeff(v,**{n:0})
        assert v==cv+self.g[n]*piv and len(piv)==1
        iv=self.sub(piv,c=self.ic,ic=self.c)
        ratio=self.red(iv*piv)
        assert ratio.is_constant()
        val=self.red(-cv*iv)/ratio.to_dict().popitem()[1]
        self.assign[n]=val
        assert not self.subcoef(v)
        return val
    def pull(self,p,N=None):
        if N is None:N=self.order
        src=self.src
        terms=[]
        for mon,a in p.to_dict().items():
            f=[];d=0
            for j,k in enumerate(mon):
                if k:
                    dd,v=self.series[src.names[j]]
                    if not v:break
                    d+=int(k)*dd
                    f+=[v]*int(k)
            else:terms.append((d,a,f))
        top=max(d for d,a,f in terms)
        ans=self.zero
        for d,a,f in terms:
            if top-d>N:continue
            u=self.one
            for g in f:u=self.trim(u*g,N+d-top)
            ans+=a*u*self.s**(top-d)
        return top,self.trim(ans,N)
    def row(self,p):
        d,f=self.pull(p)
        return [(j-d,self.at(f,j)) for j in range(self.order+1) if self.at(f,j)]
    def fsolve(self,i):
        src=self.src
        assert i>=2
        if not hasattr(self,'forcedzero'):self.forcedzero=set()
        self.series['f'+str(i)]=(0,self.zero)
        d,f=self.pull(src.rows[i+1,1])
        e=self.e
        # Raw coefficient -3*i*(i-1)we? i=2 ->-6we, i=3 ->-12we
        piv=src.diff(src.rows[i+1,1],'f'+str(i))
        assert piv==-i*(i+1)*src.K*src.g['e']
        f=self.trim(f*self.ic**2/(4*i*(i+1)))
        deg=d-2
        self.series['f'+str(i)]=(deg,f)
        g=self.trim(self.th*self.dj(f,deg))
        df,fd=self.pull(src.der['f'+str(i)])
        if deg+1>=df:
            z=self.trim(g-self.s**(deg+1-df)*fd)
            return deg+1,z
        return df,self.trim(self.s**(df-deg-1)*g-fd)
    def show(self,tag,df,start=None,count=4):
        d,f=df
        print(tag,'d',d,'terms',len(f))
        k=0
        for j in range(self.order+1):
            v=self.subcoef(self.at(f,j))
            if v and (start is None or j-d>=start):
                print(j-d,len(v),str(v)[:240])
                k+=1
                if k>=count:break
if __name__=='__main__':
    p=Pole(order=7)
    print('cond',p.cond)
    print('y',*[p.at(p.y,j) for j in range(4)])
    print('H22',p.force('H22',p.cond[2]))
    print('H13',p.force('H13',p.cond[3]))
    p.show('R32',p.pull(p.src.rows[3,2]))
    p.show('R21',p.pull(p.src.rows[2,1]))
    D=p.fsolve(2)
    p.show('B',D)
    for j in (3,2):
        p.show('4'+str(j),p.pull(p.src.rows[4,j]))
    p.show('E',p.fsolve(3))
