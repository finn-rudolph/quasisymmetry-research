# Last updated 2026-11-27 14:39 by X49
"""First level-four v0 pole with all other level 3–5 coordinates integral."""
import argparse
from scaled49 import load_partial

from flint import fmpq_mpoly_ctx
from qslib import singular,msolve
from raw49 import P,load_raw
from lower49 import level,rowlevel


def chart(C,G,F,kind,project,link=False):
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
    if link:
        return strict,R,D,boundary,scale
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



def first_link(C,G,F,kind):
    from symbol49 import pivot_block
    rows,R,V,boundary,scale=chart(C,G,F,kind,6,link=True)
    tau=V["eta" if kind=="h" else "tau"]
    normal=["U","Z","k3v1","k4v1","k4v2","k4v4","k3v0"]
    floor={n:R.constant(0) for n in normal}|{"k3v0":-V["g1"]/12}
    vals=[floor.get(n,a) for n,a in V.items()]
    face=[f.subs(dict.fromkeys(boundary,0)) for f in rows]
    assert all(not f.compose(*vals) for f in face)
    J=[[f.derivative(n).compose(*vals) for n in normal] for f in face]
    live,_,pivots=pivot_block(J,normal,V)
    print("first normal rank on full face",len(pivots),"of",len(normal),"remaining",live,flush=True)
    if live:
        return
    root=floor|{"k3v0":-V["g1"]/12-scale["h"]**3/3}
    sub=[root[n]+tau*a if n in normal else a for n,a in V.items()]
    normalized=[f.compose(*sub)/tau for f in rows]
    residue=[f.subs(dict.fromkeys(boundary,0)) for f in normalized]
    ns=[n for n in V if n not in boundary]+["ig"]
    script=[singular.ring(P,ns),singular.ideal(residue,char=P),
            "ideal J=I,ig*g1-1; option(redSB); ideal B=std(J);",
            singular.emit("dimension","dim(B)"),singular.emit("length","vdim(B)"),
            singular.emit("size","size(B)"),singular.emit("basis","string(B)")]
    ans=singular.run("\n".join(script),timeout=50,max_rss_gb=2.5,cores="4-7")
    print("normalized next link",ans.summary(),
          {k:v[:1700] for k,v in ans.values.items()} if ans.ok else ans.reason,flush=True)
    if not ans.ok:
        raise SystemExit(3)
    high=["k5v1","k5v2","k5v4"]
    alln=normal+high
    at={n:R.constant(0) for n in alln+boundary}
    v=[at.get(n,a) for n,a in V.items()]
    rest=[(i,len(f.compose(*v))) for i,f in enumerate(normalized) if f.compose(*v)]
    alive,_,piv=pivot_block([[f.derivative(n).compose(*v) for n in alln]
                             for f in normalized],alln,V)
    print("normalized graph residual",rest,"rank",len(piv),"remaining",alive,flush=True)
    if kind=="tau":
        last_link(R,V,normalized,normal,high,boundary)
    else:
        probe_h_next(R,V,normalized,normal,high,boundary)
def control_terminal(R,V,H,boundary,normal):
    from qslib import msolve
    face_names=[n for n in V if n not in boundary]
    ix=[list(V).index(n) for n in face_names]
    ns=tuple(face_names+["ig","iv"])
    F=[{tuple(m[j] for j in ix)+(0,0):int(c.p)*pow(int(c.q),-1,P)%P
          for m,c in f.terms()} for f in H if f]
    e=tuple(int(n=="g1" or n=="ig") for n in ns)
    F.append({e:1,(0,)*len(ns):-1})
    hashes=[]
    for n in normal:
        e=tuple(int(s==n or s=="iv") for s in ns)
        fn=f"swarm/X49/scratch/k4_terminal_{len(boundary)}_{n}.ms"
        info=msolve.write_input(fn,F+[{e:1,(0,)*len(ns):-1}],P,ns,keep_unused=True)
        a=msolve.run_msolve(fn,mode="g2",linalg=2,threads=4,timeout=20,max_rss_gb=2.4)
        if not a.answer.ok or not a.answer.is_unit:
            print("terminal F4 control failed",n, a.summary(),flush=True)
            raise SystemExit(3)
        hashes.append(info.sha256[:12])
    print("terminal ten F4 controls UNIT",hashes,flush=True)


