"""Boundary and univariate determinant certificates for the sparse Jordan Macaulay matrix."""
import argparse
from collections import defaultdict
from random import Random
from math import comb
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from flint import fmpq, fmpq_mat, nmod_mat, nmod_poly
from tilted_jordan import universal
ap=argparse.ArgumentParser()
ap.add_argument('variable',choices=['ell','t','g','line'])
ap.add_argument('--direction',default='2,3')
ap.add_argument('--witness',default='3,1,4')
ap.add_argument('--prime',type=int,default=40009)
ap.add_argument('--endpoint-high',action='store_true')
ap.add_argument('--benchmark',type=int,default=0)
ap.add_argument('--endpoint-shape',action='store_true')
ap.add_argument('--exact-grid',action='store_true')
ap.add_argument('--symbolic-tail',action='store_true')
ap.add_argument('--expect-gcd-power',type=int)
ap.add_argument('--exact-tail',action='store_true')
args=ap.parse_args()
p=args.prime
parameter_names=['ell','t','g']
idx=2 if args.variable=='line' else parameter_names.index(args.variable)
direction=list(map(int,args.direction.split(',')))
witness=list(map(int,args.witness.split(',')))
ctx,eqs=universal(9,0,lambda *v:None)
M=[];cols=set();sources=[]
for fi,(_,_,f) in enumerate(eqs):
    # Keep structural exponents even when their coefficients specialize to zero.
    poly=defaultdict(dict)
    for (ell,h,v,s,t,g),co in f.terms():
        powers=list(map(int,(ell,t,g)))
        vv=poly[tuple(map(int,(h,v,s)))]
        if args.variable=='line':
            i,j,k=powers
            for a0 in range(i+1):
                c0=comb(i,a0)*direction[0]**a0*witness[0]**(i-a0)
                for b0 in range(j+1):
                    b1=a0+b0+k
                    cf=co*c0*comb(j,b0)*direction[1]**b0*witness[1]**(j-b0)
                    vv[b1]=vv.get(b1,0)+cf
        else:
            j=powers.pop(idx)
            aa=witness[:];aa.pop(idx)
            coeff=co*aa[0]**powers[0]*aa[1]**powers[1]
            vv[j]=vv.get(j,0)+coeff
    degree=max(h+v+2*s for h,v,s in poly)
    for i in range(8-degree):
        for j in range(8-degree-i):
            for k in range((7-degree-i-j)//2+1):
                row={(h+i,v+j,s+k):vv for (h,v,s),vv in poly.items()}
                M.append(row);cols.update(row);sources.append((fi,i,j,k))
cols=sorted(cols);width=len(cols)
vals=[[row.get(cc,{}) for cc in cols] for row in M]
def red(c):
    c=fmpq(c)
    return int(c.p)*pow(int(c.q),-1,p)%p
powers=np.array([[[red(d.get(k,0)) for d in row] for row in vals]
                 for k in range(1+max(max(d) for row in vals for d in row if d))],dtype=np.int64)
def ev(x):
    a=np.zeros((len(vals),width),dtype=np.int64)
    for block in reversed(powers):a=(a*x+block)%p
    return a
def costs(minimize):
    return np.array([[(min(d) if minimize else -max(d)) if d else 100000 for d in row] for row in vals],dtype=np.int64)
def dual(cost,ii):
    wr=cost[ii,:]
    ri,cj=linear_sum_assignment(wr)
    assert list(ri)==list(range(width))
    assigned=wr[ri,cj]
    assert max(assigned)<100000
    b=np.zeros(width,dtype=np.int64)
    while True:
        a=assigned-b[cj]
        nxt=np.minimum(b,(wr-a[:,None]).min(axis=0))
        if np.array_equal(nxt,b):break
        b=nxt
    return int(sum(assigned)),a[:,None]+b[None,:]
def max_rows(cost,seed):
    rng=Random(seed)
    jitter=np.array([[rng.randrange(512) for _ in range(width)] for row in vals])
    ii,_=linear_sum_assignment(65536*cost+jitter)
    return list(map(int,ii))
def pivrows(x,seed):
    perm=list(range(len(vals)));Random(seed).shuffle(perm)
    reduced,r=nmod_mat(ev(x)[perm,:].T.tolist(),p).rref()
    assert r==width
    return sorted(perm[next(j for j in range(len(perm)) if reduced[i,j])] for i in range(r))
def interp(ys):
    pp=nmod_poly([],p)
    b=nmod_poly([1],p)
    for k in range(len(ys)):
        pp+=b*ys[0]
        ys=[(v-u)%p for u,v in zip(ys,ys[1:])]
        b=b*nmod_poly([-k,1],p)*pow(k+1,-1,p)
    return pp
cost=costs(False)
ii=max_rows(cost,0)
deg=-dual(cost,ii)[0]
# Every maximal minor has univariate degree at most deg over the full parameter ring.
rows=[ii]+[pivrows(witness[idx],k) for k in range(3)]
ords=[[] for _ in rows]
for x in range(deg+1):
    a=ev(x)
    for ri,ys in zip(rows,ords):
        ys.append(int(nmod_mat(a[ri,:].tolist(),p).det()))
polys=[interp(ys) for ys in ords]
def valuation(f):
    return next(i for i,v in enumerate(f) if v)
gg=next(f for f in polys if f)
for k,f in enumerate(polys):
    print('minor',k,'degree',f.degree(),'universal bound',-dual(cost,rows[k])[0],'valuation',valuation(f) if f else None,flush=True)
    gg=gg.gcd(f)
print('variable',args.variable,'global upper bound',deg,'modular gcd',gg,flush=True)
if args.expect_gcd_power is not None:
    assert gg==nmod_poly([0]*args.expect_gcd_power+[1],p)
    print('PASS: verified modular univariate gcd as part of the joint Hessian certificate.',flush=True)
    raise SystemExit(0)
if not any(f.degree()==-dual(cost,rr)[0] for f,rr in zip(polys,rows)):
    print('NO ANSWER: infinity guard unresolved.',flush=True);raise SystemExit(3)
if gg.degree()==0:
    print('PASS: characteristic-zero divisorial factors cannot depend on',args.variable,
          'with all three Hessian parameters free.',flush=True)
    raise SystemExit(0)
if gg.degree()!=valuation(gg):
    print('NO ANSWER: nonzero common roots of these minors remain.',flush=True);raise SystemExit(3)
k=gg.degree()
ordinal=next(i for i,f in enumerate(polys) if f and valuation(f)==k)
ii=rows[ordinal]
low,offset=dual(costs(True),ii)
print('lowest minor number',ordinal,'structural lower bound',low,'true modular valuation',k,flush=True)
if low==k:
    print('PASS: the normalized degree and lower endpoint both survive specialization.',flush=True)
    raise SystemExit(0)
if args.endpoint_shape:
    assert args.variable=='g' and k==low+1
    from endpoint_shape import endpoint
    if args.endpoint_high:
        ii=rows[0]
        _,highweights=dual(costs(False),ii)
        offset=-highweights
    reference=int(polys[0][deg] if args.endpoint_high else polys[ordinal][k])
    endpoint(eqs,sources,offset,ii,cols,p,args.exact_grid,args.endpoint_high,args.benchmark,reference)
    raise SystemExit(0)
if args.symbolic_tail:
    assert args.variable=='g' and k==low+1
    wr=costs(True)[ii,:]
    ri,cj=linear_sum_assignment(wr)
    tight=(wr==offset)[:,cj]
    count,groups=connected_components(csr_matrix(tight),directed=True,connection='strong')
    syms=[defaultdict(dict) for _ in eqs]
    for fi,(_,_,ff) in enumerate(eqs):
        for (ell,h,v,s,t,g),c in ff.terms():
            syms[fi][(int(h),int(v),int(s),int(g))][(int(ell),int(t))]=c
    proven=False
    for cc in range(count):
        ind=list(np.nonzero(groups==cc)[0])
        aa=[[vals[ii[i]][cj[j]].get(int(offset[i,cj[j]]),0) if tight[i,j] else 0 for j in ind] for i in ind]
        if nmod_mat([[red(c) for c in row] for row in aa],p).rank()==len(ind):continue
        arr=[]
        for i in ind:
            row=[]
            fi,i0,j0,k0=sources[ii[i]]
            for j in ind:
                h,v,s=cols[cj[j]]
                row.append(syms[fi].get((h-i0,v-j0,s-k0,int(offset[i,cj[j]])),{}) if tight[i,j] else {})
            arr.append(row)
        deg2=[]
        for t0 in (0,1):
            co=np.array([[-max(m[t0] for m in dd) if dd else 100000 for dd in row] for row in arr])
            ai,aj=linear_sum_assignment(co)
            deg2.append(-int(sum(co[ai,aj])))
        print('singular tight SCC size',len(ind),'axis-parameter degree bounds',deg2,flush=True)
        if (deg2[0]+1)*(deg2[1]+1)*len(ind)**2>10000000:continue
        for u0 in range(deg2[0]+1):
            for v0 in range(deg2[1]+1):
                evv=[[sum(c*u0**a0*v0**b0 for (a0,b0),c in dd.items()) for dd in row] for row in arr]
                if fmpq_mat(evv).det():break
            else:continue
            break
        else:
            proven=True
            print('PASS: this tight determinant vanishes identically in Q[ell,t].',flush=True)
            break
    if proven:
        print('PASS: apart from the factor g, no universal common Hessian divisor can depend on g.',flush=True)
        raise SystemExit(0)
    print('Unresolved symbolic tail.',flush=True)
if not args.exact_tail:
    print('Incomplete endpoint. Use --exact-tail for the fixed line.',flush=True);raise SystemExit(3)
def block(l):
    return [[vals[i][j].get(int(offset[i0,j])+l,0) for j in range(width)] for i0,i in enumerate(ii)]
blocks=[]
for m in range(1,k-low+1):
    blocks.append(block(m-1))
    mat=[[blocks[i//width-j//width][i%width][j%width] if i//width>=j//width else 0
          for j in range(m*width)] for i in range(m*width)]
    modrank=nmod_mat([[red(c) for c in row] for row in mat],p).rank()
    deficiency=m*width-modrank
    print('endpoint truncation',m,'modular nullity',deficiency,flush=True)
    if deficiency>=k-low:
        exactrank=fmpq_mat(mat).rank()
        print('exact rational nullity',m*width-exactrank,flush=True)
        assert m*width-exactrank>=k-low,'exact boundary torsion smaller than modular one'
        print('PASS: full rank on the stated characteristic-zero line at every nonzero',args.variable,flush=True)
        break
else:raise RuntimeError('failed to resolve lower boundary')
