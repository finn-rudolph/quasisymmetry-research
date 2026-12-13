"""Finite exact coefficients of boundary curves at the other isotropic endpoint."""
from iso_end import *
from hseries import Series
class Fast(Series):
 def __init__(self,q,N):
    self.q=q;self.N=N
    self.names='X Y B V A C W d h'.split()
    self.idx={k:i for i,k in enumerate(self.names)}
    self.ctx=fmpq_mpoly_ctx.get(self.names)
    self.g=g=dict(zip(self.names,self.ctx.gens()))
    self.zero,self.one=self.ctx.constant(0),self.ctx.constant(1)
    X,Y,B,V,A,C,W,d,h=self.ctx.gens()
    self.vars=qs=q.vars
    self.xs={j:[self.zero]*(N+1) for j in self.vars}
    self.free={1:[('x',X),('y',Y),('s',B)],2:[('v',V),('a',A),('b',C)],3:[('K',W)]}
    self.data={}
    for nm,f in {**q.ff,'R':q.R}.items():
        tab=defaultdict(lambda:self.zero)
        for mon,c in f.to_dict().items():
            w={j:i for j,i in zip(q.names,mon) if i}
            val=c*d**w.pop('d',0)*h**w.pop('H',0)
            key=tuple(j for j in qs for i in range(w.pop(j,0)))
            assert not w
            tab[key]+=val
        self.data[nm]=tab
    self.memo={}
 def product(self,key,i):
    if len(key)==1:return self.xs[key[0]][i]
    u=(key,i)
    if u not in self.memo:
        self.memo[u]=sum((self.product(key[:-1],i-j)*self.xs[key[-1]][j] for j in range(1,i-len(key)+2) if self.xs[key[-1]][j]),self.zero)
    return self.memo[u]
 def solve(self,verbose=True):
    q=self.q
    self.rows=[self.zero]
    for i in range(1,self.N+1):
        rhs=[-self.coeff(nm,i,2) for nm in q.vars]
        M=q.M-sp.eye(7)*2*i
        for nm,h in self.free.get(i,[]):
            M=M.col_join(sp.Matrix([[int(k==nm) for k in q.vars]]))
            rhs.append(h)
        ind=M.T.rref()[1]
        inv=M[ind,:].inv()
        def dot(co,V):return sum((fmpq(int(e.p),int(e.q))*f for e,f in zip(co,V)),self.zero)
        result=[dot(row,[rhs[j] for j in ind]) for row in inv.tolist()]
        for j,(row,h) in enumerate(zip(M.tolist(),rhs)):
            f=dot(row,result)-h
            assert not f,(j,h,f)
        for k,h in zip(q.vars,result):
            self.xs[k][i]=h
        for k in q.vars:assert self.coeff(k,i)==2*i*self.xs[k][i]
        f=self.coeff('R',i)
        self.rows.append(f)
        if verbose:print('res',i,len(f),f if len(f)<41 else '-',flush=True)
    X,Y,B,V,A,C,W,d,h=self.ctx.gens()
    assert self.rows[2].derivative(self.idx['C'])==-48*self.one
    self.C0=C+self.rows[2]/48
    self.red=[f.compose(X,Y,B,V,A,self.C0,W,d,h) for f in self.rows]
    if verbose:
        for i,f in enumerate(self.red):
            if not f:continue
            print('reduced',i,len(f),f if len(f)<25 else '-',flush=True)
            if i<7:print('factor',f.factor(),flush=True)
if __name__=='__main__':
 q=End('u');q.init();t=Fast(q,int(sys.argv[1]));t.solve()
