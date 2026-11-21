# Last updated 2026-11-21 14:51 by X39 (Codex, symbolic-structure subagent)
"""Indeterminate-degree symbol completion in complex harmonic coordinates.

Run only via swarm/sw run X39 swarm/X39/allstage_symbolic.py.
Uses the already checked low background, but a new explicit symbol inverse.
"""
from pathlib import Path
from math import comb
from time import monotonic
import sympy as sp
from sympy.polys.rings import ring
from sympy.polys.domains import QQ_I

START=monotonic()
N=sp.Symbol('N')
base=QQ_I.frac_field(N)
PN=['h','g','s']+['a%d'%i for i in range(4)]+['c%d'%i for i in range(5)]
pr,*pg=ring(','.join(PN),base)
ZERO=pr.zero
ONE=pr.one
II=pr.ground_new(base.from_sympy(sp.I))
NN=pr.ground_new(base.from_sympy(N))
h,g,s=pg[:3]
N_DEN_ROOTS=set()

def scalar(x):
    if hasattr(x,'ring'): return x
    return pr.ground_new(base.from_sympy(sp.sympify(x)))

class P:
    def __init__(self,terms=None,high=False):
        self.d={m:scalar(c) for m,c in (terms or {}).items() if c}
        self.high=high
    def __add__(self,o):
        if not isinstance(o,P): o=P({(0,0,0):o})
        assert not self.d or not o.d or self.high==o.high
        r=dict(self.d)
        for m,c in o.d.items():
            r[m]=r.get(m,ZERO)+c
            if not r[m]: del r[m]
        return P(r,self.high if self.d else o.high)
    def __neg__(self): return P({m:-c for m,c in self.d.items()},self.high)
    def __sub__(self,o): return self+-o
    def __mul__(self,o):
        if not isinstance(o,P): return P({m:c*scalar(o) for m,c in self.d.items()},self.high)
        assert not(self.high and o.high)
        r={}
        for m,c in self.d.items():
            for n,d in o.d.items():
                k=tuple(m[i]+n[i] for i in range(3))
                r[k]=r.get(k,ZERO)+c*d
        return P(r,self.high or o.high)
    def __rmul__(self,o): return self*o
    def der(self,i):
        r={}
        for m,c in self.d.items():
            power=NN+m[0] if i==0 and self.high else scalar(m[i])
            if power:
                k=list(m);k[i]-=1
                r[tuple(k)]=c*power
        return P(r,self.high)
    def integ_z(self):
        return P({(a,b,c+1):v/scalar(c+1) for (a,b,c),v in self.d.items()},self.high)
    def at_z(self,j):
        return P({(a,b,0):v for (a,b,c),v in self.d.items() if c==j},self.high)
    def part(self,degree):
        return P({m:c for m,c in self.d.items() if sum(m)==degree},self.high)
    def ztype(self): return P({m:c for m,c in self.d.items() if m[2]>0},self.high)
    def iszero(self): return not self.d

def dx(p): return p.der(0)+p.der(1)
def dy(p): return (p.der(0)-p.der(1))*II
def dz(p): return p.der(2)
def grad(p): return [dx(p),dy(p),dz(p)]
def lap2(p): return p.der(0).der(1)*4
def lap(p): return lap2(p)+dz(dz(p))
def dot(a,b): return sum((x*y for x,y in zip(a,b)),P())
def adv(a,b): return [dot(a,grad(p)) for p in b]
def mulpart(p,q,degree):
    assert not(p.high and q.high)
    out={}
    for m,c in p.d.items():
        for n,d in q.d.items():
            if sum(m)+sum(n)!=degree: continue
            key=tuple(m[i]+n[i] for i in range(3))
            out[key]=out.get(key,ZERO)+c*d
    return P(out,p.high or q.high)
