"""Scalar equations on X1=0,+1,-1, in physical units i=nu I2, N=nu^2, p=pp."""
import argparse
import json
from collections import defaultdict
from hashlib import sha256
from flint import fmpq_mpoly,fmpq_mpoly_ctx,Ordering
from qslib import msolve

from pole_paths import SCRATCH
from pole_system import primitive


NAMES=("g14","g05","e13","e04","pp2","c12","c03","b11","d","p","i","N")
CTX=fmpq_mpoly_ctx.get(list(NAMES),Ordering.degrevlex)
G=dict(zip(NAMES,CTX.gens()))


def normalize(poly,names,slope):
    idx={s:names.index(s) for s in names}
    present={s for s,i in idx.items() if poly.degrees()[i]>0}
    assert present<=set(NAMES)|{"I2","nu","ni","P1"},present
    entries=[]
    for mon,coef in poly.to_dict().items():
        e=lambda s:int(mon[idx[s]]) if s in idx else 0
        power=e("nu")-e("ni")-e("I2")-2*e("P1")
        entries.append((power,e("P1"),tuple(e(s) for s in NAMES[:-3])+(0,e("I2")),coef))
    emin=min(e for e,*_ in entries)
    blocks=defaultdict(dict)
    for e,j,powers,coef in entries:
        assert (e-emin)%2==0
        key=powers+((e-emin)//2,)
        block=blocks[j];block[key]=block.get(key,0)+coef
    P=G["p"]-2*G["i"]+G["i"]**2-slope*G["d"]*G["N"]
    q=sum((CTX.from_dict(block)*P**j for j,block in blocks.items()),CTX.constant(0))
    return canonical(q)


def canonical(p):
    if not p:return p
    k=min(m[-1] for m in p.monoms())
    if k:p=p//G["N"]**k
    p=primitive(p)
    return -p if p.leading_coefficient()<0 else p


def rows(slope,depth,physical=False,source=None):
    data=json.loads((SCRATCH/((source or f"exc{slope}_7")+".json")).read_text())
    names=data["names"]
    src=fmpq_mpoly_ctx.get(names,Ordering.lex)
    ps={key:normalize(fmpq_mpoly(q,src),names,slope) for key,q in data["remaining"].items()
        if int(key.split("_h")[1])<=depth}
    if physical:
        images=[CTX.constant(0) if s in ("b11","c03") else G[s] for s in NAMES]
        ps={k:canonical(p.compose(*images)) for k,p in ps.items()}
    return {k:p for k,p in ps.items() if p}


def write(slope,depth,physical,path,prime,weight,settings=None):
    ps=rows(slope,depth,physical)
    guard=G["N"]
    if settings:
        from flint import fmpq
        assert set(settings)<=set(NAMES)
        imgs=[CTX.constant(fmpq(settings[s])) if s in settings else G[s] for s in NAMES]
        guard=guard.compose(*imgs)
        if not guard:raise ValueError("N must be nonzero")
        ps={k:q for k,p in ps.items() if (q:=primitive(p.compose(*imgs)))}
    for k,p in ps.items():
        print(k,len(p),p.total_degree(),flush=True)
        if len(p)<=20:print("  ",p)
    gs=[] if guard.is_constant() else [guard]
    info=msolve.write_input(path,list(ps.values()),prime,variables=list(NAMES),guards=gs,guard_weight=weight)
    assert msolve.lint_file(path).ok
    print("input",info.variables,info.n_polys,info.sha256,flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("slope",type=int,choices=[-1,0,1]);p.add_argument("depth",type=int,choices=[4,5,6,7])
    p.add_argument("--physical",action="store_true");p.add_argument("--prime",type=int,default=65521)
    p.add_argument("--weight",type=int,default=4);p.add_argument("--file",required=True)
    p.add_argument("--set",action="append",default=[])
    o=p.parse_args()
    write(o.slope,o.depth,o.physical,o.file,o.prime,o.weight,dict(v.split("=") for v in o.set))
