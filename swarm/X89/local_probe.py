"""Inspect the finite jets at a boundary point, in the original eta coordinates."""
import argparse
import sys
from collections import defaultdict
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx
from qslib import singular

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "brief"))
import fibre_test as ft


def chart(case, centre):
    _, fs, _ = ft.load(case)
    index = {"v":2, "u":1, "a":0}[centre]
    names = [k for k in ("a","u","v","e","h") if k != centre]
    R = fmpq_mpoly_ctx.get(tuple(names))
    out = []
    for f in fs:
        terms = defaultdict(fmpq)
        for m,co in f.terms():
            a,u,v,w,h = m
            assert w%2==0
            ex = [a,u,v,w//2,h]
            del ex[index]
            terms[tuple(ex)] += co / (2**(w//2))
        out.append(R.from_dict(terms))
    return R, out


def trunc(f, n):
    return f.context().from_dict({e:c for e,c in f.terms() if sum(e)<=n})


def solve_one(fs, name, n):
    """Remove the first equation by implicit substitution solved to total degree n."""
    R = fs[0].context()
    index = R.names().index(name)
    var = R.gen(index)
    f = fs[0]
    coeff = f.derivative(index).to_dict().get((0,)*R.nvars())
    assert coeff and not f.to_dict().get((0,)*R.nvars())
    args = list(R.gens())
    args[index] = var*0
    for _ in range(n):
        args[index] -= trunc(f.compose(*args),n)/coeff
    assert not trunc(f.compose(*args),n)
    target = fmpq_mpoly_ctx.get(tuple(k for k in R.names() if k!=name))
    out = []
    for g in fs[1:]:
        g = trunc(g.compose(*args),n)
        out.append(target.from_dict({e[:index]+e[index+1:]:c for e,c in g.terms()}))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("case")
    ap.add_argument("centre", choices=["a","u","v"])
    ap.add_argument("--degree",type=int,default=4)
    ap.add_argument("--prime",type=int,default=32003)
    ap.add_argument("--show",action="store_true")
    args=ap.parse_args()
    n=args.degree
    R,fs=chart(args.case,args.centre)
    fs = [trunc(f,n) for f in fs]
    if args.show and args.centre in ("u","v"):
        fs=solve_one(fs,"e",n)
    names=fs[0].context().names()
    for i,g in enumerate(fs):
        if g:
            v=min(sum(e) for e,c in g.terms())
            f=trunc(g,v)
            if args.show:
                print(i+int(args.centre!="a"), "order", v,"lead",f,flush=True)
    cmd=[singular.ring(args.prime,names),singular.ideal(fs,names,char=args.prime)]
    for s in range(1,n+1):
        cmd.append(f"ideal J{s}=std(I+maxideal({s+1}));")
        for j,g in enumerate(("","+ideal(h)","+ideal(h^2)","+ideal(h^3)")):
            cmd.append(singular.emit(f"l{s}_{j}",f"vdim(std(J{s}{g}))"))
    res=singular.run("\n".join(cmd),timeout=90,max_rss_gb=1.5)
    if not res.ok:
        print(res.summary(),res.error_lines)
        raise SystemExit(3)
    for s in range(1,n+1):
        vals=[int(res.values[f"l{s}_{j}"]) for j in range(4)]
        print("m-adic cutoff",s,"lengths R,R/h,R/h^2,R/h^3",vals,
              "lengths hR,h^2R,h^3R",[vals[0]-x for x in vals[1:]])


if __name__=="__main__":
    main()
