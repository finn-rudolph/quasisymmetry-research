"""Positive-mode algebraic curves through the four equilibria on the p chart."""
from end2 import *
def fr(s):
 a=sp.Rational(s)
 return fmpq(int(a.p),int(a.q))
class Expansion(Fast):
 def __init__(self,q,N,B=3):
    self.q=q;self.N=N;self.B=B
    self.names='X Y V W d h'.split()
    self.ctx=fmpq_mpoly_ctx.get(self.names)
    self.g=g=dict(zip(self.names,self.ctx.gens()))
    self.zero,self.one=self.ctx.constant(0),self.ctx.constant(1)
    X,Y,V,W,d,h=self.ctx.gens()
    self.vars=qs=q.vars
    self.xs={j:[self.zero]*(N+1) for j in self.vars}
    self.free={3:{1:[('x',X),('y',Y)],3:[('v',V)]},2:{1:[('x',X)]},1:{1:[('v',V)]}}[B]
    self.rate={3:2,2:1,1:2}[B]
    self.data={}
    pt=q.point(-4,1,B)
    mp={k:q.g[k]+fr(pt[k]) for k in qs}
    for nm,f in {**q.FF,'R':q.R0,'N':q.N0}.items():
        tab=defaultdict(lambda:self.zero)
        f=q.map(f,**mp)
        for mon,c in f.to_dict().items():
            w={j:i for j,i in zip(q.names,mon) if i}
            val=c*d**w.pop('d',0)*h**w.pop('H',0)
            key=tuple(j for j in qs for i in range(w.pop(j,0)))
            assert not w
            tab[key]+=val
        self.data[nm]=tab
    self.memo={}
    self.M=sp.Matrix([[expr(self,self.data[nm].get((k,),self.zero)) for k in qs] for nm in qs+['R','N']])
    assert not any(s.free_symbols for s in self.M)
 def solve(self,verbose=True):
    q=self.q
    self.rows=[];self.by=[]
    for i in range(1,self.N+1):
        rhs=[-self.coeff(nm,i,2) for nm in q.vars+['R','N']]
        M=self.M-sp.eye(9,7)*self.rate*i
        for nm,h in self.free.get(i,[]):
            M=M.col_join(sp.Matrix([[int(k==nm) for k in q.vars]]))
            rhs.append(h)
        ind=M.T.rref()[1]
        assert len(ind)==7
        inv=M[ind,:].inv()
        def dot(co,V):return sum((fr(e)*f for e,f in zip(co,V)),self.zero)
        result=[dot(row,[rhs[j] for j in ind]) for row in inv.tolist()]
        defects=[]
        for l,(row,h) in enumerate(zip(M.tolist(),rhs)):
            f=dot(row,result)-h
            if f:
                defects.append(f)
                self.rows.append(f)
                if verbose:print('R',i,l,len(f),f.factor() if len(f)<18 else '-',flush=True)
        self.by.append(defects)
        for k,h in zip(q.vars,result):self.xs[k][i]=h
        if i<3:print('sol',i,result,flush=True)
 def test(self,mp,char=0,N=None):
    pol=[f.subs(mp) for row in self.by[:N] for f in row]
    vs=[nm for j,nm in enumerate(self.names) if any(f.degrees()[j]>0 for f in pol)]
    print(self.B,'N',N or self.N,'vars',vs,'env',mp,flush=True)
    if not vs:
        print('constant',list(filter(bool,pol))[:5],flush=True)
        return
    return run(pol,vs,char,30)
def calc(N,*args):
 q=Lift('u');q.lift()
 for B in args or [1,2,3]:
    A=Expansion(q,N,B)
    A.solve()
    if B==1:
        A.test(dict(V=1))
    if B==2:
        A.test(dict(X=1))
    if B==3:
        A.test(dict(X=0,Y=1))
        A.test(dict(X=0,Y=0,V=1))
        A.test(dict(X=1))
if __name__=='__main__':calc(*map(int,sys.argv[1:]))
