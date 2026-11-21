# Last updated 2026-11-21 14:12 by X39 (Codex, independent-check subagent)
"""Independent exact-Q construction from sparse Cartesian PDE residuals.

No imports or executed definitions from other swarm lanes. Polynomial arithmetic
uses fractions.Fraction; completions use flint exact matrices; final annihilator
and span calculations use SymPy, independently of check_admissible.py.

Run: SW_TIMEOUT=900 swarm/sw run X39 swarm/X39/independent_admissible.py
"""
from fractions import Fraction as Q
from math import comb
from time import monotonic
from datetime import datetime
import sympy as sp
from flint import fmpq, fmpq_mat

t0 = monotonic()

def log(*a):
    print(datetime.now().strftime('%Y-%m-%d %H:%M:%S'), *a, flush=True)

def clean(p):
    return {m:c for m,c in p.items() if c}

def add(*ps):
    r = {}
    for p in ps:
        for m,c in p.items(): r[m] = r.get(m,Q(0)) + c
    return clean(r)

def scale(c,p):
    return clean({m:Q(c)*a for m,a in p.items()})

def mul(p,q):
    r = {}
    for m,a in p.items():
        for n,b in q.items():
            k = tuple(m[i]+n[i] for i in range(3))
            r[k] = r.get(k,Q(0)) + a*b
    return clean(r)

def d(p,i):
    r = {}
    for m,a in p.items():
        if m[i]:
            k = list(m); k[i] -= 1
            r[tuple(k)] = a*m[i]
    return r

def grad(p): return [d(p,i) for i in range(3)]
def lap(p): return add(*(d(d(p,i),i) for i in range(3)))
def dot(p,q): return add(*(mul(a,b) for a,b in zip(p,q)))
def adv(p,q): return [add(*(mul(p[j],d(q[i],j)) for j in range(3))) for i in range(3)]
def mono(m,c=1): return {m:Q(c)} if c else {}
def mons(n): return [(a,b,n-a-b) for a in range(n,-1,-1) for b in range(n-a,-1,-1)]

X,Y,Z = [mono(tuple(int(i==j) for i in range(3))) for j in range(3)]
ONE = mono((0,0,0))
ZERO = {}

def plus(a,b): return (add(a[0],b[0]),[add(a[1][i],b[1][i]) for i in range(3)])
def times(c,a): return (scale(c,a[0]),[scale(c,p) for p in a[1]])
def stream(p): return ({},[d(p,1),scale(-1,d(p,0)),{}])
def gel(p): return (p,[{},{},{}])
def kk(p): return (mul(Z,p),[mul(Z,d(p,0)),mul(Z,d(p,1)),scale(-1,p)])

