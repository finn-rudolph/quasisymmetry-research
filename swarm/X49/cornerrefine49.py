# Last updated 2026-11-27 14:36 by X49
"""One exact leading-row cancellation step in the occupied z-infinity cones."""
import ast
from itertools import combinations
from pathlib import Path
from pickle import loads
import sys

from flint import fmpq,fmpq_mpoly_ctx
from qslib import singular
from raw49 import P
sys.path.insert(0,"swarm/X47")
from mixed import chart
from triple import dot

core=loads(Path(sys.argv[1]).read_bytes())
R=fmpq_mpoly_ctx.get(("x","w","t","h","s","g1"),ordering="degrevlex")
F=[R.from_dict({tuple(int(a) for a in m):fmpq(*c) for m,c in f.items()}) for f in chart(core["polys"],1)]
terms=[f.to_dict() for f in F]
Q=fmpq_mpoly_ctx.get(("x","w","t","s","g1"))

def ex(m):
    return (m[3],m[4],m[2])


def lead(d,w):
    v=min(dot(ex(m),w) for m in d)
    return {m:c for m,c in d.items() if dot(ex(m),w)==v}


def uniform_initial(d,w,rays):
    if not d:return None
    T=lead(d,w)
    a=next(iter(T))
    A=ex(a)
    # Its leading set is constant on the relative interior of the given cone.
    for u in rays:
        c=dot(A,u)
        if any(dot(ex(m),u)<c for m in d):
            return None
    ts={m[:3]+m[4:]:c for m,c in T.items()}
    f=Q.from_dict(ts)
    m=f.term_content().monoms()[0]
    return f/Q.from_dict({(0,0)+tuple(m[2:]):1})


active=False
for line in Path(sys.argv[2]).read_text().splitlines():
    if line.startswith("chart "):
        active=line.startswith("chart k3v3 ")
    if not active or not line.startswith("cone "):continue
    before=int(line.split(" dimension ")[1].split()[0])
    if before<0:continue
    rays_text=line.split("rays ",1)[1]
    n=0
    for i,c in enumerate(rays_text):
        n+=int(c=="(")-int(c==")")
        if n==0:break
    rays=ast.literal_eval(rays_text[:i+1])
    wt=ast.literal_eval(line.split("direction ",1)[1].split(" dimension ",1)[0])
    L=[R.from_dict(lead(p,wt)) for p in terms]
    added=[]
    for i,j in combinations(range(len(F)),2):
        d=L[i].gcd(L[j])
        a,b=L[j]/d,L[i]/d
        if len(a)*len(F[i])+len(b)*len(F[j])>50000:continue
        D=a*F[i]-b*F[j]
        if not D:continue
        p=uniform_initial(D.to_dict(),wt,rays)
        if p and p not in added:added.append(p)
    A=[uniform_initial(f,wt,rays) for f in terms]
    assert all(A)
    assert all(int(c.q)%P for f in A+added for c in f.coeffs())
    ns=tuple(Q.names())+("iv",)
    sc=[singular.ring(P,ns),singular.ideal(A+added,char=P),
        "ideal J=I,iv*t*s*g1-1;option(redSB);ideal B=std(J);",
        singular.emit("dim","dim(B)"),singular.emit("first","string(B[1])")]
    ans=singular.run("\n".join(sc),timeout=30,max_rss_gb=2.5,cores="4-7")
    print(wt,"before",before,"uniform cancellation rows",len(added),ans.summary(),
          ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok:raise SystemExit(3)
