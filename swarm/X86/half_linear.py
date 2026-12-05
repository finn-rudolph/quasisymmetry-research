"""Linear ranks of the finite-F affine chart, before division by any rate factor."""
import sys
from pathlib import Path
from itertools import combinations

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "X84"))
from affine_vanish import Free
from axial_free import expr
import sympy as s


def main(engine):
    ch = Free(engine, 1)
    ring = ch.r
    fs = {k:ch.row(k) for k in ("W30","W31","H30","H40","H41","H42","H43","H44")}
    fs.update({"D"+k:ch.E(v) for k,v in list(fs.items())})
    zero = dict.fromkeys(ring.small, 0)
    L,U,V,r,h,c,d = s.symbols("L U V r h c d")
    def entry(p):
        return s.factor(expr(ch, p.subs(zero)).subs({L:1,U:(1+r)/16,V:(1+h)/16}))
    M = {k:[entry(f.derivative(i)) for i in ("n","z","A","T")] for k,f in fs.items()}
    assert all(not f.subs(zero) for f in fs.values())
    for name, sub in (("all",{}), ("U0",{r:-1}), ("V0",{h:-1}),
                      ("first",{h:(r+1)/(3*r-1)}),("second",{h:-r/(4*r+1)})):
        mat = {k:[s.factor(x.subs(sub)) for x in row] for k,row in M.items()}
        print("stratum", name, flush=True)
        for keys in (["W30","W31","H30"], list(M)):
            minors = []
            for i,j in combinations(keys,2):
                p,q=mat[i],mat[j]
                dd=s.factor(p[0]*q[1]-p[1]*q[0])
                if dd:
                    minors.append((i,j,dd))
                    if len(keys)>3:break
            if minors:
                print("pivots", minors, flush=True)
                break
        else:
            print("rank < 2. n,z,A rows",[(k,row[:3]) for k,row in mat.items() if k in ("W30","W31","H30","H40","H41","H42")],flush=True)
        if name=="all":
            A=s.Matrix([M[k] for k in ("W30","W31","H30")])
            print("augmented T determinant",s.factor(A[:,[0,1,3]].det()),flush=True)
    print("complete")


if __name__ == "__main__":
    main(sys.argv[1])
