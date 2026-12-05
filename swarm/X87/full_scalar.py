"""Normalize the exact scalar equations on the chart X1*(1-X1^2)!=0.

v=nu^2 X1, R=I2/(nu X1), U=(P1+d X1-I2^2)/X1.
"""
import argparse
import json
from collections import defaultdict
from hashlib import sha256
from math import gcd,lcm
from flint import fmpq,fmpq_mpoly,fmpq_mpoly_ctx,Ordering

from pole_paths import SCRATCH


NAMES=("c","b","d","v","R","U","X")
CTX=fmpq_mpoly_ctx.get(list(NAMES),Ordering.lex)
G=dict(zip(NAMES,CTX.gens()))


def normal(poly,old,strip_discriminant=True):
    idx={s:i for i,s in enumerate(old)}
    nonzero={s for s,i in idx.items() if poly.degrees()[i]>0}
    expected={"ix","idisc","nu","ni","I2","d","X1","P1","b11","c03"}
    assert nonzero<=expected,nonzero-expected
    # Extract common units first. Equal parities are tested for every monomial.
    fs=[]
    for mon,coeff in poly.to_dict().items():
        deg=lambda s:int(mon[idx[s]])
        e=deg("nu")-deg("ni")+deg("I2")
        x=deg("X1")-deg("ix")+deg("I2")+deg("P1")
        fs.append((e,x,deg("P1"),deg("idisc"),deg("I2"),deg("d"),deg("b11"),deg("c03"),coeff))
    e0=min(e for e,*_ in fs)
    assert all((e-e0)%2==0 for e,*_ in fs)
    x0=min(x-(e-e0)//2 for e,x,*_ in fs)
    hi=max(row[3] for row in fs)
    blocks=defaultdict(dict)
    for e,x,j,l,R,d,b,c,q in fs:
        t=(e-e0)//2
        exp=(c,b,d,t,R,0,x-t-x0)
        group=blocks[j,l]
        group[exp]=group.get(exp,0)+q
    pp=G["U"]-G["d"]+G["v"]*G["R"]**2
    disc=1-G["X"]**2
    out=sum((CTX.from_dict(block)*pp**j*disc**(hi-l) for (j,l),block in blocks.items()),CTX.constant(0))
    if not out:return out
    def divide(p,f):
        while p:
            quo,rem=divmod(p,f)
            if rem:break
            p=quo
        return p
    out=divide(divide(out,G["X"]),G["v"])
    if strip_discriminant:
        out=divide(out,disc)
    else:
        assert hi==0
    num,den=0,1
    for q in out.coeffs():
        num,den=gcd(num,int(q.p)),lcm(den,int(q.q))
    return out/fmpq(num,den)


def load_scalar(tag,strip_discriminant=True):
    data=json.loads((SCRATCH/(tag+".json")).read_text())
    old=data["names"]
    source=fmpq_mpoly_ctx.get(old,Ordering.lex)
    out={}
    for nm,expr in data["remaining"].items():
        out[nm]=normal(fmpq_mpoly(expr,source),old,strip_discriminant)
    return out


def save(polys,tag):
    data={"names":NAMES,"rows":{nm:str(p) for nm,p in polys.items()}}
    path=SCRATCH/(tag+".json")
    path.write_text(json.dumps(data,separators=(",",":"),sort_keys=True))
    print("sha256",sha256(path.read_bytes()).hexdigest(),path.name,path.stat().st_size,flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("tag")
    a.add_argument("--out",default="fullscalar")
    a.add_argument("--keep-discriminant",action="store_true")
    o=a.parse_args()
    polys=load_scalar(o.tag,not o.keep_discriminant)
    for nm,p in polys.items():
        print(nm,len(p),list(p.degrees()),flush=True)
        if nm in ("Q4_h4","Q3_h5"):
            s="b" if nm=="Q4_h4" else "c"
            print("derivative",s,p.derivative(NAMES.index(s)).factor(),flush=True)
    save(polys,o.out)