def dotpart(a,b,degree):return sum((mulpart(p,q,degree) for p,q in zip(a,b)),P())
def advpart(a,b,degree):return [dotpart(a,grad(p),degree) for p in b]
def pairadd(a,b):return (a[0]+b[0],[x+y for x,y in zip(a[1],b[1])])
def stream(p):return (P(high=p.high),[dy(p),-dx(p),P(high=p.high)])
def invlap(p):
    out={}
    for (a,b,c),v in p.d.items():
        assert c==0 and b>=0
        if p.high: N_DEN_ROOTS.add(-a-1)
        den=4*(NN+a+1 if p.high else scalar(a+1))*scalar(b+1)
        out[(a+1,b+1,0)]=v/den
    return P(out,p.high)
def invdy(p):
    assert p.high
    out=P(high=True)
    for (a,b,c),v in p.d.items():
        assert c==0 and b>=0
        falling=1; rising=ONE
        for j in range(b+1):
            N_DEN_ROOTS.add(-a-j-1)
            rising*=NN+a+j+1
            if j: falling*=b-j+1
            out+=P({(a+j+1,b-j,0):v*falling/(II*rising)},True)
    assert dy(out).d==p.d
    return out

# Read only the low background (the earlier fixed-stage engine is not used for completion).
SRC='swarm/M63/review/ref_stages.py'
head=Path(SRC).read_text().split('# ---------------------------------------------------------------- stages L = 9, 10, 11')[0]
ns={'__name__':'low_background'}
exec(compile(head,SRC+' low background','exec'),ns)
def convert(poly):
    out=P()
    for powers,coeff in poly.to_dict().items():
        a,b,c=map(int,powers[:3])
        cp=scalar(str(coeff))
        for par,e in zip(pg,powers[3:]): cp*=par**int(e)
        for j in range(a+1):
            for k in range(b+1):
                # x=(t+w)/2, y=(t-w)/(2i)
                wt=scalar(comb(a,j)*comb(b,k)*(-1)**k)/(scalar(2)**(a+b)*II**b)
                out+=P({(a+b-j-k,j+k,c):cp*wt})
    return out
BG=(convert(ns['chi']),[convert(p) for p in ns['u']])
xx=P({(1,0,0):scalar(sp.Rational(1,2)),(0,1,0):scalar(sp.Rational(1,2))})
yy=P({(1,0,0):ONE/(2*II),(0,1,0):-ONE/(2*II)})
zz=P({(0,0,1):1})
r2=P({(1,1,0):1})
print('BACKGROUND CONVERTED',round(monotonic()-START,2),flush=True)

def linear(bg,d,brdegree,dotdegree):
    chi,u=bg; f,w=d
    B=grad(chi);b=grad(f)
    br=[a-bb+c-dd for a,bb,c,dd in zip(advpart(w,B,brdegree),advpart(B,w,brdegree),advpart(u,b,brdegree),advpart(b,u,brdegree))]
    return br,dotpart(w,B,dotdegree)+dotpart(u,b,dotdegree)

def symbol_complete(direction,offset):
    # level N+offset: bracket degree N+offset-2, dot degree N+offset-1.
    br,dotrow=linear(BG,direction,offset-2,offset-1)
    R=[-p for p in br]
    R0=-dotrow
    T=(R[2]+dz(R0))*scalar(sp.Rational(1,2))
    X=T.integ_z().integ_z()-invlap(T.at_z(0))-zz*invlap(T.at_z(1))
    assert lap(X).iszero(),('inconsistent harmonic symbol',offset,list(lap(X).d))
    cp=invlap(R[2].at_z(0))
    v=[dx(X)-R[0].integ_z()+dx(cp),dy(X)-R[1].integ_z()+dy(cp),R0-dz(X)]
    assert (dx(v[0])+dy(v[1])+dz(v[2])).iszero(),('symbol div',offset)
    for i in range(3): assert (dz(grad(X)[i])-dz(v[i])-R[i]).iszero(),('symbol bracket',offset,i)
    assert (v[2]+dz(X)-R0).iszero()
    out=pairadd(direction,(X,v))
    checkb,checkd=linear(BG,out,offset-2,offset-1)
    assert all(p.iszero() for p in checkb) and checkd.iszero()
    print('COMPLETED',offset,'terms',len(X.d),[len(p.d) for p in v],round(monotonic()-START,2),flush=True)
    return out

