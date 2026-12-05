"""Exact truncated pullback of an Euler-jet polynomial in a local t chart.

k=t^-e and ell=t^-b L(t), z=t^-c Z(t). X,L,Z are regular t-series.
The support is graded before substituting the jet series, so the maximal
pole degree is an absolute bound at every specialization.
"""
from collections import defaultdict
from functools import cache

from flint import fmpq


def prepare(src,p,r,e=1,b=1,c=0):
    jets=[s for s in src.names if s=="x0" or (s[:1] in ("l","z") and s[1:].isdigit())]
    scalars=[(src.idx[s],r.idx[s]) for s in src.names if s in r.idx and s not in jets]
    blocks=defaultdict(dict)
    for m,value in p.to_dict().items():
        pattern=tuple((s,int(m[src.idx[s]])) for s in jets if m[src.idx[s]])
        w=e*(m[src.idx["k"]]-m[src.idx["ki"]])+sum((b if s[0]=="l" else c if s[0]=="z" else 0)*power
                                                     for s,power in pattern)
        scalar=[0]*len(r.names)
        for i,j in scalars:
            scalar[j]=int(m[i])
        sc=tuple(scalar)
        block=blocks[w,pattern]
        block[sc]=block.get(sc,0)+value
    top=max(w for w,ref in blocks)
    return int(top),[(int(top-w),ref,r.ctx.from_dict(v)) for (w,ref),v in blocks.items()]


def pullback(r,block,axes,cut,e=1,b=1,c=0):
    top,terms=block
    t=r.g["t"]
    @cache
    def jet(n):
        if n=="x0":
            return axes[0]
        j=int(n[1:])
        base,offset=(axes[1],b) if n[0]=="l" else (axes[2],c)
        out=base
        for _ in range(j):
            out=r.red((offset*out-t*out.derivative(r.idx["t"]))*fmpq(1,e))
        return out
    @cache
    def power(n,i):
        if i==1:
            return jet(n)
        return r.mul(power(n,i-1),jet(n))
    @cache
    def product(pattern):
        if not pattern:
            return r.one
        return r.mul(product(pattern[:-1]),power(*pattern[-1]))
    out=r.zero
    for gap,pattern,scalar in terms:
        if gap<=cut:
            out+=r.red(t**gap*r.mul(product(pattern),scalar))
    r.blocks.clear()
    return r.red(out)
