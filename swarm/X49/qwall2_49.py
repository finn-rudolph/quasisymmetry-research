# Last updated 2026-11-27 14:35 by X49
"""Second strict chart on the remaining bounded-core k3v0 pole cone."""
import sys
from collections import Counter
from flint import fmpq,fmpq_mpoly_ctx
from qslib import singular
from raw49 import P
sys.path.insert(0,"swarm/X47")
from edgeforms import build
from triple import dot,fan

_,C,rows=build(sys.argv[1])
R=fmpq_mpoly_ctx.get(("x","Z","w","S","g1","ig","B","iv"))
x,Z,w,S,g,ig,B,iv=R.gens()
h=Z*S*ig*(B-fmpq(48,25))
ss=h*(1+S)/3
vals=(x,Z+fmpq(1,8),w,h,ss,g)
raw=[f.compose(*vals,ctx=R) for f in rows]
for wall in (False,True):
    data=[]
    for f in raw:
        f=f.subs({"B":0}) if wall else f
        if not f:continue
        d={}
        for m,c in f.terms():
            # Contract g*ig=1 everywhere before taking the initial forms.
            mon=tuple(int(e) for e in m)
            a,b,k,S0,g0,i0,d0,_=mon
            ep=min(g0,i0)
            mon=(a,b,k,S0,g0-ep,i0-ep,d0,0)
            d[mon]=d.get(mon,0)+c
        parts={}
        for m,c in d.items():
            if c:parts.setdefault((m[1],m[3],m[6]),{})[m]=c
        if parts:data.append(parts)
    ds,regions=fan(data,(1,1,1))
    print("second wall",wall,"regions",len(regions),"cones",len(ds),flush=True)
    count=Counter()
    for wt,(dim,rays) in sorted(ds.items(),key=lambda t:(t[1][0],t[0])):
        if all(a<=b for a,b,c in rays):continue  # require v(Z)>v(S)
        F=[]
        for part in data:
            v=min(dot(key,wt) for key in part)
            r=R.from_dict({m:c for k,d in part.items() if dot(k,wt)==v for m,c in d.items()})
            exps=r.term_content().monoms()[0]
            r/=R.from_dict({tuple(int(e) if j not in (0,2) else 0 for j,e in enumerate(exps)):1})
            F.append(r)
        if any(f.is_constant() and int(f.leading_coefficient().p)%P for f in F):
            count[-1]+=1
            continue
        ns=tuple(n for n in R.names() if n!="B" or not wall)
        sc=[singular.ring(P,ns),singular.ideal(F,char=P),
            "ideal J=I,iv*Z*S"+("" if wall else "*B")+"-1,ig*g1-1;ideal B0=std(J);",
            singular.emit("dim","dim(B0)"),singular.emit("lead","string(B0)")]
        ans=singular.run("\n".join(sc),timeout=25,cores="4-7",max_rss_gb=2.5)
        if not ans.ok:
            print(ans.summary(),ans.reason,flush=True)
            raise SystemExit(3)
        d=int(ans.values["dim"])
        count[d]+=1
        if d>=0:print("survivor",wt,rays,d,ans.values["lead"][:130],flush=True)
    print("chart tally",wall,dict(count),flush=True)
