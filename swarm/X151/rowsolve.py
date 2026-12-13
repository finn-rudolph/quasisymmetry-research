"""Exact sparse polynomial-jet decomposition at fixed total weight."""
from drop10 import *
from flint import fmpq
from collections import defaultdict
def accumulate(out,src,y):
    for i,u in src.items():
        if (v:=out.get(i,0)+y*u):out[i]=v
        else:out.pop(i,None)
def echelon(basis,col,rep):
    while col and (i:=max(col)) in basis:
        a,b=basis[i]
        y=-col[i]
        accumulate(col,a,y)
        accumulate(rep,b,y)
    if col:
        j=max(col)
        y=col[j]
        basis[j]=({i:v/y for i,v in col.items()},{i:v/y for i,v in rep.items()})
def coefs(r,p):
    out={}
    for m,v in p.to_dict().items():
        t=list(map(int,m))
        t[r.idx["nu"]]-=t[r.idx["ni"]]
        t[r.idx["ni"]]=0
        t[r.idx["k"]]-=t[r.idx["ki"]]
        t[r.idx["ki"]]=0
        out[tuple(t)]=v
    return out
def poly(r,a):
    tt={}
    for m,v in a.items():
        t=list(m)
        for j,k in (("nu","ni"),("k","ki")):
            if t[r.idx[j]]<0:t[r.idx[j]],t[r.idx[k]]=0,-t[r.idx[j]]
        tt[tuple(t)]=v
    return r.ctx.from_dict(tt)
def solve(r,p,gen,pows=(2,),lim=-1,strict=0,verbose=1):
    f=coefs(r,p)
    cand={}
    cols=[]
    index={}
    L=len(r.names)
    K=r.idx["k"]
    X=r.idx["x"]
    N=r.idx["nu"]
    h=r.idx["b20"]
    for name,g in gen.items():
        if not g:continue
        t=coefs(r,g)
        tests=[(m,[(i,v) for i,v in enumerate(m) if v>0 and i>=X]) for m in t]
        hits=defaultdict(int)
        for u in f:
            for m,key in tests:
                if u[K]-m[K] not in pows or any(u[i]<v for i,v in key):continue
                q=tuple(x-y for x,y in zip(u,m))
                if lim>=0 and sum(q[h:])>lim:continue
                hits[q]+=1
        for q,a in hits.items():
            if a<strict:continue
            val=(name,q)
            cols.append((sum(q[h:]),-a,abs(q[N]),val,t))
    if verbose:print("candidates",len(cols),len(f),"monomials",flush=True)
    def idx(m):
        if m not in index:index[m]=len(index)+1
        return index[m]
    base={};iq=[]
    for _,count,U,key,t in sorted(cols):
        nm,q=key
        place=len(iq)+1
        iq.append((nm,q))
        col={idx(tuple(x+y for x,y in zip(m,q))):v for m,v in t.items()}
        rep={place:fmpq(1)}
        echelon(base,col,rep)
    col={idx(m):v for m,v in f.items()}
    rep={}
    while col and (i:=max(col)) in base:
        a,b=base[i]
        y=col[i]
        accumulate(col,a,-y)
        accumulate(rep,b,y)
    if verbose:print("rank",len(base),"rows",len(index),"remain",len(col),flush=True)
    if col:
        inv=dict(zip(index.values(),index))
        return {},poly(r,{inv[i]:v for i,v in col.items()})
    roles=defaultdict(dict)
    for k,c in rep.items():
        name,mon=iq[k-1]
        roles[name][mon]=c
    result={a:poly(r,c) for a,c in roles.items()}
    if verbose:
        for j,s in result.items():print(j,s if len(s)<=1500 else str(s)[:240]+'...',flush=True)
    assert r.red(sum(s*gen[j] for j,s in result.items()))==p
    return result,r.zero
def generators(r,F,degree=6):
    jets={}
    for name,f in F.items():
        if name not in ("Q","C","M"):continue
        j=name
        for i in range(degree+1):
            jets[j]=f
            if i<degree:f=r.D(f)
            j+="1"
    return jets
def filtered(r,jets,names,wt=1):
    out={}
    for j,f in jets.items():
        if j[0] in names:out[j]=next(iter(group(r,f,**WT(wt)).values()))
    return out
def apply(r,y,gens,choices):
    assert choices
    return r.red(y-sum(u*gens[j] for j,u in choices.items()))
def test(dmin=10,lim=0):
    r,F,f=read_10()
    jets=generators(r,F,4)
    for d in range(10,dmin-1,-1):
        g=filtered(r,jets,"QC")
        u,h=solve(r,cut(r,f,d),g,(2,4),lim)
        if h:
            print("missing",len(h),str(h)[:300],flush=True)
            break
        f=apply(r,f,jets,u)
        assert max(group(r,f,**WT()))<d
    return f
if __name__=='__main__':test(*map(int,sys.argv[1:]))
