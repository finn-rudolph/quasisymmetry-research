# Last updated 2026-11-27 14:11 by X49
"""Scaled simultaneous affine blocks for bounded low raw jets."""
import argparse
import pickle
from pathlib import Path

from flint import fmpq
from qslib import singular
from raw49 import NORMAL, P, load_raw
from lower49 import level
from high49 import highest
from symbol49 import pivot_block


def eliminate_level8(C,G,F):
    F=highest(C,G,F)
    Y,T=G["k8v0"],G["k8v6"]
    y=Y-F[56]/280
    t=T+F[54]/96
    assert all(not f.derivative(n) for f in (y,t) for n in ("k8v0","k8v6"))
    ans=[f.compose(*(y if n=="k8v0" else t if n=="k8v6" else u for n,u in G.items())) for f in F]
    assert all(not f.derivative(n) for f in ans for n in ("k8v0","k8v6"))
    return ans


def load_partial(C,G,lev):
    file=Path(f"swarm/X49/scratch/partial{lev}.pkl")
    names, rows = pickle.loads(file.read_bytes())
    assert names==list(G)
    return [C.from_dict({m:fmpq(a,b) for m,(a,b) in f.items()}) for f in rows]


def normalize(C,G,rows,lev,sector,centre):
    h,s,z=(G[n] for n in ("h","s","k3v3"))
    scale=s if sector=="h_over_s" else h
    # Work in same context. h is h/s in the first chart, s is s/h in the second,
    # and k3v3 is (z-centre)/scale.
    replacement={"h":h*s if sector=="h_over_s" else h,"s":s if sector=="h_over_s" else h*s,
                 "k3v3":centre+scale*z}
    cols=[n for n in G if lev<=level(n)<8]
    scaled={n for n in cols if n.endswith("v0")}
    F=[]; problem=[]
    for i,r in enumerate(rows):
        if not r:
            continue
        f0=r.subs(dict.fromkeys(cols,0))
        A=[r.derivative(n) for n in cols]
        assert all(not a.derivative(n) for a in A for n in cols)
        assert r==f0+sum((a*G[n] for a,n in zip(A,cols)),C.constant(0))
        sub=[replacement.get(n,g) for n,g in G.items()]
        fn=f0.compose(*sub)
        for a,n in zip(A,cols):
            aa=a.compose(*sub)
            if n in scaled:
                aa,rem=divmod(aa,scale)
                if rem:
                    problem.append((i,n,str(rem)[:120]))
            fn+=aa*G[n]
        F.append(fn)
    print("normalized columns",cols,"divisibility failures",len(problem), problem[:10],flush=True)
    return F if not problem else None,cols,scale


def initial_values(C,G,lev,sector,scale):
    names=list(G)
    origin={n:0 for n in G if n in NORMAL}
    origin["k3v0"]=-G["g1"]/12
    origin["k3v3"]=G["g1"]/2 if sector=="h_over_s" else C.constant(0)
    origin["s" if sector=="h_over_s" else "h"]=C.constant(0)
    if sector=="s_over_h":
        origin["s"]=C.constant(0)
    return origin


def inspect(C,G,F,lev,sector,centre):
    norm,cols,scale=normalize(C,G,F,lev,sector,centre)
    if norm is None:
        return
    origin=initial_values(C,G,lev,sector,scale)
    sub=[origin.get(n,G[n]) for n in G]
    J=[[f.derivative(n).compose(*sub) for n in cols] for f in norm]
    live,reduced,pivots=pivot_block(J,cols,G)
    print("upper block on L", "pivots",pivots,"remaining",live,flush=True)
    for j,n in enumerate(live):
        nonzero=[r[j] for r in reduced if r[j]]
        print("remaining col",n,"nonzero entries",len(nonzero),
              "shortest",str(min(nonzero,key=len)) if nonzero else "zero",flush=True)
    if live:
        return
    normals=["s" if sector=="h_over_s" else "h"]+[
        n for n in NORMAL if n in G and level(n)<8
    ]+[n for n in cols if n.endswith("v0")]
    assert len(normals)==len(set(normals))
    # At an exact origin for the scaled face, does the graph Jacobian include the scale coordinate?
    nonzero=[(i,len(f.compose(*sub))) for i,f in enumerate(norm) if f.compose(*sub)]
    print("graph centre residual",nonzero,flush=True)
    K=[[f.derivative(n).compose(*sub) for n in normals] for f in norm]
    live,reduced,pivots=pivot_block(K,normals,G)
    print("full Jacobian pivots",pivots,"unresolved",live,flush=True)
    for j,n in enumerate(live):
        nonzero=[r[j] for r in reduced if r[j]]
        print("remaining col",n,"nonzero entries",len(nonzero),
              "shortest",str(min(nonzero,key=len)) if nonzero else "zero",flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("level",type=int,choices=(6,7))
    p.add_argument("sector",choices=("h_over_s","s_over_h"))
    p.add_argument("--centre",default="0")
    a=p.parse_args()
    C,G,F=load_raw()
    inspect(C,G,eliminate_level8(C,G,F),a.level,a.sector,fmpq(a.centre))
