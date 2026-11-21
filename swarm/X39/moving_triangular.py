# Last updated 2026-11-21 15:03 by X39 (Codex)
"""Exact Q(a) moving-image computation by successive symbol completions.
Run only via swarm/sw run X39. Uses same exact low4-jet family as moving_exact.
"""
from pathlib import Path
exec(compile(Path('swarm/X39/moving_exact.py').read_text().split('levels=list(range(L-3,L));')[0],
             'moving_exact prelude','exec'))
from math import comb
def dnull(M):
    R,piv=M.rref(method='CD');rr=R.to_list();n=M.shape[1];free=[j for j in range(n) if j not in piv]
    cols=[]
    for f in free:
        c={f:conv(1)}
        for i,p in enumerate(piv):
            if rr[i][f]:c[p]=-rr[i][f]
        cols.append(c)
    return dm(cols,list(range(n)))
def kernel(n):
    f=E.harmonic(n,True)
    G=(f,[E.scale(a,E.mul(Z,E.d(E.d(f,0),1))),E.scale(a,E.mul(Z,E.d(E.d(f,1),1))),E.scale(-a,E.d(f,1))])
    tilted={}
    for j in range(1,n+1,2):
        c=conv(comb(n,j)*(-1)**(j//2))/(1+a*a)**((j-1)//2)
        for k in range(j+1):
            m=(n-j,j-k,k);tilted[m]=tilted.get(m,conv(0))+c*comb(j,k)*(-a)**k
    K=E.times(1/(a*n),E.plus(G,E.times(-1,(tilted,[{},{},{}]))))
    return [G,K]+[E.stream(E.mono((n-j,j,0))) for j in range(0,n+1,2)]
constant=(Z,[{},E.scale(a,one),one])
dirs=kernel(L-3)
assert all(not E.rows(E.linear(constant,v),[L-3]) for v in dirs)
for level in [L-2,L-1]:
    unks=E.unknowns([level]);units=[E.unit(u) for u in unks]
    scols=[E.rows(E.linear(constant,v),[level]) for v in units]
    rhs=[E.rows(E.linear(bg,v),[level]) for v in dirs]
    keys=sorted(set().union(*(set(c) for c in scols+rhs)))
    Sigma=dm(scols,keys);RHS=dm(rhs,keys)
    _,pc=Sigma.rref(method='CD');SP=Sigma.extract(list(range(len(keys))),list(pc))
    _,pr=SP.transpose().rref(method='CD')
    inv=SP.extract(list(pr),list(range(len(pc)))).inv()
    xx=-(inv*RHS.extract(list(pr),list(range(len(dirs)))))
    residue=RHS+SP*xx;H=dnull(residue);hh=H.to_list();xx=xx.to_list()
    completed=[]
    for j,v in enumerate(dirs):
        coeff=[conv(0)]*len(unks)
        for i,p in enumerate(pc):coeff[p]=xx[i][j]
        completed.append(E.plus(v,E.assemble(unks,coeff)))
    new=[]
    for j in range(H.shape[1]):
        out=zero
        for i,v in enumerate(completed):
            if hh[i][j]:out=E.plus(out,E.times(hh[i][j],v))
        assert not E.rows(E.linear(bg,out),range(L-3,level+1))
        new.append(out)
    dirs=new+kernel(level)
    log('TRIANGULAR LEVEL',level,'old compatible',len(new),'total kernel',len(dirs))
assert all(not E.rows(E.linear(bg,v),range(L-3,L)) for v in dirs)
chi,u=bg;BB=E.grad(chi);FF=E.dot(BB,BB)
def phi(v):
    f,w=v
    raw=E.add(E.dot(w,E.grad(FF)),E.dot(u,E.grad(E.scale(2,E.dot(BB,E.grad(f))))))
    return {m:c for m,c in E.lap(raw).items() if sum(m)==L-4}
mon=[m for m in E.mons(L-4) if (m[1]+m[2])%2==1]
imagecols=[phi(v) for v in dirs];cols=[[conv(c.get(m,0)) for m in mon] for c in imagecols]
def val(f):
    if not f:return 100000
    return min(k[0] for k in f.numer.to_dict())-min(k[0] for k in f.denom.to_dict())
def at0(f):
    if not f:return fmpq(0)
    vv=val(f);assert vv>=0
    if vv:return fmpq(0)
    mn=min(k[0] for k in f.numer.to_dict());md=min(k[0] for k in f.denom.to_dict())
    return fmpq(str(f.numer.to_dict()[(mn,)]))/fmpq(str(f.denom.to_dict()[(md,)]))
basis=[];pivot_rows=[]
while cols:
    idx=min(range(len(cols)),key=lambda j:min(val(f) for f in cols[j]));nu=min(val(f) for f in cols[idx])
    if nu==100000:break
    col=[f/a**nu for f in cols.pop(idx)];row=next(i for i,f in enumerate(col) if at0(f))
    pivot=col[row];col=[f/pivot for f in col];basis.append(col);pivot_rows.append(row)
    cols=[[f-c[row]*p for f,p in zip(c,col)] for c in cols]
    assert all(not c[row] for c in cols)
    log('SATURATED IMAGE PIVOT',len(basis),'row',mon[row],'valuation',nu)
limit=Mat(len(mon),len(basis),[at0(c[i]) for i in range(len(mon)) for c in basis])
nonpivot=[i for i in range(len(mon)) if i not in pivot_rows]
frame=dm([{i:c for i,c in enumerate(col) if c} for col in basis],list(range(len(mon))))
U=frame.extract(pivot_rows,list(range(len(basis))))
chart=frame.extract(nonpivot,list(range(len(basis))))*U.inv()
assert (frame.extract(nonpivot,list(range(len(basis))))-chart*U).is_zero_matrix
hc=chart.to_list()
log('MOVING CHART pivot rows',pivot_rows,'complement rows',nonpivot)
log('MOVING CHART H(a)',repr(hc))
log('MOVING CHART H(0)',repr([[at0(c) for c in row] for row in hc]))
log('MOVING CHART dH(0)',repr([[at0(c.diff(a)) for c in row] for row in hc]))
bg0=({m:conv(Q(str(at0(c)))) for m,c in bg[0].items()},[{m:conv(Q(str(at0(c)))) for m,c in p.items()} for p in bg[1]])
levels=list(range(L-3,L));unks=E.unknowns(levels);units=[E.unit(unk) for unk in unks]
raw=[E.rows(E.linear(bg0,v),levels) for v in units];keys=sorted(set().union(*(set(c) for c in raw)))
B0=fmat(raw,keys);chi,u=bg0;BB=E.grad(chi);FF=E.dot(BB,BB)
P0=fmat([phi(v) for v in units],mon);I0=P0*nullq(B0)
joined=Mat(len(mon),I0.ncols()+limit.ncols(),[M[i,j] for i in range(len(mon)) for M in (I0,limit) for j in range(M.ncols())])
log('EXACT SPECIALIZATION','ker0',B0.ncols()-B0.rank(),'kerQa',len(dirs),
    'image0',I0.rank(),'limit',limit.rank(),'union',joined.rank())
log('MONOMIALS',repr(mon));log('LIMIT IMAGE',repr(limit.tolist()))
log('DONE')
