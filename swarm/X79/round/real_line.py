"""Univariate maximal-minor projection for round pure shear at real angular exponent."""
import argparse
from collections import defaultdict
from math import comb
from random import Random
import numpy as np
from scipy.optimize import linear_sum_assignment
from flint import nmod_mat,nmod_poly,fmpq_mat
from real_fibre import make,evalp

def pivots(mat):
    rr,r=mat.rref()
    return [next(j for j in range(rr.ncols()) if rr[i,j]) for i in range(r)]

def matchdual(cost,ii):
    m=cost[ii,:]
    ri,cj=linear_sum_assignment(m)
    vals=m[ri,cj]
    assert max(vals)<100000
    b=np.zeros(len(cj),dtype=np.int64)
    while True:
        a=vals-b[cj]
        nxt=np.minimum(b,(m-a[:,None]).min(axis=0))
        if np.array_equal(nxt,b):break
        b=nxt
    return int(sum(vals)),a[:,None]+b[None,:]

def rankvars(rows,cols,p):
    mask=[{c:evalp(f,2,4,p) for c,f in rr.items()} for rr in rows]
    a=nmod_mat([[r.get(c,0) for c in cols] for r in mask],p)
    cs=pivots(a);assert len(cs)==87
    return [cols[i] for i in cs]

def interpolate(ys,p):
    fs=nmod_poly([],p);b=nmod_poly([1],p)
    for k in range(len(ys)):
        fs+=ys[0]*b
        ys=[(v-u)%p for u,v in zip(ys,ys[1:])]
        b=b*nmod_poly([-k-1,1],p)*pow(k+1,-1,p)
    return fs