def harmonic(n,imag=False):
    return {(n-j,j,0):Q(comb(n,j)*((-1)**(j//2))) for j in range(n+1) if j%2==int(imag)}

def nonlinear(pair):
    chi,u=pair; B=grad(chi)
    a,b=adv(u,B),adv(B,u)
    return [lap(chi),add(*(d(u[i],i) for i in range(3))),
            *(add(a[i],scale(-1,b[i])) for i in range(3)),add(dot(u,B),scale(-1,ONE))]

def linear(bg,v):
    chi,u=bg; f,w=v; B=grad(chi); b=grad(f)
    a,c,e,g=adv(w,B),adv(B,w),adv(u,b),adv(b,u)
    return [lap(f),add(*(d(w[i],i) for i in range(3))),
            *(add(a[i],scale(-1,c[i]),e[i],scale(-1,g[i])) for i in range(3)),add(dot(w,B),dot(u,b))]

def rows(res,levels):
    return {(j,n,m):v for n in levels for j,p in enumerate(res) for m,v in p.items()
            if sum(m)==n-(1 if j==5 else 2)}

def unknowns(levels):
    out=[]
    for n in levels:
        for c in range(4):
            for m in mons(n if c==0 else n-1):
                if (m[1]+m[2])%2 == (1 if c in (0,1) else 0): out.append((c,m))
    return out

def unit(unk):
    c,m=unk
    if c==0: return gel(mono(m))
    v=[{},{},{}]; v[c-1]=mono(m)
    return ({},v)

def assemble(unks,xs):
    out=({},[{},{},{}])
    for u,c in zip(unks,xs):
        if c: out=plus(out,times(c,unit(u)))
    return out

def fq(q): return fmpq(q.numerator,q.denominator)
def frac(q): return Q(str(q))

def solve(bg,initial,levels,nonlin=False,seed_free=False):
    unks=unknowns(levels)
    rhs=rows(nonlinear(initial) if nonlin else linear(bg,initial),levels)
    cols=[rows(linear(bg,unit(u)),levels) for u in unks]
    keys=sorted(set(rhs).union(*(set(c) for c in cols)))
    A=fmpq_mat(len(keys),len(unks)+1)
    for i,k in enumerate(keys):
        for j,c in enumerate(cols):
            if k in c: A[i,j]=fq(c[k])
        A[i,len(unks)]=fq(-rhs.get(k,Q(0)))
    R,rank=A.rref()
    piv=[]
    for i in range(rank):
        j=next(j for j in range(len(unks)+1) if R[i,j])
        assert j<len(unks),('inconsistent',levels,k)
        piv.append((i,j))
    free=[j for j in range(len(unks)) if j not in {j for _,j in piv}]
    xs=[Q(0)]*len(unks)
    if seed_free:
        for k,j in enumerate(free): xs[j]=Q(k+1,k+2)
    for i,j in piv:
        xs[j]=frac(R[i,len(unks)])-sum((frac(R[i,k])*xs[k] for k in free),Q(0))
    result=plus(initial,assemble(unks,xs))
    rr=rows(nonlinear(result) if nonlin else linear(bg,result),levels)
    assert not rr,('residual after solve',levels,rr)
    return result

constant=(Z,[{}, {}, ONE])
h,g,s=Q(2),Q(3),Q(5)
bg=(add(Z,scale(h,mul(X,Y)),mul(X,Z)),[add(scale(h-g/2,Y),Z),scale(2*s-h+g/2,X),add(ONE,scale(-1,X))])
for n in [3,4]: bg=solve(constant,bg,[n],nonlin=True,seed_free=True)
assert not rows(nonlinear(bg),[1,2,3,4])
log('Independent background satisfies all equations through level4; h,g,s=',h,g,s)
log('Background monomial data',str(bg))

def obstruction(direction,degree):
    chi,u=bg; f,w=direction; B,b=grad(chi),grad(f)
    F=dot(B,B)
    raw=add(dot(w,grad(F)),dot(u,grad(scale(2,dot(B,b)))))
    return {m:c for m,c in lap(raw).items() if sum(m)==degree and m[2]>0}

matrices={}; coordinates={}
for L in [9,10,11]:
    n=L-2
    dirs=[gel(harmonic(n,True)),stream(harmonic(n)),stream(mono((n,0,0))),
          plus(kk(harmonic(n-1)),stream(scale(-(h+s),mul(add(mul(X,X),mul(Y,Y)),harmonic(n-2)))))]
    completed=[solve(bg,v,[n+1]) for v in dirs]
    f=plus(times(2*h+s,gel(harmonic(n-1,True))),times(-s,stream(harmonic(n-1))))
    completed.append(solve(bg,f,[n,n+1]))
    cols=[obstruction(v,L-4) for v in completed]
    ms=[m for m in mons(L-4) if m[2]>0 and (m[1]+m[2])%2==1]
    assert all(m in ms for col in cols for m in col)
    A=sp.Matrix([[sp.Rational(col.get(m,Q(0))) for col in cols] for m in ms])
    matrices[L]=A; coordinates[L]=ms
    log('Stage',L,'matrix',A.rows,A.cols,'rank',A.rank(),'kernel',len(A.T.nullspace()),'elapsed',round(monotonic()-t0,2))
    log('Stage',L,'matrix data',str(A.tolist()))
    assert A.rank()==4

def matrix_from_rows(vs,n):
    return sp.Matrix.vstack(*vs) if vs else sp.zeros(0,n)

def rowbasis(vs,n):
    return matrix_from_rows(vs,n).rowspace()

def lift(v,lo,hi,op):
    src={m:v[0,i] for i,m in enumerate(coordinates[lo])}
    shifts={'x':(1,0,0),'xx':(2,0,0),'yy':(0,2,0),'yz':(0,1,1),'zz':(0,0,2)}
    shift=shifts[op]; out=[]
    for m in coordinates[hi]:
        dst=tuple(m[i]-shift[i] for i in range(3)); w=1
        for i in range(3):
            for j in range(shift[i]): w*=m[i]-j
        out.append(w*src.get(dst,0))
    return sp.Matrix([out])

def admissible(vs,A):
    B=matrix_from_rows(rowbasis(vs,A.rows),A.rows)
    if not B.rows: return []
    return [v.T*B for v in (B*A).T.nullspace()]

K={L:[v.T for v in matrices[L].T.nullspace()] for L in matrices}
for L in [10,11]:
    families=[(L-1,'x')]
    if L==11: families += [(L-2,op) for op in ['xx','yy','yz','zz']]
    raw=[]; good=[]
    for lo,op in families:
        lifted=[lift(v,lo,L,op) for v in K[lo]]
        valid=admissible(lifted,matrices[L]); raw.extend(lifted); good.extend(valid)
        log('Family',L,op,'input',len(lifted),'admissible',len(valid))
        assert all(v*matrices[L]==sp.zeros(1,5) for v in valid)
    weak=len(admissible(raw,matrices[L])); strong=len(rowbasis(good,matrices[L].rows))
    log('RESULT',L,'K',len(K[L]),'weak',weak,'admissible_span',strong)
    assert (len(K[L]),weak,strong)==((5,4,4) if L==10 else (12,12,10))
    # A corrupted candidate must be rejected by the full image matrix.
    bad=K[L][0].copy(); bad[0,0]+=1
    if bad*matrices[L]==sp.zeros(1,5):
        j=next(i for i in range(matrices[L].rows) if any(matrices[L][i,k] for k in range(5)))
        bad[0,j]+=1
    assert bad*matrices[L]!=sp.zeros(1,5)
log('ALL CHECKS PASS; exact rational sample, independent PDE construction and SymPy span calculation; seconds',round(monotonic()-t0,2))