def check_branch(direction,label):
    # Conjugate coefficients and swap t,w to form a real polynomial. The
    # following phase test is exactly the desired half-turn parity.
    support=[]
    for component,p in enumerate([direction[0]]+direction[1]):
        parity=-1 if component in (0,1) else 1
        for (a,b,c),v in p.d.items():
            assert a+6>=0 and b>=0 and c>=0,('not polynomial at N=6',label,a,b,c)
            sign=parity*((-1)**c)
            assert all(base.from_sympy(co.as_expr().xreplace({sp.I:-sp.I}))==sign*co for co in v.values()),('half-turn phase',label,component,a,b,c)
            support.append(a)
    print('BRANCH POLYNOMIAL AND INVARIANT',label,'min t shift',min(support),flush=True)

def phi(direction,degree):
    chi,u=BG; f,w=direction; B=grad(chi)
    target=degree+2
    F=sum((dotpart(B,B,j) for j in range(target+3)),P())
    inner=sum((dotpart(B,grad(f),j)*2 for j in range(-1,target+2)),P(high=True))
    raw=dotpart(w,grad(F),target)+dotpart(u,grad(inner),target)
    return lap(raw)

# Positive branch of (2h+s)g(Im t^N)-s stream(Re t^N).
seed=(P({(0,0,0):(2*h+s)/(2*II)},True),[P(high=True)]*3)
seed=pairadd(seed,stream(P({(0,0,0):-s/2},True)))
direction=symbol_complete(seed,1)
ob=phi(direction,-2)
assert ob.ztype().iszero(),('unexpected previous z obstruction',list(ob.ztype().d))
psi=invlap(invdy(ob))*scalar(-sp.Rational(1,2))
direction=pairadd(direction,stream(psi))
assert phi(direction,-2).iszero()
print('STREAM COMPENSATION',len(psi.d),round(monotonic()-START,2),flush=True)
direction=symbol_complete(direction,2)
check_branch(direction,'X0')
column=phi(direction,-1).ztype()
print('COLUMN TERMS',len(column.d),round(monotonic()-START,2),flush=True)

# Canonical positive branches, m=N-4.
H=h+2*s; E=(s-h)*(5*h+4*s); beta=3*(5*h+4*s)*(g-4*h+4*s)
q=scalar(str(ns['q_'])) if False else 2*BG[1][2].d.get((2,0,0),ZERO)
# Intrinsic low-jet coefficients are extracted in Cartesian coordinates before conversion.
def cvpar(poly):
    out=ZERO
    for powers,coeff in poly.to_dict().items():
        assert powers[:3]==(0,0,0)
        cp=scalar(str(coeff))
        for par,e in zip(pg,powers[3:]):cp*=par**int(e)
        out+=cp
    return out
q=cvpar(ns['q_']);uy=cvpar(ns['uy_x2']);ux=cvpar(ns['ux_xy']);ch=cvpar(ns['chi_x2y'])
omega=(-13440*h*uy-20160*h*ux+53760*s*ch+q*(134400*h*h+134400*h*s-107520*s*s)
       +967680*h**3*s-436800*h*h*g*s+322560*h*h*s*s-430080*h*g*s*s-967680*h*s**3-40320*h*s+3360*g*s)
# Avoid parameter denominators by comparing raw X0 with scaled canonical D.
px=scalar(sp.Rational(8,3))*h*s*NN*(NN-1)*(NN-2)*(NN-3)
cnum=-omega/4480-6*h*s*H*H+30*h*s*E+(NN-7)*h*s*beta
cp=scalar(sp.Rational(8,3))*NN*(NN-1)*(NN-2)*cnum
re=P({(-4,0,0):scalar(sp.Rational(1,2))},True)
AA=P({(-2,0,1):scalar(sp.Rational(1,2))},True)
CC=(-2*H)*(zz*r2*re)+P({(-3,0,2):ONE/(2*II)},True)
DD=zz*(36*h*(2*h+s)*px*(yy*yy*re)+cp*(r2*re))-6*H*px*(zz*zz*yy*re)+px*(zz*zz*zz*re)
rem=column-DD
coefC=2*II*rem.d.get((-3,0,2),ZERO)
rem-=coefC*CC
coefA=2*rem.d.get((-2,0,1),ZERO)
rem-=coefA*AA
print('CANONICAL RESIDUAL TERMS',len(rem.d),flush=True)
for key,val in rem.d.items(): print('RESIDUAL',key,str(val),flush=True)
assert rem.iszero(),'canonical X0 positive-branch identity failed'
def realcoefficient(c):
    # Formal conjugation fixes N and all background parameters.
    return all(co.as_expr().xreplace({sp.I:-sp.I})==co.as_expr() for co in c.values())
