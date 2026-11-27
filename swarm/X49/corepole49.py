# Last updated 2026-11-27 14:37 by X49
"""Exact three-weight fan for one unbounded core coordinate at the (h,s) corner."""
import argparse
from collections import Counter
from itertools import chain
from pathlib import Path
from hashlib import sha256
from pickle import loads
import sys
from flint import fmpq,fmpq_mpoly_ctx
from qslib import msolve, singular
from raw49 import P

sys.path.insert(0,"swarm/X47")
from triple import dot,fan


def grouped(core, name):
    ns=core["names"]
    ix=tuple(ns.index(n) for n in ("h","s",name))
    others=[i for i in range(len(ns)) if i not in ix]
    data=[]
    for row in core["polys"]:
        terms={}
        for m,c in row.items():
            key=tuple(int(m[i]) for i in ix)
            # Normalize initial h=1. It is a unit in the initial torus.
            j=tuple(int(m[i]) for i in others)+(int(m[ix[1]]),int(m[ix[2]]))
            terms.setdefault(key,[]).append((j,c))
        data.append(terms)
    coords=tuple(ns[i] for i in others)+( "s",name)
    return data,coords


def initial(C,groups,w):
    value={m:dot(w,m) for m in groups}
    low=min(value.values())
    F={}
    for m,v in value.items():
        if v!=low:
            continue
        for key,pair in groups[m]:
            assert key not in F
            F[key]=fmpq(*pair)
    f=C.from_dict(F)
    assert all(int(c.q)%P for c in f.coeffs())
    m=f.term_content().monoms()[0]
    shift=tuple(e if n in {"s","g1",C.names()[-1]} else 0 for n,e in zip(C.names(),m))
    return f/C.from_dict({shift:1})


def run(A,name,control):
    data,coords=grouped(A,name)
    C=fmpq_mpoly_ctx.get(coords,ordering="degrevlex")
    ds,regions=fan(data,(1,1,-1))
    print("chart",name,"regions",len(regions),"cones",len(ds),flush=True)
    cache={}; tally=Counter()
    for wt,(dim,verts) in sorted(ds.items(),key=lambda t:(t[1][0],t[0])):
        w=wt[:2]+(-wt[2],)
        F=[initial(C,g,w) for g in data]
        key=tuple(map(str,F))
        if key not in cache:
            if any(f.is_constant() and int(f.leading_coefficient().p)%P for f in F):
                cache[key]=(-1,"constant")
            else:
                sc=[singular.ring(P,coords+("i0",)),singular.ideal(F,char=P),
                    f"ideal J=I,i0*g1*s*{name}-1;ideal B=std(J);",
                    singular.emit("dim","dim(B)"),singular.emit("size","size(B)")]
                R=singular.run("\n".join(sc),cores="4-7",timeout=25,max_rss_gb=2.4)
                if not R.ok:
                    print("unfinished",name,w,R.summary(),R.reason,flush=True)
                    raise SystemExit(3)
                cache[key]=(int(R.values["dim"]),R.summary().split(";")[1].strip())
                if control and R.values["dim"]=="-1":
                    ns=coords+("i0",)
                    polys=[{tuple(m)+(0,):int(c.p)*pow(int(c.q),-1,P)%P for m,c in f.terms()} for f in F]
                    e=tuple(int(n in ("i0","s","g1",name)) for n in ns)
                    polys.append({e:1,(0,)*len(e):-1})
                    pth=f"swarm/X49/scratch/single_{name}_{wt[0]}_{wt[1]}_{wt[2]}.ms"
                    info=msolve.write_input(pth,polys,P,ns,keep_unused=True)
                    chk=msolve.run_msolve(pth,mode="g2",linalg=2,threads=4,timeout=20,max_rss_gb=2.4)
                    print("control",wt,info.sha256,chk.summary(),flush=True)
                    if not chk.answer.ok or not chk.answer.is_unit:raise SystemExit(3)
        d,trace=cache[key]
        tally[d]+=1
        print("cone",dim,"weight",w,"boundary dimension",d,trace,"rays",verts,flush=True)
    print("total",name,dict(sorted(tally.items())),"distinct systems",len(cache),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("core",type=Path)
    p.add_argument("pole",choices=("k3v1","k3v3","k4v4"))
    p.add_argument("--control",action="store_true")
    a=p.parse_args()
    dat=a.core.read_bytes()
    print("core SHA-256",sha256(dat).hexdigest(),flush=True)
    run(loads(dat),a.pole,a.control)
