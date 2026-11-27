# Last updated 2026-11-27 14:44 by X49
"""The bounded-core k3v0-pole cone at z=1/8 and 3s/h=1."""
import sys
from collections import Counter
from flint import fmpq,fmpq_mpoly_ctx
from qslib import singular
from raw49 import P
sys.path.insert(0,"swarm/X47")
from edgeforms import build
from triple import dot,fan


def region(rays):
    # Intersect h-z>0 and 2z-h>0.
    t=[h-z for h,z,s in rays]
    if max(t)<=0:
        return False
    v=[2*z-h for h,z,s in rays]
    scores=[b for a,b in zip(t,v) if a>=0]
    for i,a in enumerate(t):
        for j,b in enumerate(t[:i]):
            if a*b<0:scores.append(abs(a)*v[j]+abs(b)*v[i])
    return max(scores)>0


def run(raw,wall):
    ctx=raw[0].context()
    x,z,w,h,s,g=ctx.gens()
    vals=(x,z+fmpq(1,8),w,h,h*(1+s)/3,g)
    if not wall:
        probe=(4,3,1)
        forms=[]
        for f in raw:
            r=f.compose(*vals)
            order=min(dot((int(m[3]),int(m[1]),int(m[4])),probe) for m in r.monoms())
            q=ctx.from_dict({m:c for m,c in r.terms() if dot((int(m[3]),int(m[1]),int(m[4])),probe)==order})
            d=48*z*s+25*h*g
            assert not (q%d)
            forms.append(len(q/d))
        print("weight",probe,"all exact initial rows divisible by",d,"quotient sizes",forms,flush=True)
    R=fmpq_mpoly_ctx.get(("x","Z","w","S","g1"))
    data=[]
    for f in raw:
        F=f.compose(*vals)
        if wall:
            F=F.subs({"s":0})
        if not F:continue
        groups={}
        for (a,b,c,d,e,k),q in F.terms():
            md=(int(d),int(b),int(e))
            groups.setdefault(md,{})[(int(a),int(b),int(c),int(e),int(k))]=q
        data.append(groups)
    cones,cells=fan(data,(1,1,1))
    print("wall",wall,"cells",len(cells),"all cones",len(cones),flush=True)
    cnt=Counter()
    for v,(d,rays) in sorted(cones.items(),key=lambda item:(item[1][0],item[0])):
        if not region(rays):continue
        F=[]
        for rr in data:
            e=min(dot(key,v) for key in rr)
            r=R.from_dict({m:q for key,u in rr.items() if dot(key,v)==e for m,q in u.items()})
            m=r.term_content().monoms()[0]
            r=r/R.from_dict({tuple(k if j in ({1,4} if wall else {1,3,4}) else 0 for j,k in enumerate(m)):1})
            F.append(r)
        if any(f.is_constant() and int(f.leading_coefficient().p)%P for f in F):
            cnt[-1]+=1
            continue
        ns=("x","Z","w","g1","iv") if wall else tuple(R.names())+("iv",)
        script=[singular.ring(P,ns),singular.ideal(F,char=P),
            "ideal J=I,iv*Z*g1"+("" if wall else "*S")+"-1;option(redSB);ideal B=std(J);",
            singular.emit("dim","dim(B)"),singular.emit("first","string(B)")]
        ans=singular.run("\n".join(script),timeout=25,cores="4-7",max_rss_gb=2.5)
        if not ans.ok:
            print(ans.summary(),ans.reason,flush=True)
            raise SystemExit(3)
        dim=int(ans.values["dim"])
        cnt[dim]+=1
        if dim>=0:
            print("survivor",v,rays,dim,ans.values["first"][:240],flush=True)
    print("sector tally",dict(cnt),flush=True)


if __name__=="__main__":
    _,_,F=build(sys.argv[1])
    for wall in (False,True):
        run(F,wall)
