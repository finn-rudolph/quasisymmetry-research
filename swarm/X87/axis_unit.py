"""Check a rational Bezout product for the scalar equations on an axis chart."""
from flint import fmpq_mpoly_ctx
from qslib.singular import ring,ideal,emit,run


def verify(r,rows,tag,timeout=60):
    pars=[s for s in r.names if s!="ni" and any(p.degrees()[r.idx[s]]>0 for p in rows.values())]
    if "nu" not in pars:pars.append("nu")
    names=["sat"]+pars
    C=fmpq_mpoly_ctx.get(names)
    polys=[]
    for p in rows.values():
        source=p.to_dict()
        low=min(m[r.idx["nu"]]-m[r.idx["ni"]] for m in source)
        data={}
        for mon,c in source.items():
            e=(0,)+tuple(int(mon[r.idx[s]] if s!="nu" else mon[r.idx["nu"]]-mon[r.idx["ni"]]-low) for s in pars)
            data[e]=data.get(e,0)+c
        if q:=C.from_dict(data):
            polys.append(q)
    g=dict(zip(names,C.gens()))
    polys.append(g["sat"]*g["nu"]-1)
    pre=ring(0,names)+ideal(polys,names)+"\noption(redSB);ideal G=std(I);\n"
    code=pre+emit("unit","size(G)==1 && G[1]==1")+'\nif(size(G)==1 && G[1]==1){matrix T=lift(I,ideal(1));matrix Z=matrix(I)*T;\n'+emit("product","Z[1,1]")+'\n}\n'
    result=run(code,timeout=timeout,max_rss_gb=3.5)
    if not result.ok:raise RuntimeError(result.summary())
    print(tag,"variables",pars,"generators",len(polys),"unit",result.value("unit"),flush=True)
    if result.value("unit")!="1":return False
    assert result.value("product")=="1"
    print(tag,"rational Bezout product = 1",flush=True)
    return True
