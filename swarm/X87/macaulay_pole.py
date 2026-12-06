"""Exact homogeneous Macaulay membership for the full-speed pole equations."""
import argparse
import gc
from collections import defaultdict
from hashlib import sha256
from itertools import combinations
from time import monotonic

from flint import fmpq_mpoly,fmpq_mpoly_ctx,Ordering,nmod_mat,fmpz_mat
from natural_scalars import rows as generic_rows
from pole_system import primitive
from real_pole_system import make
from slope_scalars import rows as exceptional_rows


def chart_rows(chart,depth):
    if chart in ("real","axis"):
        ps,_=make("nonzero",5)
        ctx=next(iter(ps.values())).context()
        g=dict(zip(ctx.names(),ctx.gens()))
        d,p,i,N=[g[s] for s in ("d","p","i","N")]
        ps["flux"]=15*N*(d+4*p)+d*(17*p-18*i)+36*i**2+540*i*p-270*p**2-16*p
        if chart=="axis":
            image=[ctx.constant(1) if s=="A" else g[s] for s in ctx.names()]
            ps={k:v.compose(*image) for k,v in ps.items()}
        return ps
    if chart in ("e0","e1"):
        return exceptional_rows(int(chart[1]),depth)
    if chart in ("e0open","e0closed"):
        from exceptional_core import reduced_zero
        return reduced_zero(chart=="e0closed",depth)
    if chart in ("e100","e101","e110","e111"):
        from exceptional_unit import chart_one
        return chart_one(depth,chart[-2]=="1",chart[-1]=="1")[0]
    if chart=="e1main":
        from exceptional_unit import open_unit_native
        return open_unit_native(depth)
    if chart in ("gfluxzero","gfluxopen"):
        from generic_projection import projected_forms
        return projected_forms(depth,chart=="gfluxzero")
    if chart=="complex":
        return generic_rows(depth)
    raise ValueError(chart)


def homogeneous(ps):
    old=next(iter(ps.values())).context()
    active=[j for j in range(len(old.names())) if any(p.degrees()[j]>0 for p in ps.values())]
    ctx=fmpq_mpoly_ctx.get([old.names()[j] for j in active]+["ht"],Ordering.degrevlex)
    out={}
    for k,p in ps.items():
        deg=p.total_degree()
        out[k]=ctx.from_dict({tuple(m[j] for j in active)+(deg-sum(m),):v for m,v in p.to_dict().items()})
    return ctx,out


def monomials(n,d):
    if d<0:return
    for cuts in combinations(range(d+n-1),n-1):
        markers=(-1,)+cuts+(d+n-1,)
        yield tuple(markers[i+1]-markers[i]-1 for i in range(n))


def pivots(mat):
    red,rank=mat.rref()
    out=[]
    j=0
    for k in range(rank):
        while j<red.ncols() and not red[k,j]:j+=1
        assert j<red.ncols()
        out.append(j)
        j+=1
    return out


