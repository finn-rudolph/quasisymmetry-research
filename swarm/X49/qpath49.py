# Last updated 2026-11-27 14:24 by X49
"""An exact level-three pole chart with bounded core x,z,w."""
from flint import fmpq_mpoly_ctx
from qslib import singular

from raw49 import load_raw,P
from scaled49 import load_partial


def qpole(C,G,F):
    # q=k3v0=1/tau and h=tau*r. Row 0 gives h*q integral whenever z is.
    names=("x","z","w","r","s","g1","tau")
    R=fmpq_mpoly_ctx.get(names)
    order=[list(G).index(n) for n in ("k3v1","k3v3","k4v4","h","s","g1","k3v0")]
    rows=[]
    for f in F:
        min_h=[]; d={}
        for m,c in f.terms():
            x,z,w,h,s,g,q=(m[i] for i in order)
            key=(x,z,w,h,s,g,h-q)
            d[key]=d.get(key,0)+c
        d={m:c for m,c in d.items() if c}
        if not d:
            continue
        sm=min(m[4] for m in d)
        tm=min(m[6] for m in d)
        row=R.from_dict({m[:4]+(0,m[5],0):c for m,c in d.items() if (m[4],m[6])==(sm,tm)})
        if row:
            rows.append(row)
    print("pole chart initial rows",len(rows),"length profile",sorted(map(len,rows)),flush=True)
    ns=("x","z","w","r","g1","ig","iv")
    sc=[singular.ring(P,ns,name="r0"),singular.ideal(rows,char=P),
        "ideal J=I,ig*g1-1;ideal B=std(J);",
        singular.emit("dim","dim(B)-int(dim(B)>=0)"),
        "ideal U=std(J,iv*r-1);",singular.emit("unit_r","dim(U)"),
        "ideal N=std(J,r);",singular.emit("zero_r","dim(N)-int(dim(N)>=0)"),
        singular.emit("shape","string(B)")]
    ans=singular.run("\n".join(sc),timeout=40,cores="4-7",max_rss_gb=2.5)
    print(ans.summary(),{k:v[:1000] for k,v in ans.values.items()} if ans.ok else ans.reason,flush=True)
    if not ans.ok:
        raise SystemExit(3)


if __name__=="__main__":
    C,G,_=load_raw()
    qpole(C,G,load_partial(C,G,4))
