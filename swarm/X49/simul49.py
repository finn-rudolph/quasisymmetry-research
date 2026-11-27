# Last updated 2026-11-27 14:38 by X49
"""Simultaneous level-four pole bounds from an exact divided block."""
from qslib import singular, msolve
from raw49 import P,j48,load_raw
from scaled49 import load_partial
from partial49 import strip_par_content


def rebuild(C,G,raw,P5):
    names=list(G)
    h,s=G["h"],G["s"]
    kk=["k4v0","k4v1"]
    R2,R9=[raw[i].subs(dict.fromkeys(kk,0)) for i in (2,9)]
    U=(-48*R2-16*R9)/64
    V=(-20*R2-8*R9)/64
    for i,a,b,n in ((2,8,-16,R2),(9,-20,48,R9)):
        assert raw[i]==a*s*(G[kk[0]]-G[kk[1]])+b*h*G[kk[1]]+n
    # Joint substitution with common denominator hs.
    a,b,c=h*U+s*V,s*V,h*s
    idx=[names.index(n) for n in kk]
    ps={names.index(n) for n in ("h","s","g1")}
    rows=[]
    for f in P5:
        d=max(m[idx[0]]+m[idx[1]] for m in f.monoms())
        groups={}
        for m,t in f.terms():
            u,v=m[idx[0]],m[idx[1]]
            e=list(m)
            for i in idx:e[i]=0
            groups.setdefault((u,v),{})[tuple(e)]=t
        f=sum((C.from_dict(t)*a**i*b**j*c**(d-i-j) for (i,j),t in groups.items()),C.constant(0))
        if f:
            rows.append(strip_par_content(f,C,ps)[0])
    rows=j48.dedupe(rows)
    opts=[(len(f),f,g) for f in rows if f.degrees()[names.index("k4v2")]==1
          and len((g:=f.derivative("k4v2")))==1 and j48.par_only(g,ps)]
    _,f,pivot=min(opts,key=lambda t:t[0])
    c=pivot.leading_coefficient()
    assert int(c.p)%P and int(c.q)%P
    print("divided k4v2 pivot",pivot,"numerator terms",len(f)-1,flush=True)
    num=(pivot*G["k4v2"]-f)/c
    return U,V,num,pivot/c


def checks(C,G,raw,P4,U,V,W,den):
    rows=[f.subs({"h":0,"s":0}) for f in P4]
    p=[f.subs({"h":0,"s":0}) for f in (U,V,W)]
    vars_=["k3v0","k3v1","k3v3","k4v4","g1","ig","iv"]
    print("residual numerator term counts",list(map(len,p)),flush=True)
    pos=[list(G).index(n) for n in ("h","s")]
    supp={(m[pos[0]],m[pos[1]]) for m in W.monoms()}
    front=sorted(m for m in supp if not any(k!=m and k[0]<=m[0] and k[1]<=m[1] for k in supp))
    print("exact Pareto minimal h,s exponents in divided numerator",front,flush=True)
    code=[singular.ring(P,vars_),singular.ideal(rows,char=P),
        "ideal J=I,ig*g1-1;ideal B=std(J);"]
    for i,q in enumerate(p):
        code+=[singular.ideal([q],char=P,name=f"H{i}"),
               f"ideal Z{i}=std(J,iv*H{i}[1]-1);",
               singular.emit(f"unit{i}",f"dim(Z{i})")]
    ans=singular.run("\n".join(code),cores="4-7",timeout=35,max_rss_gb=2.5)
    print("maximal amplitude charts",ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok:
        raise SystemExit(3)


if __name__=="__main__":
    C,G,F=load_raw()
    U,V,D,den=rebuild(C,G,F,load_partial(C,G,5))
    checks(C,G,F,load_partial(C,G,4),U,V,D,den)
