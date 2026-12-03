"""Separate residual components and test their small exact minors by module/ideal reduction."""
from itertools import combinations
from solovev_plane import a,ctx,clean,determinant
from flint import nmod_mat

def split(mat):
    R=list(range(len(mat)))
    blocks=[]
    while R:
        rs,cs={R.pop()},set()
        while True:
            cs.update(j for i in rs for j,v in enumerate(mat[i]) if v)
            plus=[i for i in R if any(mat[i][j] for j in cs)]
            if not plus:break
            rs.update(plus)
            R=[i for i in R if i not in rs]
        blocks.append([[mat[i][j] for j in sorted(cs)] for i in sorted(rs)])
    return blocks

def numeric_rank(mat):
    p=10007
    def res(q):
        x=q(1,2)
        return int(x.p)*pow(int(x.q),-1,p)%p
    return nmod_mat([[res(v) for v in r] for r in mat],p).rank()

def all_minors(M,r):
    out=set()
    for ri in combinations(range(len(M)),r):
        for ci in combinations(range(len(M[0])),r):
            f=clean(determinant([[M[i][j] for j in ci] for i in ri]))
            if f:out.add(str(f))
    return [type(a)(f,ctx) for f in sorted(out)]

def shape_coords(f):
    """c=a*s, factor a powers, replace a^2 by A. Returns polynomial in (A,s)."""
    out={}
    ex=[i+j for (i,j),v in f.terms()]
    low=min(ex)
    assert all((k-low)%2==0 for k in ex), 'biparity'
    for (i,j),v in f.terms():
        out[((i+j-low)//2,j)]=v
    return ctx.from_dict(out)

