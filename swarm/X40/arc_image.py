# Last updated 2026-11-21 20:28 by X40
"""Three-level fibre image along one verified full stage9 arc, mod 65521.
Constant-pivot elimination plus a small singular Schur block; formal a-series.
Python only via swarm/sw run X40. No affine source or contact-flow assertion.
"""
import sys
sys.dont_write_bytecode=True
import json
from pathlib import Path
from flint import nmod_mat as Mat
from arc_witness import S,E,P,ORDER,clip,unserial,log

def mat(rows):return Mat(rows,P)
def zeros(r,c):return Mat(r,c,[0]*(r*c),P)
def take(A,rows,cols):return Mat([[A[i,j] for j in cols] for i in rows],P)
def pivots(R,rank):return [next(j for j in range(R.ncols()) if R[i,j]) for i in range(rank)]
def null(A):
    R,r=A.rref();pc=pivots(R,r);free=[j for j in range(A.ncols()) if j not in pc]
    K=zeros(A.ncols(),len(free))
    for l,j in enumerate(free):
        K[j,l]=1
        for i,k in enumerate(pc):K[k,l]=-R[i,j]
    return K

def mm_series(A,B,N):
    out=[]
    for n in range(N+1):
        C=zeros(A[0].nrows(),B[0].ncols())
        for j in range(n+1):
            if j<len(A) and n-j<len(B):C=C+A[j]*B[n-j]
        out.append(C)
    return out

def list_series(A):
    return [[S([int(A[k][i,j]) for k in range(len(A))]) for j in range(A[0].ncols())] for i in range(A[0].nrows())]
def mats_series(A,N):
    return [Mat([[S(c).c[k] for c in row] for row in A],P) for k in range(N+1)]
def cut(c,N):return S(S(c).c[:N+1])
def sval(c,N):return next((i for i in range(N+1) if S(c).c[i]),N+1)
def join(*AA):return Mat([[A[i,j] for A in AA for j in range(A.ncols())] for i in range(AA[0].nrows())],P)

data=json.loads(Path('swarm/X40/work/arc_low4_witness.json').read_text())
assert data['order']==ORDER, ('reconvert witness after changing arc precision',data['order'],ORDER)
record=data['records'][int(sys.argv[1]) if len(sys.argv)>1 else 0]
bg=(unserial(record['chi']),[unserial(p) for p in record['u']])
levels=[7,8,9];unks=E.unknowns(levels);units=[E.unit(u) for u in unks]
log('START ACTUAL ARC IMAGE','top',record['top'],'unknowns',len(unks),'precision',ORDER)
raw=[E.rows(E.linear(bg,v),levels) for v in units]
keys=sorted(set().union(*(set(c) for c in raw)))
Bm=[Mat([[S(c.get(key,0)).c[k] for c in raw] for key in keys],P) for k in range(ORDER+1)]
chi,u=bg;B=E.grad(chi);F=E.dot(B,B)
mon=[m for m in E.mons(6) if (m[1]+m[2])%2==1]
def phi(v):
    f,w=v
    rr=E.add(E.dot(w,E.grad(F)),E.dot(u,E.grad(E.scale(2,E.dot(B,E.grad(f))))))
    return {m:S(c) for m,c in E.lap(rr).items() if sum(m)==6}
pr=[phi(v) for v in units]
Pm=[Mat([[S(c.get(m,0)).c[k] for c in pr] for m in mon],P) for k in range(ORDER+1)]
R,rank=Bm[0].rref();J=pivots(R,rank)
Rt,rankt=Bm[0].transpose().rref();rows=pivots(Rt,rankt)
free=[j for j in range(len(unks)) if j not in J]
assert len(free)==12
U=[take(A,rows,J) for A in Bm];C=[take(A,rows,free) for A in Bm]
inv=U[0].inv();H=[]
for n in range(ORDER+1):
    rhs=C[n]
    for j in range(1,n+1):rhs=rhs+U[j]*H[n-j]
    H.append(-(inv*rhs))
Kpre=[]
for n in range(ORDER+1):
    K=zeros(len(unks),len(free))
    for i,j in enumerate(J):
        for k in range(len(free)):K[j,k]=H[n][i,k]
    if n==0:
        for k,j in enumerate(free):K[j,k]=1
    Kpre.append(K)
