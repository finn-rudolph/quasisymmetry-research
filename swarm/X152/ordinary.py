"""Local normalized lifts over ordinary curvature poles."""
from transfer import *
from functools import lru_cache
from collections import defaultdict
from flint import fmpq as Q
from modes import more


class Lift(Meridian):
    def __init__(self,case,depth,data,first=False,free_c30=False):
        super().__init__('S E X V U z A t W N H L0 B B2 G C Z V2 V3 V4 U2 U3 U4 X1 c d a b a3 b3 c3 d3')
        self.depth=depth
        self.case=case
        self.fast=(case==3)
        self.y0=y=[Q(-1,9),Q(5,583),Q(-3711,57904),Q(-1,4)][case]
        self.J,self.S,self.E,self.zz=self.get('H S E z')
        S,E,j=self.S,self.E,self.J
        self.rules[:0]=[self.zz**(depth+1),j*j+1]
        if case==2:
            self.rules.insert(0,S*S+4-Q(29,16)/y)
        if case==3:
            self.rules.insert(0,self.g['A']**2+self.n**2/2)
        g=self.g
        self.d0=12*E+7 if self.fast else self.one*(Q(177,4) if case==2 else 8+80*y)
        self.params=dict(b11=self.z,c21=self.z,b02=g['b20']+E,pp=2+2*E-2*g['b20']-self.d0,
                         I2=g['W']*self.h)
        self.alpha=(-E-self.one/2)/3
        self.params['c30']=g['c12']+(58*self.alpha**2+8*self.alpha+1)/6
        if free_c30:self.params.pop("c30")
        if first:
            self.params.pop('b11')
            self.params['c21']=-(12*E-self.d0+2)*g['b11']/4
        else:
            self.params.update(a=self.z,b=self.z)
        self.params.update(a3=self.z,b3=self.z,c3=self.z,d3=self.z)
        self.scaled=dict(Q=4,C=5,M=5 if self.fast else 4,N=7,A=8,B=10)
        self.X=[self.z if self.fast else self.one]
        self.V=[self.one]
        self.U=[S if case==2 else self.z]
        self.osc={s:[self.params.get(s,g[s])] for s in 'abcd'}
        self.prepare(*data)
    def prepare(self,r,F):
        self.maps={}
        for k,f in F.items():
            # group by jet signature and physical powers before parameter evaluation
            table=defaultdict(dict)
            for m,c in f.to_dict().items():
                u=int(m[r.idx['k']]-m[r.idx['L']])
                assert not u%2
                loss=self.scaled[k]-u
                term=[0]*len(self.names)
                key=[]
                for i,d in enumerate(m):
                    if not d:continue
                    s=r.names[i]
                    if s in ('L','k'):continue
                    if s=='X' or s in ('a','b','c','d') or s[0] in ('P','T'):
                        key.extend([s]*int(d))
                        if s=='X':loss-=d
                        if s[0] in ('P','T'):loss-=(int(s[1:])+1)*d
                    else:term[self.idx[s]]=d
                if loss>self.depth:continue
                t=table[tuple(sorted(key)),int(loss)]
                mm=tuple(term)
                t[mm]=t.get(mm,0)+c*self.y0**(-u//2)
            blocks={}
            for (key,u),terms in table.items():
                z=self.sub(self.R.from_dict(terms),**self.params)
                if z:
                    assert u>=0,(k,key,u,z)
                    blocks[key,u]=z
            self.maps[k]=blocks
    def replace(self,**opts):
        for a in [self.X,self.V,self.U,*self.osc.values()]:
            for i,v in enumerate(a):a[i]=self.sub(v,**opts)
        for k,h in self.maps.items():
            t={q:self.sub(v,**opts) for q,v in h.items()}
            self.maps[k]={q:v for q,v in t.items() if v}
    def extend(self,j):
        assert j==len(self.X)
        for a,k in zip([self.X,self.V,self.U],'XVU'):
            a.append(self.g[k])
        for k,b,s in [('a','b',1),('b','a',-1),('c','d',2),('d','c',-2)]:
            v=self.osc[k]
            v.append(self.red((s*self.n*self.osc[b][j-1]-sum(i*v[i]*self.V[j-i] for i in range(1,j)))/j))
    def evaluate(self,j):
        env={'X':self.X,**self.osc}
        for label,arr in zip('PT',[[x+v for x,v in zip(self.X,self.V)],self.U]):
            for i in range(9):
                env[label+str(i)]=arr
                if i<8:
                    arr=[self.red(sum(((i+1-a)*arr[a]*self.V[z-a] for a in range(z+1)),self.z)) for z in range(j+1)]
        @lru_cache(None)
        def product(key,z):
            if not key:return self.z if z else self.one
            return self.red(sum((env[key[-1]][a]*product(key[:-1],z-a) for a in range(z+1) if env[key[-1]][a]),self.z))
        eq={}
        for k,tab in self.maps.items():
            eq[k]=self.red(sum((v*product(key,j-u) for (key,u),v in tab.items() if u<=j),self.z))
        q=sum((self.V[j-i]*self.X[i]*(1-i)-self.X[i]*self.X[j-i] for i in range(j+1)),self.z)
        q-=self.n**2*(int(j==2)-self.y0**2*int(j==6))
        if j>=3:q-=2*self.n*self.y0*self.U[j-3]
        eq['R']=self.red(q)
        return eq
    def solve(self,f,var):
        p=self.diff(f,var)
        if not p:return None
        u=self.sub(p,n=self.h,h=self.n,S=-self.S)
        v=self.red(p*u)
        inv,q=divmod(u,v)
        assert not q and self.red(inv*p)==1,(var,p)
        return self.red(self.g[var]-f*inv)
    def step(self,j):
        if j:self.extend(j)
        eq=self.evaluate(j)
        if j:
            for k,s in (('R','X' if self.fast else 'V'),('Q','V' if self.fast else 'X'),('C','U')):
                v=self.solve(eq[k],s)
                if v is None:continue
                for z in (self.X,self.V,self.U):z[-1]=self.sub(z[-1],**{s:v})
                eq={z:self.sub(f,**{s:v}) for z,f in eq.items()}
                assert not eq[k]
        return eq



