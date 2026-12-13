"""Raw full-speed comparison in clock coordinates with the norm-based complex disk.

All jets are generated here, before any reductions by derivatives of raw
equations. Calculations modulo r^(p+1), z^(q+1). Unless symbolic,
z=r^(3/5). The dictionary of weights counts powers of 1/r.
"""
from functools import lru_cache
from flint import fmpq as Q
from complex_disk import Algebra

top=dict(Q2=2,C32=4,Q3=4,C43=6,L=4)
class Clock(Algebra):
    def __init__(self,gg,p,q=0,symbolic=False):
        self.i,self.j=p,q
        powers=[(a,b) for a in range(p+1) for b in range(q+1)]
        names='r z J T n h A A0 B B0 F F0 G G0 d W b20 I4 pp2 c12 e40 e31 e22 e13 e04 S'.split()
        tag=lambda s,a,b:s+str(a)+(str(b) if q else '')
        names.extend(tag(s,a,b) for s in ['K','Y'] for a,b in powers if (a,b)!=(0,0))
        self.init(names)
        r,z,J,T,n,h,A,A0,B,B0,F,F0,G,G0,d,W=self.get('r z J T n h A A0 B B0 F F0 G G0 d W')
        self.g0=gg
        self.rate=self.g['S'] if symbolic else Q(3,5)
        self.rules=[r**(p+1),z**(q+1),J*J+1,T*T-gg,n*h-1]
        self.r,self.z,self.n,self.J,self.T,self.h=r,z,n,J,T,h
        # k=K/r, x=J n(1+rY). Z=r(tau-I2) from Riccati.
        def tail(tag0):
            return sum(self.g[tag(tag0,a,b)]*r**a*z**b for a,b in powers if (a,b)!=(0,0))
        c=tail('K')
        K=1+c
        Ki=self.one
        for _ in range(p+q):Ki=self.red(1-c*Ki)
        assert self.red(K*Ki)==1
        Y=2*T*h+tail('Y')
        X=1+r*Y
        P=self.red(J*n*(Ki*self.E(K)-1))
        Z=self.red(n*(K*K*(Y-self.E(Y)+r*Y*Y)-r**3*Ki*Ki)/2)
        assert not self.red(self.E(X)-X*X+1+r**4*Ki**4+2*r*h*Z*Ki**2)
        env=dict(X=self.red(J*n*X),k=K,L=Ki)
        for ca,si,m,deg,a,b in [('a','b',1,1,A,A0),('c','d',2,2,B,B0),
                                ('a3','b3',1,3,G,G0),('c3','d3',3,3,F,F0)]:
            u=self.red(J*n**deg*(a+b*r**(2*m)))
            v=self.red(-n**deg*(a-b*r**(2*m)))
            assert not self.red(J*(self.E(u)-m*u)+m*v)
            assert not self.red(J*(self.E(v)-m*v)-m*u)
            env[ca],env[si]=u,v
        shift=-Q(1,2)-3*gg
        center=(58*gg*gg+8*gg+1)/6
        env.update(b11=self.zero,c21=self.zero,b02=self.g['b20']+shift,
                   pp=2+2*shift-2*self.g['b20']-d,
                   c30=self.g['c12']+center,I2=W*h)
        for i in range(10):
            env['P'+str(i)]=P
            env['T'+str(i)]=Z
            P,Z=self.red(J*n*self.E(P)),self.red(J*n*(self.E(Z)-Z))
        self.env=env

    def E(self,f):return self.r*self.diff(f,'r')+self.rate*self.z*self.diff(f,'z')

    def pull(self,d,rows,keys):
        env={name:self.env.get(name,self.g.get(name)) for name in d.names}
        @lru_cache(None)
        def mult(seq):
            if not seq:return self.one
            if len(seq)==1:return env[seq[0]]
            return self.red(mult(seq[:-1])*env[seq[-1]])
        wt={v:1 for v in d.names if v[0]=='T'}
        wt.update(k=1,L=-1,a=1,b=1,c=2,d=2,a3=1,b3=1,c3=3,d3=3)
        answer={}
        for name in keys:
            total=self.zero
            for m,t in rows[name].to_dict().items():
                seq=tuple(s for s,e in zip(d.names,m) for _ in range(e))
                loss=top[name]-sum(wt.get(s,0) for s in seq)
                assert loss>=0
                if loss>self.i or any(env[x]==0 for x in seq):continue
                assert all(env[x] is not None for x in seq),seq
                total+=t*self.r**loss*mult(seq)
            f=self.red(total*(-self.J*self.h)**(3 if name=='C43' else 2))
            ans={(a,b):self.extract(self.extract(f,'r',a),'z',b)
                 for a in range(self.i+1) for b in range(self.j+1)}
            assert not ans[0,0],(name,ans[0,0])
            answer[name]=ans
            print(name,'terms by order',{key:len(v) for key,v in ans.items()},flush=True)
        mult.cache_clear()
        return answer
