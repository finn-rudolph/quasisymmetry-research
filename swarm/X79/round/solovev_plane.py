"""Bivariate exact axis rank for arbitrary (a,c) in the Solovev family; I=R0=1.

The first reduction permits only pivots and row normalizations invertible on
the complex locus a*c*(c-4a)!=0. Its residual size informs final minors.
"""
import sys
import argparse
import random
from collections import Counter
from pathlib import Path
from time import monotonic
from itertools import permutations
from flint import fmpq_mpoly_ctx, fmpq_mpoly, fmpq, nmod_mat
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'solovev'))
import pencil

ctx=fmpq_mpoly_ctx.get(['a','c'])
a,c=ctx.gens()
D=c-4*a
zero=ctx.constant(0)
def cast(q=0):
    return q if isinstance(q,fmpq_mpoly) else ctx.constant(q)
pencil.QP=cast

def data(Rc=1,Zc=0):
    p=pencil.poly
    mul,add,scale=pencil.times,pencil.plus,pencil.scale
    R=p({(0,0):Rc,(1,0):1})
    Z=p({(0,0):Zc,(0,1):1})
    R2,Z2=mul(R,R),mul(Z,Z)
    q=mul(R,add(scale(add(R2,p({(0,0):-1})),4*a),scale(Z2,2*c)))
    r=scale(mul(R2,Z),2*c)
    return R,r,q,p({(0,0):1})

def clean(q):
    if not q:
        return zero
    q=q//q.term_content()
    while len(q)>1:
        u,v=divmod(q,D)
        if v:
            break
        q=u
    return q/q.leading_coefficient()

def clean_row(row):
    if not row:
        return
    vals=list(row.values())
    smallest=min(vals,key=len)
    if smallest.is_constant():
        return
    g=smallest
    for v in vals:
        if g.is_constant():return
        g=g.gcd(v)
    if g.is_constant():return
    g=g//clean(g)
    if not g.is_constant():
        for j in row:
            row[j]=row[j]//g

def sparse(rows,target):
    start=monotonic()
    rows={i:dict(row) for i,row in enumerate(rows) if row}
    for row in rows.values():clean_row(row)
    count=0
    while rows and count<target:
        hits=Counter(j for row in rows.values() for j in row)
        best=None
        for i,row in rows.items():
            for j,p in row.items():
                score=(p.total_degree(),(len(row)-1)*(hits[j]-1),len(row)+hits[j])
                if best is not None and score >= best[0]:continue
                if not (len(p)==1 or clean(p).is_constant()):continue
                best=score,i,j
        if best is None:break
        _,i,j=best
        row=rows.pop(i)
        pivot=row.pop(j)
        const=pivot.is_constant()
        if const:row={h:v/pivot.leading_coefficient() for h,v in row.items()}
        for k,other in list(rows.items()):
            if j not in other:continue
            val=other.pop(j)
            if not const:
                other={h:v*pivot for h,v in other.items()}
                rows[k]=other
            for h,v in row.items():
                w=other.get(h,zero)-val*v
                if w:other[h]=w
                else:other.pop(h,None)
            clean_row(other)
            if not other:del rows[k]
        count+=1
        if count%100==0 or count>=465:
            print('pivots',count,'rows',len(rows),'entries',sum(map(len,rows.values())),'time',round(monotonic()-start,2),flush=True)
    cols=sorted(set().union(*(r.keys() for r in rows.values())))
    mat=[[r.get(j,zero) for j in cols] for r in rows.values()]
    return count,mat

def determinant(mat):
    """Bareiss determinant on a square polynomial matrix."""
    mat=[list(row) for row in mat]
    n=len(mat)
    if not n:return cast(1)
    last=cast(1)
    sign=1
    for k in range(n-1):
        i=next((i for i in range(k,n) if mat[i][k]),None)
        if i is None:return zero
        if i!=k:
            mat[k],mat[i]=mat[i],mat[k];sign=-sign
        p=mat[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                mat[i][j]=(p*mat[i][j]-mat[i][k]*mat[k][j])//last
        last=p
    return sign*mat[-1][-1]

def minor_sample(mat,k,rng):
    p=10007
    av,cv=int(rng.randrange(1,p)),int(rng.randrange(1,p))
    rr,cc=list(range(len(mat))),list(range(len(mat[0])))
    rng.shuffle(rr);rng.shuffle(cc)
    def residue(q):
        w=q(av,cv)
        return int(w.p)*pow(int(w.q),-1,p)%p
    sample=[[residue(mat[i][j]) for j in cc] for i in rr]
    def pivots(A):
        rref,rank=nmod_mat(A,p).rref()
        return [next(j for j in range(rref.ncols()) if rref[i,j]) for i in range(rank)]
    ci=pivots(sample)
    if len(ci)<k:return zero
    assert len(ci)==k
    ri=pivots([[row[j] for row in sample] for j in ci])
    M=[[mat[rr[i]][cc[j]] for j in ci] for i in ri]
    return clean(determinant(M))

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--samples',type=int,default=6)
    ap.add_argument('--rc',default='1')
    ap.add_argument('--zc',default='0')
    ap.add_argument('--basis',action='store_true')
    opts=ap.parse_args()
    rows,cols=pencil.matrix(data(fmpq(opts.rc),fmpq(opts.zc)))
    target=cols-23
    done,mat=sparse(rows,target)
    need=target-done
    print('residual',len(mat),len(mat[0]) if mat else 0,'target',need,flush=True)
    if need==0:print('PASS');sys.exit(0)
    rng=random.Random(271828)
    gens=[]
    for t in range(opts.samples):
        f=minor_sample(mat,need,rng)
        if not f or f in gens:continue
        gens.append(f)
        print('minor',t,'terms',len(f),'degree',f.degrees(),
              'factors',[(len(g),g.degrees(),e) for g,e in f.factor()[1]],flush=True)
    if opts.basis:
        from qslib import singular as S
        text=S.ring(0,['a','c','u'])+S.ideal(gens)+'I=I,u*a*c*(c-4*a)-1;'+'ideal G=std(I);\n'+S.emit('basis','G')
        run=S.run(text,timeout=600,max_rss_gb=2)
        print('singular',run.summary(),flush=True)
        if not run.ok:
            print(run.error_lines,run.fatal_lines);sys.exit(3)
        print(run.value('basis'),flush=True)
        if run.value('basis')=='1':print('PASS');sys.exit(0)
    print('Explicit minors have not certified the full parameter locus.',flush=True)
    sys.exit(3)
