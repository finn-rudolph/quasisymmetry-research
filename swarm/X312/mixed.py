"""Investigate whether the principal C43 reduction gives a uniform extra equation."""
from swarm.X250.section import rates, ctx
from pathlib import Path
from flint import fmpq_mpoly
import json
import traceback


def top(r, f, x):
    wt={f'{z}{i}':1+i for z in 'PT' for i in range(13)}
    wt[x]=1
    w=[wt.get(n,0) for n in r.names]
    g={i:{} for i in range(8)}
    positive,negative = ('k','ki') if x=='x' else ('k','L')
    counts={}
    for m,c in f.to_dict().items():
        h=sum(a*b for a,b in zip(w,m))
        k=m[r.idx[positive]]-m[r.idx[negative]]
        counts[h,k]=counts.get((h,k),0)+1
        assert k%2==0 and h+k<=7,(h,k,m)
        g[h][m]=c
    print("h,kpower",sorted(counts.items()))
    ctx=f.context()
    count=lambda p: [(n,v) for n,v in zip(r.names,p.degrees()) if v>0 and n not in wt]
    parts=[ctx.from_dict(g[j]) for j in [7,6]]
    for p in parts:
        print("N size",len(p),count(p))
        i=r.g['T9']
        assert p.degrees()[r.idx['T9']]<=0
        env={f"T{j}":i*r.g[f"P{j}"] for j in range(10)}
        h=p.compose(*[env.get(n,u) for n,u in r.g.items()])%(i*i+1)
        assert not h
    return parts[0]


def leading(r, f, key):
    x,p,y,a,b,s=ctx.gens()
    def D(z):
        return sum((q*z.derivative(i) for i,q in enumerate(rates)),ctx.constant(0))/2
    env={key:x}
    for l,z in [('P',p),('T',y)]:
        for i in range(6):
            env[l+str(i)]=z
            z=D(z)
    assert all(not e or n in env for e,n in zip(f.degrees(),r.names))
    z=f.compose(*[env.get(n,ctx.constant(0)) for n in r.names])
    h,t=divmod(z,p**2+y**2)
    assert not t
    g=fmpq_mpoly(json.loads(Path("swarm/X151/principal_rows.txt").read_text())["C43"],ctx)
    R=fmpq_mpoly(json.loads(Path("swarm/X151/principal_rows.txt").read_text())["Q3"],ctx)
    B=[g,D(R)]+[v*R for v in [x,p,y,a,b]]
    from flint import fmpq_mat
    data=[v.to_dict() for v in B+[h]]
    mons=set().union(*(set(d) for d in data))
    M=fmpq_mat([[d.get(m,0) for d in data] for m in mons])
    m,rank=M.rref()
    assert rank==7
    coeff=[m[j,7] for j in range(7)]
    assert h==sum((u*v for u,v in zip(coeff,B)),ctx.constant(0))
    print("principal",len(h),"span",list(map(str,coeff)))
    return h


def test():
    from swarm.X157.vrows import make, source
    from swarm.X161.rows import build
    base=make()
    r,_,F=base
    a=leading(r,top(r,F['N'],'x'),'x')
    r,F=source(base=base)
    b=leading(r,top(r,F['N'],'x'),'x')
    r,F=build()
    c=leading(r,top(r,F['N'],'X'),'X')
    print("equal",a==b==c)
    assert a==b==c
    print("END.")


if __name__=="__main__":
    try:test()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

