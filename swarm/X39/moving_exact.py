# Last updated 2026-11-21 14:54 by X39 (Codex)
"""Exact Q(a) image specialization test on a compatible four-jet curve.
swarm/sw run X39 swarm/X39/moving_exact.py [h g s [L]]
The curve is not a stage9 solution and is not physical line re-centring.
"""
from pathlib import Path
from fractions import Fraction as Q
from datetime import datetime
from sympy import QQ
from sympy.polys.matrices import DomainMatrix as DM
from flint import fmpq_mat as Mat, fmpq
import sys
ns={'__name__':'independent_definitions'}
src=Path('swarm/X39/independent_admissible.py').read_text()
exec(compile(src.split('constant=(Z,')[0], 'independent_definitions','exec'),ns)
E=type('Sparse',(),ns)
def log(*a):print(datetime.now().strftime('%Y-%m-%d %H:%M:%S'),*a,flush=True)
def fmat(cols,keys):return Mat(len(keys),len(cols),[fmpq(str(c.get(k,0))) for k in keys for c in cols])
def nullq(M):
    R,r=M.rref();n=M.ncols();piv=[next(j for j in range(n) if R[i,j]) for i in range(r)]
    free=[j for j in range(n) if j not in piv];out=Mat(n,len(free))
    for k,f in enumerate(free):
        out[f,k]=1
        for i,p in enumerate(piv):out[p,k]=-R[i,f]
    return out

h,g,s=map(Q,sys.argv[1:4] if len(sys.argv)>=4 else [2,3,5]);L=int(sys.argv[4]) if len(sys.argv)>4 else 9
X,Y,Z,one=E.X,E.Y,E.Z,E.ONE
constant=(Z,[{},{},one])
bg=(E.add(Z,E.scale(h,E.mul(X,Y)),E.mul(X,Z)),
    [E.add(E.scale(h-g/2,Y),Z),E.scale(2*s-h+g/2,X),E.add(one,E.scale(-1,X))])
for n in [3,4]:bg=E.solve(constant,bg,[n],nonlin=True,seed_free=True)
unks=E.unknowns([3,4]);raw=[E.rows(E.linear(bg,E.unit(u)),[3,4]) for u in unks]
keys=sorted(set().union(*(set(c) for c in raw)));R,r=fmat(raw,keys).rref()
piv=[next(j for j in range(len(unks)) if R[i,j]) for i in range(r)]

F=QQ.frac_field('a');a=F.gens[0]
def conv(x,y=1):
    def cv(v):
        if isinstance(v,Q):return F.convert(v.numerator)/F.convert(v.denominator)
        return F.convert(v)
    return cv(x)/cv(y)
ns['Q']=conv
def pairconv(p):return ({m:conv(c) for m,c in p[0].items()},[{m:conv(c) for m,c in u.items()} for u in p[1]])
bg=pairconv(bg);zero=pairconv(({},[{},{},{}]))
initial=E.plus(bg,({},[E.scale(a*h,Z),E.scale(a,one),E.scale(-a*h,X)]))
raw=[E.rows(E.linear(initial,E.unit(unks[j])),[3,4]) for j in piv]
rhs=E.rows(E.nonlinear(initial),[3,4]);keys=sorted(set(rhs).union(*(set(c) for c in raw)))
def dm(cols,keys):
    data={i:{j:conv(c[k]) for j,c in enumerate(cols) if k in c and c[k]} for i,k in enumerate(keys)}
    return DM({i:r for i,r in data.items() if r},(len(keys),len(cols)),F)
M=dm(raw+[{k:-v for k,v in rhs.items()}],keys)
RR,pp=M.rref(method='CD');rr=RR.to_list();assert list(pp)==list(range(len(piv)))
xs=[conv(0)]*len(unks)
for i,j in enumerate(piv):xs[j]=rr[i][-1]
bg=E.plus(initial,E.assemble(unks,xs))
assert not E.rows(E.nonlinear(bg),range(1,5))
log('RATIONAL BACKGROUND VERIFIED',h,g,s,'L',L,'through4')
log('LOW BACKGROUND',repr(bg))
levels=list(range(L-3,L));unks=E.unknowns(levels);units=[E.unit(u) for u in unks]
raw=[E.rows(E.linear(bg,v),levels) for v in units]
keys=sorted(set().union(*(set(c) for c in raw)));B=dm(raw,keys)
log('LOWER MATRIX',B.shape,'starting Q(a) RREF')
BR,bp=B.rref(method='CD');br=BR.to_list();free=[j for j in range(len(unks)) if j not in bp]
kcols=[]
for f in free:
    c={f:conv(1)}
    for i,p in enumerate(bp):
        if br[i][f]:c[p]=-br[i][f]
    kcols.append(c)
K=dm(kcols,list(range(len(unks))));assert (B*K).is_zero_matrix
log('EXACT KERNEL',len(free),'rankB',len(bp))
chi,u=bg;BB=E.grad(chi);FF=E.dot(BB,BB)
def phi(v):
    f,w=v
    raw=E.add(E.dot(w,E.grad(FF)),E.dot(u,E.grad(E.scale(2,E.dot(BB,E.grad(f))))))
    return {m:c for m,c in E.lap(raw).items() if sum(m)==L-4}
mon=[m for m in E.mons(L-4) if (m[1]+m[2])%2==1]
P=dm([phi(v) for v in units],mon);A=P*K;aa=A.to_list()
cols=[[aa[i][j] for i in range(len(mon))] for j in range(len(free))]
def val(f):
    if not f:return 100000
    return min(k[0] for k in f.numer.to_dict())-min(k[0] for k in f.denom.to_dict())
def at0(f):
    if not f:return fmpq(0)
    vv=val(f);assert vv>=0
    if vv:return fmpq(0)
    mn=min(k[0] for k in f.numer.to_dict());md=min(k[0] for k in f.denom.to_dict())
    return fmpq(str(f.numer.to_dict()[(mn,)]))/fmpq(str(f.denom.to_dict()[(md,)]))
basis=[]
while cols:
    idx=min(range(len(cols)),key=lambda j:min(val(f) for f in cols[j]));nu=min(val(f) for f in cols[idx])
    if nu==100000:break
    col=[f/a**nu for f in cols.pop(idx)];row=next(i for i,f in enumerate(col) if at0(f))
    pivot=col[row];col=[f/pivot for f in col]
    basis.append(col)
    cols=[[f-c[row]*p for f,p in zip(c,col)] for c in cols]
    assert all(not c[row] for c in cols)
    log('SATURATED IMAGE PIVOT',len(basis),'row',mon[row],'valuation',nu)
limit=Mat(len(mon),len(basis),[at0(c[i]) for i in range(len(mon)) for c in basis])
b0=B.to_list();p0=P.to_list()
B0=Mat(B.shape[0],B.shape[1],[at0(f) for row in b0 for f in row])
P0=Mat(P.shape[0],P.shape[1],[at0(f) for row in p0 for f in row]);I0=P0*nullq(B0)
joined=Mat(len(mon),I0.ncols()+limit.ncols(),[M[i,j] for i in range(len(mon)) for M in (I0,limit) for j in range(M.ncols())])
log('EXACT SPECIALIZATION','ker0',B0.ncols()-B0.rank(),'kerQa',len(free),
    'image0',I0.rank(),'limit',limit.rank(),'union',joined.rank())
log('MONOMIALS',repr(mon));log('LIMIT IMAGE',repr(limit.tolist()))
log('DONE')