def last_link(R,V,F,normal,high,boundary):
    from symbol49 import pivot_block
    V0=list(V)
    bounded=normal+[n for n in high if n!="k5v1"]
    origin={n:R.constant(0) for n in bounded}|{"k4v2":5*V["g1"]*V["k5v1"]/24}
    face=[f.subs(dict.fromkeys(boundary,0)) for f in F]
    vals=[origin.get(n,a) for n,a in V.items()]
    assert all(not f.compose(*vals) for f in face)
    A=[[f.derivative(n).compose(*vals) for n in bounded] for f in face]
    remain,_,pv=pivot_block(A,bounded,V)
    print("second vertical rank along k5v1",len(pv),"remaining",remain,flush=True)
    if remain:
        return
    remnants=[f.compose(*vals) for f in F]
    common=tuple(min((m[j] for f in remnants for m in f.monoms()),default=0) if n in boundary else 0
                 for j,n in enumerate(V))
    if not any(common):
        print("needs two directions after fourth centre",flush=True)
        return
    tau=R.from_dict({common:1})
    print("last link divisor",tau,flush=True)
    sub=[origin[n]+tau*a if n in bounded else a for n,a in V.items()]
    G=[f.compose(*sub)/tau for f in F]
    H=[f.subs(dict.fromkeys(boundary,0)) for f in G]
    ns=[n for n in V if n not in boundary]+["ig"]
    cs=[singular.ring(P,ns),singular.ideal(H,char=P),
        "ideal J=I,ig*g1-1;option(redSB);ideal B=std(J);",
        singular.emit("dim","dim(B)"),singular.emit("basis","string(B)")]
    ans=singular.run("\n".join(cs),timeout=40,cores="4-7",max_rss_gb=2.5)
    print("third face",ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok:
        raise SystemExit(3)
    alln=bounded+["k5v1"]
    root={n:R.constant(0) for n in alln}
    vals=[root.get(n,a) for n,a in V.items()]
    print("third exact s=0 graph nonzero rows",sum(bool(f.compose(*vals)) for f in G),flush=True)
    J=[[f.derivative(n).compose(*vals) for n in alln] for f in H]
    left,rows,d=pivot_block(J,alln,V)
    print("third rank unit pivots",d,"unresolved",left,flush=True)
    if not left:
        control_terminal(R,V,H,boundary,alln)
    if len(left)==1:
        ns=[n for n in V if n not in alln+boundary]+["ig"]
        sc=[singular.ring(P,ns),singular.ideal([r[0] for r in rows if r[0]],char=P),
            "ideal T=I,ig*g1-1;option(redSB);ideal B=std(T);",singular.emit("basis","string(B)")]
        ans=singular.run("\n".join(sc),timeout=30,cores="4-7",max_rss_gb=2.5)
        print("third rank wall",ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
        if not ans.ok:
            raise SystemExit(3)

def probe_h_next(R,V,F,normal,high,boundary):
    fixed=normal+["k5v4"]
    root={n:R.constant(0) for n in fixed}
    pv=[root.get(n,a) for n,a in V.items()]
    face=[f.subs(dict.fromkeys(boundary,0)) for f in F]
    assert all(not p.compose(*pv) for p in face)
    from symbol49 import pivot_block
    live,_,piv=pivot_block([[p.derivative(n).compose(*pv) for n in fixed]
                            for p in face],fixed,V)
    ds=[f.compose(*pv) for f in F]
    ix=[list(V).index(n) for n in boundary]
    print("next h chart vertical rank",len(piv),"remaining",live,"horizontal support",
          sorted({tuple(m[i] for i in ix) for p in ds for m in p.monoms()})[:40],flush=True)
    if live:
        return
    tau=V["tau"]
    T=[f.compose(*(tau*a if n in fixed else a for n,a in V.items()))/tau for f in F]
    J=[f.subs(dict.fromkeys(boundary,0)) for f in T]
    ns=[n for n in V if n not in boundary]+["ig"]
    sc=[singular.ring(P,ns),singular.ideal(J,char=P),
        "ideal I0=I,ig*g1-1;option(redSB);ideal B=std(I0);",
        singular.emit("dim","dim(B)"),singular.emit("basis","string(B)")]
    ans=singular.run("\n".join(sc),timeout=35,cores="4-7",max_rss_gb=2.5)
    print("third h face",ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok:
        raise SystemExit(3)
    N=normal+high
    v=[R.constant(0) if n in N else a for n,a in V.items()]
    print("exact s=0 on third h chart",sum(bool(f.compose(*v)) for f in T),flush=True)
    M=[[f.derivative(n).compose(*v) for n in N] for f in J]
    L,_,u=pivot_block(M,N,V)
    print("third h normal rank",len(u),"remaining",L,flush=True)
    last_link(R,V,T,normal,high,boundary)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--project",type=int,choices=(5,6))
    p.add_argument("--link",action="store_true")
    p.add_argument("--h-link",action="store_true")
    a=p.parse_args()
    C,G,F=load_raw()
    if a.h_link:
        first_link(C,G,load_partial(C,G,6),"h")
    elif a.link:
        first_link(C,G,load_partial(C,G,6),"tau")
    else:
        if a.project:
            F=load_partial(C,G,a.project)
        for kind in ("tau","h"):
            chart(C,G,F,kind,a.project or 6)
