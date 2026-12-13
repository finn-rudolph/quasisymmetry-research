"""Exact weighted series at the origin of the fast boundary.
-delta t = t.  Indices are in half powers, a half-mode set to zero.
"""
from horizon import *
from flint import fmpq_mat
class Series:
 def __init__(self,q,N=20,env=None):
    self.q=q
    self.N=N
    self.names='A B W J Y C d h'.split()
    self.idx={j:i for i,j in enumerate(self.names)}
    self.ctx=fmpq_mpoly_ctx.get(self.names)
    self.g=g=dict(zip(self.names,self.ctx.gens()))
    self.zero,self.one=self.ctx.constant(0),self.ctx.constant(1)
    A,B,W,J,Y,C,d,h=self.ctx.gens()
    self.vars=qs=list(q.field)
    assert qs==["u","v","a","b","s","y","K"]
    self.xs={j:[self.zero]*(N+1) for j in self.vars}
    self.free={2:[(0,A),(1,B)],4:[(3,W),(5,Y)],7:[(3,J)],10:[(6,C)]}
    self.data={}
    for nm,f in {**q.field,'R':q.R}.items():
        tab=defaultdict(lambda:self.zero)
        for mon,c in f.to_dict().items():
            w={j:i for j,i in zip(q.names,mon) if i}
            val=c*d**w.pop('d',0)*h**w.pop('H',0)
            key=tuple(j for j in qs for i in range(w.pop(j,0)))
            assert not w
            tab[key]+=val
        self.data[nm]=tab
    self.L=[[self.data[j].get((k,),self.zero) for k in qs] for j in qs]
    self.memo={}
 def product(self,key,i):
    if len(key)==1:return self.xs[key[0]][i]
    u=(key,i)
    if u not in self.memo:
        self.memo[u]=sum((self.product(key[:-1],i-j)*self.xs[key[-1]][j] for j in range(2,i-1) if self.xs[key[-1]][j]),self.zero)
    return self.memo[u]
 def coeff(self,name,i,lim=1):
    return sum((self.product(key,i)*v for key,v in self.data[name].items() if len(key)>=lim),self.zero)
 def solve(self,verbose=0):
    for i in range(2,self.N+1):
        c=fmpq(i,2)
        # linear system for i/2 + L
        f={j:self.coeff(j,i,2) for j in self.vars}
        x={}
        for j,v in self.free.get(i,[]):x[self.vars[j]]=v
        for nm,w in [('u',1),('v',1),('y',2),('K',5)]:
            if w!=c:x[nm]=-f[nm]/(c-w)
        x['a']=-(f['a']+x['u']/2-self.g['d']*x['y']/8)/(c-fmpq(1,2))
        F=f['s']-5*x['v']/2
        if i not in (4,7):
            x['b']=(F-(c-fmpq(9,2))*f['b'])/((c-2)*(c-fmpq(7,2)))
        x['s']=-f['b']-(c-1)*x['b']
        for j in self.vars:self.xs[j][i]=x[j]
        for j in self.vars:
            assert self.coeff(j,i)+c*x[j]==0,(j,i,self.coeff(j,i)+c*x[j])
        r=self.coeff('R',i)
        self.xs.setdefault('R',[self.zero]*(self.N+1))[i]=r
        if verbose:
            print('i',i,'size',len(r),r if len(r)<40 else '',flush=True)
            if i<=8 and verbose>1:
                print(x)
    return self.xs['R']
if __name__=='__main__':
    import sys
    n=int(sys.argv[1]) if len(sys.argv)>1 else 20
    q=Horizon().extend()
    s=Series(q,n)
    s.solve(2)
