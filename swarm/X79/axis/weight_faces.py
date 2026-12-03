"""Diagnose projective boundary forms for a rational no-shear certificate."""

import argparse
from pathlib import Path

from qslib import msolve, singular


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--prime", type=int, default=40009)
    ap.add_argument("--weight", default="1,1,2,2,3,4")
    args = ap.parse_args()
    q = msolve.parse_input(Path(args.input).read_text())
    n = len(q.variables)
    w = list(map(int,args.weight.split(",")))
    assert len(w) == n
    forms = []
    for f in q.polys:
        deg = max(sum(v*b for v, b in zip(e,w)) for e in f)
        terms = {e: int(c) % args.prime for e, c in f.items()
                 if sum(v*b for v, b in zip(e,w))==deg}
        assert all(terms.values()), "use a prime preserving support for this pilot"
        forms.append(terms)
    ring = singular.ring(args.prime,q.variables)
    body = singular.ideal(forms,q.variables,args.prime)
    # Weighted homogeneity allows setting x_i=1 in each coordinate chart
    # over the algebraic closure. The torus chart uses a guard for all vars.
    print("weight",w,"terms",[len(f) for f in forms],flush=True)
    for i,name in enumerate(q.variables):
        res = singular.run(ring+"\n"+body+"\nideal J=I,"+name+"-1; ideal G=std(J);\n"
                           +singular.emit("basis","G[1]"),timeout=8,max_rss_gb=2)
        if not res.ok:
            print(name,res.reason,flush=True)
            continue
        print(name,"unit" if res.values["basis"]=="1" else "nonunit",flush=True)


if __name__ == "__main__":
    main()
