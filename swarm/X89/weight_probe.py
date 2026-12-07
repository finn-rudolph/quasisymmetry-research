"""Diagnostic at rational sample profiles. Weights apply after literal differentiation."""
import argparse
import sys
from collections import defaultdict
from pathlib import Path

from flint import fmpq

from weights import UNITS

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "brief"))
import fibre_test as ft
from qslib import singular


def inspect(polys, p):
    names = ft.own.HR.names()
    cmd = [singular.ring(p, names), singular.ideal(polys, names, char=p), 'LIB "elim.lib";',
           "ideal B=std(I); ideal H=std(B+ideal(h)); ideal C=std(quotient(B,ideal(h)));",
           "ideal SA=std(sat(B,ideal(a))[1]);",
           singular.emit("full","hilb(B,1)"), singular.emit("boundary","hilb(H,1)"),
           singular.emit("quot","hilb(C,1)"), singular.emit("openA","hilb(SA,1)"),
           "ring s="+str(p)+",(a,u,v,w),dp; map f=r,a,u,v,w,1; ideal A=std(f(I));",
           singular.emit("affine","vdim(A)")]
    res = singular.run("\n".join(cmd), timeout=90, max_rss_gb=2)
    if not res.ok:
        print(res.summary(), res.error_lines)
        raise SystemExit(3)
    return {k:(ft.hp([int(x) for x in v.split(",")]) if k != "affine" else v) for k,v in res.values.items()}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("case")
    ap.add_argument("--weight", nargs=4, type=int, action="append")
    ap.add_argument("--prime", type=int, default=32003)
    args = ap.parse_args()
    wt = args.weight or [(2,-1,-1,2),(1,0,-1,1),(1,1,-2,2),(-1,1,0,1),(0,1,-1,1),
                         (0,1,1,1),(1,1,0,1),(1,0,0,1),(1,1,1,1)]
    F = ft.own.Field(ft.case(args.case), fmpq(1))
    polynomials = F.outputs()
    for wt0 in wt:
        t,c,d,vel = wt0
        out = []
        for i,(k,_,ders) in enumerate(polynomials):
            for j,f in enumerate(ders):
                deg = ft.own.TABLE_D[k] + j
                bound = UNITS[i]*t+c+d+deg*vel
                terms = defaultdict(fmpq)
                for e,co in f.terms():
                    T,C,D = e[0]-e[1], e[2]-e[3], e[4]-e[5]
                    a,u,v,eta = e[6:10]
                    vd = a+u+v+2*eta
                    sc = T*t+C*c+D*d+vd*vel
                    assert sc<=bound, (wt0,k,j,sc,bound)
                    if sc==bound:
                        terms[a,u,v,2*eta,deg-vd] += co*fmpq(3)**C*fmpq(5)**D*2**eta
                out.append(ft.own.HR.from_dict(terms))
        print("weight", wt0, "case", args.case, inspect(out, args.prime), flush=True)


if __name__ == "__main__":
    main()
