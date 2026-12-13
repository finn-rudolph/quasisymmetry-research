"""Taylor normal field along H1 and H2, at ell=0 or finite ell.
For H1 set a = -u/(1+4u) + da. Use z=1/(1+4u) internally.
For H2 shift a = d y/12 + da.
"""
from horizon import *
import sympy as sp
def expr(q,f,env=None):
    env=env or {}
    vals=[env.get(j,sp.Symbol(j)) for j in q.names]
    return sp.Add(*(sp.Rational(int(c.p),int(c.q))*sp.Mul(*(z**int(e) for z,e in zip(vals,m) if e)) for m,c in f.to_dict().items()))
class Normal(Horizon):
 def prepare(self,family=1,N=2,full=False):
    self.extend()
    g=self.g
    j,u,v,a,b,s,y,d,c,L,K,z=[g[t] for t in 'J u v a b s y d c m K z'.split()]
    self.family=family
    if full:
        f=self.F.copy();R=self.Q
    else:
        f=self.field.copy();R=self.R
    if family==1:
        # h = 1/(1+4u)
        self.base='u'
        self.rules.append(4*u*z+z-1)
        f['z']=-4*z*z*f['u']
        a0=-u*z
        b0=a0+2*u
        s0=u/2+a0/2+2*u*a0-2*a0*a0-4*u*u
        mp={'a':a0+a,'v':-j*(u+v),'b':j*(b0+b),'s':j*(s0+s)}
        changes=dict(v=j*v-u,a=a-a0,b=-j*b-b0,s=-j*s-s0)
        self.cols='a b s v y K'.split()
    else:
        self.base='y'
        a0=d*y/12
        b0=a0
        s0=-a0*(1+2*a0)
        mp={'a':a+a0,'v':-j*v,'b':j*(b+b0),'s':j*(s+s0)}
        changes=dict(v=j*v,a=a-a0,b=-j*b-b0,s=-j*s-s0)
        self.cols='a b s u v K'.split()
    if full:self.cols+=['c']
    self.wt={k:1 for k in self.cols}
    self.field={nm:self.cut(self.map(self.D(changes[nm],f) if nm in changes else h,**mp),N) for nm,h in f.items()}
    self.R=self.cut(self.map(R,**mp),N)
    for nm,h in {**self.field,'R':self.R}.items():
        assert not h.subs({s:0 for s in self.cols}) or nm in [self.base,'z','m'],(nm,h)
    self.N=N
 def iterate(self,N=9,f=None):
    if f is None:f=self.R
    for i in range(N+1):
        if i: f=self.cut(self.D(f),self.N)
        yield f
 def matrix(self,forms,point=1,extra=None):
    env={'J':sp.I}
    if point is not None:
        p=sp.Rational(point)
        env.update({self.base:p})
        if self.family==1:env.update(z=1/(1+4*p))
    if extra:env.update(extra)
    rows=[]
    for f in forms:
        l=self.parts(f).get(1,self.zero)
        rows.append([sp.expand(expr(self,l.derivative(self.idx[j]),env)) for j in self.cols])
    return sp.Matrix(rows)
def rank(family=1,N=9,full=0):
 q=Normal()
 q.prepare(family,1,full)
 F=list(q.iterate(N))
 M=q.matrix(F)
 print('names',q.cols)
 print(M[:2,:])
 V=M
 if full:
    V=M[:,:-1]
    E=sp.Matrix([sp.expand(x) for x in M[:,-1]])
    print('first col c',list(E[:3,:]))
 print('nrows',M.rows,flush=True)
 for val in [0,1,-4,12]:
    U=V.subs({'d':val})
    print('d',val,'pivots',U.rref()[1],'ker',U.nullspace() if val in [0,1] else '-',flush=True)
 if family==1:
    print('generic',V.nullspace(),flush=True)
if __name__=='__main__':rank(*map(int,sys.argv[1:]))
