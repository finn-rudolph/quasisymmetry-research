"""Rewrite the generic pole system in N=nu^2 X, i=nu I2, p=pp, A=X^2."""
import argparse
from collections import defaultdict
from flint import fmpq_mpoly_ctx,Ordering
from qslib import msolve

from pole_system import compact,primitive,NAMES as ORIGINAL
from pole_paths import SCRATCH


NAMES=("c","b","A","d","p","i","N")
RING=fmpq_mpoly_ctx.get(list(NAMES),Ordering.degrevlex)
G=dict(zip(NAMES,RING.gens()))


def canonical(p):
    if not p:return p
    k=min(m[-1] for m in p.monoms())
    if k:p=p//G["N"]**k
    p=primitive(p)
    return -p if p.leading_coefficient()<0 else p


def convert(poly):
    """Clear only powers of N. Every scalar in the source has the same zero locus."""
    assert ORIGINAL==("c","b","d","v","R","U","A")
    entries=poly.to_dict()
    emin=min(v-r-u for (c,b,d,v,r,u,a) in entries)
    blocks=defaultdict(dict)
    for (c,b,d,v,r,u,a),coef in entries.items():
        key=(c,b,a,d,0,r,v-r-u-emin)
        block=blocks[u];block[key]=block.get(key,0)+coef
    return canonical(sum((RING.from_dict(ts)*(G["p"]-2*G["i"])**u for u,ts in blocks.items()),RING.constant(0)))


def rows(depth,physical=False):
    ps={k:convert(p) for k,p in compact("fullscalar",depth).items()}
    if physical:
        image=[RING.constant(0) if s in ("b","c") else G[s] for s in NAMES]
        ps={k:canonical(p.compose(*image)) for k,p in ps.items()}
    return {k:p for k,p in ps.items() if p}


def write(depth,physical,path,prime,weight):
    ps=rows(depth,physical)
    i,N,d,p,A=(G[s] for s in ("i","N","d","p","A"))
    F=15*N*(d+4*p)+d*(17*p-18*i)+36*i**2+540*i*p-270*p**2-16*p
    assert ps["Q5_h5"]==canonical(F)
    for k,q in ps.items():
        print(k,len(q),q.total_degree(),flush=True)
        if len(q)<=40:print("  ",q)
    info=msolve.write_input(path,list(ps.values()),prime,variables=list(NAMES),guards=[N*A*(A-1)],guard_weight=weight)
    assert msolve.lint_file(path).ok
    print("input",info.variables,info.n_polys,info.sha256,flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("depth",type=int,choices=[5,6,7])
    p.add_argument("--physical",action="store_true");p.add_argument("--prime",type=int,default=65521)
    p.add_argument("--weight",type=int,default=4);p.add_argument("--file",required=True)
    o=p.parse_args()
    write(o.depth,o.physical,o.file,o.prime,o.weight)
