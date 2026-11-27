# Last updated 2026-11-27 14:24 by X49
"""First level-four v0 pole with all other level 3–5 coordinates integral."""
import argparse
from scaled49 import load_partial

from flint import fmpq_mpoly_ctx
from qslib import singular,msolve
from raw49 import P,load_raw
from lower49 import level,rowlevel


def chart(C,G,F,kind,project):
    names=list(G)
    # t=1/k4v0. Branch t divides h and s, or h divides t and s=t*u.
    extra=("tau","eta","U","Z")
    active=tuple(n for n in names if 0<level(n)<project and n not in ("k4v0","k3v3"))+("g1",)+extra
    R=fmpq_mpoly_ctx.get(active)
    D=dict(zip(active,R.gens()))
    tau,eta,U,Z=(D[n] for n in extra)
    inv=R.constant(0)
    if kind=="tau":
        scale={"h":tau*eta,"s":tau*U,"k3v3":tau*Z,"k4v0":R.constant(1)}
        den=tau
        boundary=["tau"]
    else:
        scale={"h":eta,"s":eta*tau*U,"k3v3":eta*Z,"k4v0":R.constant(1)}
        den=eta*tau
        boundary=["tau","eta"]
    Avals=[scale.get(n,D.get(n,inv)) for n in names]
    rows=[]
    strict=[]
    for f in F:
        if rowlevel(names,f)>=project:
            continue
        deg=f.degrees()[names.index("k4v0")]
        if deg<0:
            continue
        fi=R.constant(0)
        for j,q in sorted(__import__("j48").split_var(f,names.index("k4v0"),C).items()):
            fi+=(q.compose(*Avals,ctx=R)*den**(deg-j))
        if fi:
            powers=tuple(e if n in boundary else 0 for n,e in zip(active,fi.term_content().monoms()[0]))
            fi=fi/R.from_dict({powers:1})
            strict.append(fi)
            fi=fi.subs(dict.fromkeys(boundary,0))
        if fi:
            rows.append(fi)
    ns=tuple(n for n in active if n not in boundary)+("ig",)
    sc=[singular.ring(P,ns),singular.ideal(rows,char=P),
        "ideal J=I,ig*g1-1;option(redSB);ideal B=std(J);",
        singular.emit("dimension","dim(B)"),singular.emit("length","vdim(B)"),
        singular.emit("size","size(B)"),singular.emit("basis","string(B)")]
    ans=singular.run("\n".join(sc),timeout=30,max_rss_gb=2.5,cores="4-7")
    print(kind,"rows",len(rows),ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok:
        raise SystemExit(3)
    if ans.values["dimension"]!="-1":
        from symbol49 import pivot_block
        hval=scale["h"]
        Gn={n:g for n,g in D.items()}
        normal=["U","Z"]+[n for n in active if n.startswith("k") and not n.endswith("v0")]
        floor={n:R.constant(0) for n in normal if n in D}|{"k3v0":-D["g1"]/12-hval**3/3}
        args=[floor.get(n,g) for n,g in D.items()]
        err=[f.compose(*args) for f in strict]
        print("exact s=0 strict graph nonzero rows",sum(bool(f) for f in err),flush=True)
        normals=normal+["k3v0"]
        J=[[f.derivative(n).compose(*args).subs(dict.fromkeys(boundary,0)) for n in normals] for f in strict]
        free,red,piv=pivot_block(J,normals,Gn)
        print("strict graph unit pivots",piv,"remaining",free,flush=True)
    if ans.values["dimension"]=="-1":
        ix=[active.index(n) for n in ns[:-1]]
        polys=[{tuple(m[j] for j in ix)+(0,):int(c.p)*pow(int(c.q),-1,P)%P
                for m,c in f.terms()} for f in rows]
        guard=[0]*len(ns)
        guard[ns.index("g1")]=guard[-1]=1
        polys.append({tuple(guard):1,(0,)*len(ns):-1})
        out=f"swarm/X49/scratch/k4pole_{kind}.ms"
        info=msolve.write_input(out,polys,P,ns,keep_unused=True)
        ans=msolve.run_msolve(out,mode="g2",linalg=2,threads=4,timeout=30,max_rss_gb=2.4)
        print("F4 control",info.sha256,ans.summary(),flush=True)
        if not ans.answer.ok or not ans.answer.is_unit:
            raise SystemExit(3)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--project",type=int,choices=(5,6))
    a=p.parse_args()
    C,G,F=load_raw()
    if a.project:
        F=load_partial(C,G,a.project)
    for kind in ("tau","h"):
        chart(C,G,F,kind,a.project or 6)
