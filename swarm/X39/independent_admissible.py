# Last updated 2026-11-21 14:21 by X39 (Codex, independent-check subagent)
"""Independent exact-Q construction from sparse Cartesian PDE residuals.

No imports or executed definitions from other swarm lanes. Polynomial arithmetic
uses fractions.Fraction; completions use flint exact matrices; final annihilator
and span calculations use SymPy, independently of check_admissible.py.

Run: SW_TIMEOUT=900 swarm/sw run X39 swarm/X39/independent_admissible.py [h g s [maxstage]]
"""
from fractions import Fraction as Q
from math import comb
from time import monotonic
from datetime import datetime
import sympy as sp
import sys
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
h,g,s=(list(map(Q,sys.argv[1:4])) if len(sys.argv)>=4 else [Q(2),Q(3),Q(5)])
maxstage=int(sys.argv[4]) if len(sys.argv)>=5 else 11
bg=(add(Z,scale(h,mul(X,Y)),mul(X,Z)),[add(scale(h-g/2,Y),Z),scale(2*s-h+g/2,X),add(ONE,scale(-1,X))])
for n in [3,4]: bg=solve(constant,bg,[n],nonlin=True,seed_free=True)
assert not rows(nonlinear(bg),[1,2,3,4])
log('Independent background satisfies all equations through level4; h,g,s=',h,g,s)
log('Background monomial data',str(bg))

q=2*bg[1][2].get((2,0,0),Q(0))
uy=bg[1][1].get((2,0,0),Q(0))
ux=bg[1][0].get((1,1,0),Q(0))
ch=bg[0].get((2,1,0),Q(0))
omega=(-13440*h*uy-20160*h*ux+53760*s*ch
       +q*(134400*h*h+134400*h*s-107520*s*s)+967680*h**3*s
       -436800*h*h*g*s+322560*h*h*s*s-430080*h*g*s*s
       -967680*h*s**3-40320*h*s+3360*g*s)
H=h+2*s
if h*s:
    F=5*h+4*s; E=(s-h)*F; beta=3*F*(g-4*h+4*s)
    alpha=-omega/(17920*h*s)-Q(3,2)*H*H
    tt=36*h*(2*h+s)

def canonical_columns(L):
    m=L-7; re=harmonic(m); r2=add(mul(X,X),mul(Y,Y))
    c=(4*alpha+30*E+(m-3)*beta)/(m+1)
    A=mul(Z,harmonic(m+2))
    B=mul(Z,mono((m+2,0,0)))
    C=add(scale(-2*H,mul(Z,mul(r2,re))),mul(mul(Z,Z),harmonic(m+1,True)))
    D=add(mul(Z,add(scale(tt,mul(mul(Y,Y),re)),scale(c,mul(r2,re)))),
          scale(-6*H,mul(mul(Z,Z),mul(Y,re))),mul(mul(Z,mul(Z,Z)),re))
    return [A,B,C,D]

def obstruction(direction,degree):
    chi,u=bg; f,w=direction; B,b=grad(chi),grad(f)
    F=dot(B,B)
    raw=add(dot(w,grad(F)),dot(u,grad(scale(2,dot(B,b)))))
    return {m:c for m,c in lap(raw).items() if sum(m)==degree and m[2]>0}

matrices={}; coordinates={}
for L in range(9,maxstage+1):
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
    assert A.rank()<=4
    if h*s:
        canon=canonical_columns(L)
        CM=sp.Matrix([[sp.Rational(col.get(m,Q(0))) for col in canon] for m in ms])
        cr,ar,jr=CM.rank(),A.rank(),A.row_join(CM).rank()
        log('CANONICAL IMAGE CHECK',L,'actual rank',ar,'canonical rank',cr,'joined rank',jr)
        assert (ar,cr,jr)==(4,4,4)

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

p=2240*h*s
lam10={(3,2,1):p,(1,4,1):2*p,(3,1,2):-2*H*p,(1,3,2):2*H*p,(3,0,3):-omega}
v10=sp.Matrix([[sp.Rational(lam10.get(m,Q(0))) for m in coordinates[10]]])
assert v10*matrices[10]==sp.zeros(1,5)
pull={(a-1,b,c):w/a for (a,b,c),w in lam10.items()}
v9=sp.Matrix([[sp.Rational(pull.get(m,Q(0))) for m in coordinates[9]]])
defect=v9*matrices[9]
expected=4300800*h*h*s*s*(5*h+4*s)*(g-4*h+4*s)
log('Independent dx pull defect',str(defect.tolist()),'predicted X0 factor',str(expected))
assert list(defect)==[0,0,0,0,expected]

K={L:[v.T for v in matrices[L].T.nullspace()] for L in matrices}
for L in range(10,maxstage+1):
    families=[(L-1,'x')]
    if L>=11: families += [(L-2,op) for op in ['xx','yy','yz','zz']]
    raw=[]; good=[]
    for lo,op in families:
        lifted=[lift(v,lo,L,op) for v in K[lo]]
        valid=admissible(lifted,matrices[L]); raw.extend(lifted); good.extend(valid)
        log('Family',L,op,'input',len(lifted),'admissible',len(valid))
        assert all(v*matrices[L]==sp.zeros(1,5) for v in valid)
    weak=len(admissible(raw,matrices[L])); strong=len(rowbasis(good,matrices[L].rows))
    log('RESULT',L,'K',len(K[L]),'weak',weak,'admissible_span',strong)
    if (h,g,s)==(2,3,5):
        if L in [10,11]:
            assert (len(K[L]),weak,strong)==((5,4,4) if L==10 else (12,12,10))
        else:
            assert (weak,strong)==(len(K[L]),len(K[L])-1)
    # A corrupted candidate must be rejected by the full image matrix.
    bad=K[L][0].copy(); bad[0,0]+=1
    if bad*matrices[L]==sp.zeros(1,5):
        j=next(i for i in range(matrices[L].rows) if any(matrices[L][i,k] for k in range(5)))
        bad[0,j]+=1
    assert bad*matrices[L]!=sp.zeros(1,5)
log('ALL CHECKS PASS; exact rational sample, independent PDE construction and SymPy span calculation; seconds',round(monotonic()-t0,2))