assert realcoefficient(coefA) and realcoefficient(coefC),'X0 gauge shifts not real'
print('X0 GAUGE SHIFTS REAL',flush=True)

# First/second generations at level N+1, with the same symbolic N.
rn=P({(0,0,0):scalar(sp.Rational(1,2))},True)
kseed=(zz*rn,[zz*dx(rn),zz*dy(rn),-rn])
kseed=pairadd(kseed,stream(P({(0,1,0):-(h+s)/2},True)))
kdir=symbol_complete(kseed,2)
check_branch(kdir,'K')
kcol=phi(kdir,-1).ztype()
pk=8*h*NN*(NN-1)*(NN-2)
kr=kcol-pk*CC
ka=2*kr.d.get((-2,0,1),ZERO)
kr-=ka*AA
assert kr.iszero(),'canonical K positive-branch identity failed'
assert realcoefficient(ka),'K gauge shift not real'
print('SYMBOLIC N K CANONICAL IDENTITY PASS',round(monotonic()-START,2),flush=True)
for name,seed,want in [
    ('G',(P({(1,0,0):ONE/(2*II)},True),[P(high=True)]*3),8*s*(NN+1)*NN*(NN-1)),
    ('SH',stream(P({(1,0,0):scalar(sp.Rational(1,2))},True)),8*(2*h+s)*(NN+1)*NN*(NN-1))]:
    completed=symbol_complete(seed,2)
    check_branch(completed,name)
    col=phi(completed,-1).ztype()
    assert (col-want*AA).iszero(),name+' harmonic column failed'
    print('SYMBOLIC N',name,'IDENTITY PASS',round(monotonic()-START,2),flush=True)

# Independent coordinate chart for the non-harmonic stream x^(N+1).
def convert_cart(poly):
    out={}
    for powers,co in poly.to_dict().items():
        key=tuple(map(int,powers[:3])); value=scalar(str(co))
        for par,e in zip(pg,powers[3:]):value*=par**int(e)
        out[key]=out.get(key,ZERO)+value
    return P(out)
BG=(convert_cart(ns['chi']),[convert_cart(p) for p in ns['u']])
def dx(p):return p.der(0)
def dy(p):return p.der(1)
def lap2(p):return dx(dx(p))+dy(dy(p))
def invlap(p):
    assert p.high
    out=P(high=True)
    for (a,b,c),v in p.d.items():
        assert c==0 and b>=0
        falling=1;rising=ONE
        for k in range(1,b+3):
            rising*=NN+a+k
            N_DEN_ROOTS.add(-a-k)
            if k>=2 and k%2==0:
                j=(k-2)//2
                if j:
                    falling*=(b-2*j+2)*(b-2*j+1)
                out+=P({(a+k,b-2*j,0):v*((-1)**j)*falling/rising},True)
    assert lap2(out).d==p.d
    return out
sbdir=symbol_complete(stream(P({(1,0,0):1},True)),2)
sbcol=phi(sbdir,-1).ztype()
sbwant=P({(-2,0,1):-g*(NN+1)*NN*(NN-1)},True)
assert (sbcol-sbwant).iszero(),'SB x-only column failed'
print('SYMBOLIC N SB IDENTITY PASS',round(monotonic()-START,2),flush=True)
print('SYMBOLIC DEGREE DENOMINATOR ROOTS',sorted(N_DEN_ROOTS),flush=True)
print('ALL SYMBOLIC N CANONICAL IDENTITIES PASS',round(monotonic()-START,2),flush=True)