Dm=mm_series(Bm,Kpre,ORDER)
assert Dm[0].rank()==0
D=list_series(Dm)
D=[row for row in D if any(row)]
V=[[S(int(i==j)) for j in range(len(free))] for i in range(len(free))]
N=ORDER;cost=0;dvals=[]
while D and D[0]:
    options=[(sval(c,N),i,j) for i,row in enumerate(D) for j,c in enumerate(row) if sval(c,N)<=N]
    if not options:break
    nu,i,j=min(options)
    if nu:
        D=[[cut(c.shift(-nu),N-nu) for c in row] for row in D]
        N-=nu;cost+=nu
    pivot=D[i][j];assert pivot.c[0]
    others=[k for k in range(len(D[0])) if k!=j]
    ratios=[cut(D[i][k]/pivot,N) for k in others]
    D=[[cut(row[k]-row[j]*r,N) for k,r in zip(others,ratios)] for ii,row in enumerate(D) if ii!=i]
    V=[[cut(row[k]-row[j]*r,N) for k,r in zip(others,ratios)] for row in V]
    dvals.append(cost)
    log('LOWER SCHUR PIVOT','valuation',cost,'remaining',len(V[0]),'known_order',N)
assert len(V[0])==10,('unexpected residual dimension',len(V[0]),N)
assert N>=2,('insufficient precision for output limit',N)
Vm=mats_series(V,N)
Km=mm_series(Kpre,Vm,N)
assert all(A.rank()==0 for A in mm_series(Bm,Km,N))
assert Km[0].rank()==10
Am=mm_series(Pm,Km,N)
Ibounded=Am[0]
Icross=Pm[0]*null(Bm[0])
log('BOUNDED INPUT','rank',Ibounded.rank(),'crossing',Icross.rank(),'lower valuations',dvals)
# Saturate OUTPUT with a precision attached to each column. Dividing by a
# consumes precision; eliminating with a vanishing coefficient restores it.
cols=[([S([int(A[i,j]) for A in Am]) for i in range(len(mon))],N) for j in range(Am[0].ncols())]
limit=[];ivals=[]
while cols:
    options=[(min(sval(f,prec) for f in col),j) for j,(col,prec) in enumerate(cols)]
    nu,j=min(options)
    col,prec=cols.pop(j)
    if nu>prec:
        continue
    col=[cut(f.shift(-nu),prec-nu) for f in col];prec-=nu
    row=next(i for i,f in enumerate(col) if f.c[0]);pivot=col[row]
    col=[cut(f/pivot,prec) for f in col]
    limit.append([f.c[0] for f in col]);ivals.append(nu)
    log('OUTPUT SATURATION PIVOT','row',mon[row],'valuation',nu,'known_order',prec)
    new=[]
    for old,oldprec in cols:
        coeff=old[row];cv=sval(coeff,oldprec)
        newprec=min(oldprec,prec+cv)
        new.append(([cut(f-coeff*b,newprec) for f,b in zip(old,col)],newprec))
    cols=new
Ilimit=Mat([[col[i] for col in limit] for i in range(len(mon))],P)
assert Ilimit.rank()==len(limit)==7
zero_cols=[]
for i,m in enumerate(mon):
    if m[2]<=1:
        zero_cols.append([int(j==i) for j in range(len(mon))])
c2=[0]*len(mon);c2[mon.index((3,1,2))]=1;c2[mon.index((1,3,2))]=-1
zero_cols.append(c2)
Izero=Mat([[col[i] for col in zero_cols] for i in range(len(mon))],P)
assert Izero.rank()==7
log('ACTUAL ARC LIMIT','bounded',Ibounded.rank(),'crossing',Icross.rank(),'limit',Ilimit.rank(),
    'cross+limit',join(Icross,Ilimit).rank(),'zero_strain+limit',join(Izero,Ilimit).rank(),
    'bounded+cross',join(Ibounded,Icross).rank(),'bounded+limit',join(Ibounded,Ilimit).rank())
log('MONOMIALS',mon)
log('LIMIT IMAGE',[[int(Ilimit[i,j]) for j in range(Ilimit.ncols())] for i in range(Ilimit.nrows())])
log('BOUNDED IMAGE',[[int(Ibounded[i,j]) for j in range(Ibounded.ncols())] for i in range(Ibounded.nrows())])
log('DONE ACTUAL ARC IMAGE')
