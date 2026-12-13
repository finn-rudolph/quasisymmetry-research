"""Recompose the unshifted polynomials as truncated univariate series.
Check all the equations, including the unused ones used as constraints."""
from flint import fmpq
from functools import lru_cache
from positive import Positive,boundary,points,qq
from wide import Recurrence,wide,points as wide_points,sp
from hfront import build,point
from hinv import reciprocal
from hfseries import setup

def verify(name,r,center,F):
    N=r.N
    def constant(c):
        return (c,)+(r.zero,)*N
    coeff={k:tuple([qq(center.get(k,0))*r.one]+v[1:]) for k,v in r.xs.items()}
    for k in ('d','H'):
        if k.lower() in r.g:coeff[k]=constant(r.g[k.lower()])
    @lru_cache(None)
    def compose(mon):
        if not mon:return constant(r.one)
        if len(mon)==1:return coeff[mon[0]]
        mid=len(mon)//2
        a=compose(mon[:mid]);b=compose(mon[mid:])
        return tuple(sum((x*y for x,y in zip(a,b[t::-1]) if x and y),r.zero) for t in range(N+1))
    defects=[[] for _ in range(N+1)]
    for label,f in F.items():
        out=[r.zero]*(N+1)
        for m,c in f.to_dict().items():
            term=compose(tuple(k for k,e in zip(r.q.names,m) for _ in range(int(e))))
            for i,b in enumerate(term):
                if b:out[i]+=c*b
        if label in r.vars:
            out=[b-qq(r.rate)*i*coeff[label][i] for i,b in enumerate(out)]
        assert not out[0]
        for i,b in enumerate(out):
            if b:defects[i].append(b)
    assert defects[1:]==r.by,name
    for i,L in r.free.items():
        for k,v in L:assert coeff[k][i]==v
    print(name,len(F),'equations through index',N,'checked',sum(map(len,defects)),'defects')

def main():
    q=boundary()
    for t,i in [('P',12),('B2',4),('B3',6)]:
        r=Positive(q,t,i).solve()
        verify('bounded '+t,r,points(q)[t],dict(q.FF,R=q.R0,H=q.H0))
    q=wide()
    for t,N,rate,slots in [('B2',4,1,{1:[('x','X')]}),('B3',6,2,{1:[('x','X'),('y','Y')],3:[('v','T')]})]:
        pt=wide_points(q)[t]
        r=Recurrence(q,pt,N,rate,slots).solve()
        verify('infinite '+t,r,pt,dict(q.FF,R=q.R0,N=q.N0))
    for tag,size,index,fn in [('finite',20,8,build),('reciprocal',16,6,reciprocal)]:
        q=setup(fn())
        free={2:[('u','X'),('v','V')],4:[('b','B'),('y','Y')],7:[('b','J')],index:[('z','U')]}
        r=Recurrence(q,point(q),size,sp.Rational(-1,2),free,names='X V Y B J U d h').solve()
        verify(tag,r,point(q),dict(q.FF,R=q.R0,N=q.N0))
    print('Univariate compositions PASS')
if __name__=='__main__':
    try:main()
    except Exception:
        import traceback,sys
        traceback.print_exc()
        sys.exit(3)