def linear_check(ctx,ps,target,prime=65521,mod_only=False,selected=None):
    # Division by a fixed monic-up-to-a-rational generator is a Q-linear map.
    # Restricting the multiplier monomials to its quotient loses no solutions.
    names=ctx.names();n=len(names)
    base=min(ps,key=lambda k:(ps[k].total_degree(),len(ps[k])))
    divisor=ps[base]
    lead=tuple(divisor.monoms()[0]);degree=target.total_degree()
    zero=ctx.constant(0)
    labels=[];cols=[];support=set(target.monoms());factors=[]
    t0=monotonic()
    for key,p in ps.items():
        if key==base:continue
        for m in monomials(n,degree-p.total_degree()):
            if all(k>=l for k,l in zip(m,lead)):continue
            mon=ctx.from_dict({m:1})
            rem=divmod(mon*p,divisor)[1]
            if not rem:continue
            col=primitive(rem)
            fac=col.leading_coefficient()/rem.leading_coefficient()
            labels.append((key,m));cols.append(col);factors.append(fac)
            support.update(col.monoms())
    target_rem=divmod(target,divisor)[1]
    support.update(target_rem.monoms())
    rows=sorted(support);nrow,ncol=len(rows),len(cols)
    ri={m:j for j,m in enumerate(rows)}
    print("Macaulay degree",degree,"reducer",base,"matrix",nrow,"x",ncol,"build seconds",round(monotonic()-t0,1),flush=True)
    # A pivot list from one prime selects a square integer subsystem.
    if selected is None:
        mat=nmod_mat(ncol,nrow,prime)
        for j,col in enumerate(cols):
            for m,q in col.to_dict().items():mat[j,ri[m]]=int(q)%prime
        rows_p=pivots(mat)
        del mat;gc.collect()
        pos={rows[i]:s for s,i in enumerate(rows_p)}
        mat=nmod_mat(len(pos),ncol,prime)
        for j,col in enumerate(cols):
            for m,q in col.to_dict().items():
                if m in pos:mat[pos[m],j]=int(q)%prime
        cols_p=pivots(mat)
        del mat;gc.collect()
        assert len(rows_p)==len(cols_p)
    else:
        rows_p,cols_p=selected
        pos={rows[i]:s for s,i in enumerate(rows_p)}
    rank=len(cols_p)
    print("selected order",rank,"elapsed",round(monotonic()-t0,1),flush=True)
    if mod_only:return
    S=fmpz_mat(rank,rank);rhs=fmpz_mat(rank,1)
    for j,j0 in enumerate(cols_p):
        for m,q in cols[j0].to_dict().items():
            if m in pos:S[pos[m],j]=int(q)
    for m,q in target_rem.to_dict().items():
        assert q.q==1
        if m in pos:rhs[pos[m],0]=int(q)
    X=S.solve(rhs)
    print("exact solve seconds",round(monotonic()-t0,1),flush=True)
    cofs=defaultdict(dict)
    for j,j0 in enumerate(cols_p):
        x=X[j,0]*factors[j0]
        if x:
            key,m=labels[j0];cofs[key][m]=x
    mul={key:ctx.from_dict(entries) for key,entries in cofs.items()}
    residual=target-sum((p*mul[k] for k,p in ps.items() if k in mul),zero)
    mul[base],rem=divmod(residual,divisor)
    if rem:raise RuntimeError("selected subsystem failed exact residual verification")
    assert sum((ps[k]*v for k,v in mul.items()),zero)==target
    digest=sha256()
    for key,v in sorted(mul.items()):
        digest.update((key+"\n").encode("ascii"))
        for m,q in sorted(v.to_dict().items()):
            row=" ".join(str(n) for n in (*m,q.p,q.q))
            digest.update((row+"\n").encode("ascii"))
    print("multiplier terms",sum(len(v) for v in mul.values()),"largest coefficient bits",
          max(max(int(abs(c.p)).bit_length(),int(c.q).bit_length()) for v in mul.values() for c in v.coeffs()),flush=True)
    print("multiplier SHA-256",digest.hexdigest(),flush=True)
    print("RATIONAL_MACAULAY_PRODUCT",target,flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("chart",choices=["real","axis","e0","e1","e0open","e0closed",
                                   "e100","e101","e110","e111","e1main","gfluxzero","gfluxopen","complex"])
    a.add_argument("target",help="Polynomial in the homogeneous scalar coordinates, for example N^4*ht^6")
    a.add_argument("--depth",type=int,default=5);a.add_argument("--mod-only",action="store_true")
    o=a.parse_args();ctx,ps=homogeneous(chart_rows(o.chart,o.depth))
    target=fmpq_mpoly(o.target,ctx)
    assert len({sum(m) for m in target.monoms()})==1
    if any(p==1 for p in ps.values()):
        assert target==1
        print("RATIONAL_CONSTANT_ROW",next(k for k,p in ps.items() if p==1),1)
    else:
        linear_check(ctx,ps,target,mod_only=o.mod_only)