def main(a):
    p=a.prime
    shp,rows,allcols=make(9,8,(1,1,2));cols=rankvars(rows,allcols,p)
    size=len(cols);rng=Random(1979)
    def restrictions(poly):
        out=defaultdict(int)
        for (i,j),c in poly.terms():
            i=int(i);j=int(j)
            if a.kind=='g':
                # s=1+x, E=G/x. Both physical signs give x=lambda^2>0.
                for u in range(i+1):out[u-j]+=comb(i,u)*a.value**j*c
            elif a.kind=='E':
                for u in range(i+1):out[u]+=comb(i,u)*a.value**j*c
            else:
                out[j]+=a.value**i*c
        return {k:v for k,v in out.items() if v}
    prec={}
    for r in rows:
        for c,pp in r.items():
            if c in cols and id(pp) not in prec:prec[id(pp)]=restrictions(pp)
    v=[[prec[id(rr[c])] if c in rr else {} for c in cols] for rr in rows]
    extent=(min(min(q) for rr in v for q in rr if q),max(max(q) for rr in v for q in rr if q))
    def red(c):
        return int(c.p)*pow(int(c.q),-1,p)%p if c else 0
    blocks=np.array([[[red(q.get(k)) for q in rr] for rr in v] for k in range(extent[0],extent[1]+1)],dtype=np.int64)
    def emat(x):
        z=np.zeros((len(rows),size),dtype=np.int64)
        for bb in reversed(blocks):z=(z*x+bb)%p
        return z*pow(x,extent[0],p)%p
    cmn=np.array([[min(q) if q else 100000 for q in rr] for rr in v],dtype=np.int64)
    cmx=np.array([[-max(q) if q else 100000 for q in rr] for rr in v],dtype=np.int64)
    def rows_matching(cost):
        ri,ci=linear_sum_assignment(cost)
        return list(map(int,ri)),int(sum(cost[ri,ci]))
    basehi,minusH=rows_matching(cmx);baselo,L=rows_matching(cmn)
    H=-minusH
    print('line',a.kind,a.value,'entries bound',extent,'global Laurent interval',L,H,flush=True)
    indices=[basehi,baselo]
    base=emat(1)
    for seed in range(a.minors):
        order=list(range(len(rows)));rng.shuffle(order)
        pp=pivots(nmod_mat(base[order,:].T.tolist(),p))
        assert len(pp)==size
        indices.append(sorted(order[i] for i in pp))
    ys=[[] for _ in indices]
    for x in range(1,H-L+2):
        mat=emat(x)
        factor=pow(x,-L,p)
        for inds,oo in zip(indices,ys):oo.append(int(nmod_mat(mat[inds,:].tolist(),p).det())*factor%p)
    polys=[interpolate(vv,p) for vv in ys]
    gcd=next(f for f in polys if f)
    def ord0(f):return next(i for i,vv in enumerate(f) if vv)
    possible={False:[],True:[]}
    for i,(rs,f) in enumerate(zip(indices,polys)):
        if not f:continue
        gcd=gcd.gcd(f)
        for hi,co in [(False,cmn),(True,cmx)]:
            cost,offs=matchdual(co,rs)
            dd=-(f.degree()+L) if hi else ord0(f)+L
            possible[hi].append((dd-cost,i,cost,offs))
        print('minor',i,'support',ord0(f)+L,f.degree()+L,'endpoint gaps',possible[False][-1][0],possible[True][-1][0],flush=True)
    print('modular common factors',[(str(f),r) for f,r in gcd.factor()[1]],flush=True)
    if a.residue:
        # Any primitive common factor other than x must reduce to one of
        # these factors once both Laurent endpoint degrees are certified.
        full={}
        for rr in rows:
            for ff in rr.values():
                if id(ff) not in full:full[id(ff)]=restrictions(ff)
        shift=min(min(vv) for vv in full.values() if vv)
        base_full=nmod_mat([[evalp(rr[c],2,4,p) if c in rr else 0 for c in allcols] for rr in rows],p)
        null,nd=base_full.nullspace()
        ui=[i for i in range(len(allcols)) if any(null[i,j] for j in range(nd))]
        allgood=True
        for fact,mult in gcd.factor()[1]:
            if fact==nmod_poly([0,1],p):continue
            field_degree=fact.degree()
            zeros=[[0]*field_degree for _ in range(field_degree)]
            reps={}
            xp=nmod_poly([0,1],p)
            for ff,vv in full.items():
                pp=nmod_poly([red(vv.get(k)) for k in range(shift,max(vv,default=shift)+1)],p)%fact
                rep=[[0]*field_degree for _ in range(field_degree)]
                for j in range(field_degree):
                    for i,c in enumerate(pp):rep[i][j]=int(c)
                    pp=(pp*xp)%fact
                reps[ff]=rep
            mat=[]
            for row in rows:
                bl=[reps[id(row[c])] if c in row else zeros for c in allcols]
                for i in range(field_degree):mat.append([v for bb in bl for v in bb[i]])
            r=nmod_mat(mat,p).rank()
            keep=[i*field_degree+j for i in ui for j in range(field_degree)]
            cr=nmod_mat([[row[j] for j in keep] for row in mat],p).rank()
            print('residue field',str(fact),'full rank',r,'of',87*field_degree,'boundary rank',cr,'of',9*field_degree,flush=True)
            allgood &= r==87*field_degree
        if not allgood:print('Some residue factors reduce the maximal-rank bound.',flush=True)
    if not a.exact:return
    # Establish at each endpoint that some nonzero determinant has the
    # same endpoint over Q and F_p. All absolute orders are Laurent orders.
    for hi in (False,True):
        gap,i,cost,of=min(possible[hi],key=lambda x:x[0])
        if not gap:
            print('endpoint degree preserved by support bound',hi,flush=True);continue
        inds=indices[i];n=len(inds);ms=[]
        for d in range(1,min(gap+1,a.endpoint_max+1)):
            b=[[v[rr][j].get(int(of[k,j]+d-1)*(-1 if hi else 1),0) for j in range(n)] for k,rr in enumerate(inds)]
            ms.append(b)
            mt=[[ms[i0//n-j0//n][i0%n][j0%n] if i0//n>=j0//n else 0 for j0 in range(n*d)] for i0 in range(n*d)]
            mdef=n*d-nmod_mat([[red(x) for x in rr] for rr in mt],p).rank()
            print('endpoint',hi,'gap',gap,'truncation',d,'modular nullity',mdef,flush=True)
            if mdef>=gap:
                qdef=n*d-fmpq_mat(mt).rank()
                assert qdef>=gap
                print('exact rational nullity',qdef,flush=True);break
        else:
            print('NO ANSWER: endpoint truncation limit',flush=True);return
    if a.residue and allgood:
        print('PASS: every nonzero real angular exponent on the fixed line is excluded over Q.',flush=True)
    else:
        print('PASS: both fixed-line endpoint degrees lift to Q. Other modular factors require separate validation.',flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--kind',choices=['g','s','E'],default='g')
    ap.add_argument('--value',type=int,default=4);ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--minors',type=int,default=3);ap.add_argument('--exact',action='store_true')
    ap.add_argument('--residue',action='store_true')
    ap.add_argument('--endpoint-max',type=int,default=5)
    main(ap.parse_args())
