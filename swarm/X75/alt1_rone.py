"""r=1 with hF=0: exact faces at u=1/k, beta=1."""
from collections import defaultdict
from functools import lru_cache
import argparse
import sympy as s

from alt1_faces import raw, PARAMS


def profiles(stage=0):
    d={p:s.Symbol(p) for p in PARAMS}
    o,g,l=d["omF"],d["omG"],d["lFG"]
    d.update(hF=0,hFF=0,hFFF=0,hFFFF=0,lFF=-o**2+6*o-12,
             mFFF=2*o**3-18*o**2+54*o-48,mFFG=-(4*o-10)*l-(2*o**2-8*o+6)*g)
    if stage>=1:d.update(omG=0,lFG=0,mFFG=0)
    if stage>=2:d.update(lGG=0,mFGG=0)
    return d


@lru_cache(None)
def grouped(row,stage):
    d=profiles(stage)
    sums=defaultdict(lambda:0)
    for (kp,xp,bp,mon),co in raw(row).items():
        deg=-kp+2*xp
        rem=(("x",xp),) if xp else ()
        c=s.Rational(co)
        for v,e in mon:
            if v in d:c*=d[v]**e
            elif v=="I":c*=(-1)**(e//2)
            else:
                deg+=2*(int(v.lstrip("Qb"))+1)*e
                rem+=((v,e),)
        sums[deg,rem]+=c
    return {k:s.factor(v) for k,v in sums.items() if s.expand(v)}


def environment():
    X,L=s.symbols("X L")
    E={"x":X}
    Z=X**2-L*X
    for name,sgn in (("Q",1),("Qb",-1)):
        c=(2*X-L+sgn*(1+Z))/4
        for j in range(7):
            E[name+str(j)]=c
            c=(-L*(j+1)+sgn*(1-Z))*c
    return E


def face(row,stage=0):
    E=environment()
    g=grouped(row,stage)
    if not g:return 0,s.S.Zero
    at=min(d for d,_ in g)
    val=0
    for (d,mon),c in g.items():
        if d!=at:continue
        val+=c*s.prod(E[v]**e for v,e in mon)
    return at,s.factor(val)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--stage",type=int,default=0)
    a=p.parse_args()
    put={}
    X,L=s.symbols("X L")
    for name in ("C3","L4_W11","W30","W31",*[f"H{n}{j}" for n in (3,4) for j in range(n+1)]):
        d,f=face(name,stage=a.stage)
        print(name,d,f,flush=True)
        put[name]=f
    o=s.Symbol("omF")
    eqs=[put[n] for n in ("C3","H30","H40")]
    for n in put:
        if n not in ("C3","H30","H40") and put[n].free_symbols<={o,L,X}:
            eqs.append(put[n])
    G=s.groebner(eqs,X,L,o)
    print("basis",*[s.factor(f.as_expr()) for f in G.polys],sep="\n",flush=True)


if __name__=="__main__":main()
