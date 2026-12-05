"""Static differential identities divided by A on the physical half-wall T=O(A^2)."""
import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "X84"))
from affine_vanish import Free
from axial_free import expr
import sympy as s


def combinations_free(ch):
    q = {k:ch.row(k) for k in ("W30","W31","H30","H31","H33","H41","H42","H43","H44")}
    return {
        "J": 3*ch.E(q["H30"])+q["W31"],
        "I": ch.E(q["W30"])-2*q["H41"],
        "B": ch.E(q["W31"])-4*q["H42"],
        "Y": q["H31"]+3*q["H33"],
        "Z": q["H41"]+3*q["H43"],
        "X": q["H42"]+2*q["H44"],
    }


def main(engine):
    ch = Free(engine, 2)
    y=ch.r
    zero=dict.fromkeys(y.small,0)
    U,V,L,r,h,c,d = s.symbols("U V L r h c d")
    def entry(p):
        return s.factor(s.sympify(expr(ch,p.subs(zero))).subs({L:1,U:(1+r)/16,V:(1+h)/16}))
    rows = {}
    for k in ("W30","W31","H30"):
        p=ch.row(k)
        rows[k] = [entry(p.derivative(i)) for i in ("n","z","A")]
    for k,p in combinations_free(ch).items():
        assert not y.red(p.subs({"T":0,"A":0})),k
        assert entry(p.derivative("A")) == 0,k
        p1=p.derivative("A")
        rows[k] = [entry(p1.derivative(i)) for i in ("n","z")]
        tau=16*(4-s.Symbol("omF"))/(1-r*h)
        rows[k].append(s.factor(entry(p1.derivative("A"))/2+tau*entry(p.derivative("T"))))
    for name,sub in (("all",{}),("U0",{r:-1}),("V0",{h:-1}),
                     ("first",{h:(r+1)/(3*r-1)}),("second",{h:-r/(4*r+1)}),("equal",{h:1,r:1})):
        mat={k:[s.factor(v.subs(sub)) for v in row[:2]] for k,row in rows.items()}
        minors=[]
        for i,j in combinations(mat,2):
            p,q=mat[i],mat[j]
            det=s.factor(p[0]*q[1]-p[1]*q[0])
            if det:minors.append((i,j,det))
        print("stratum",name,"nonzero minors",len(minors),flush=True)
        print("shortest",sorted(minors,key=lambda x:len(str(x[2])))[:3],flush=True)
        if name in ("U0","first","equal"):
            print("divided rows in n,z", {k:v for k,v in mat.items() if len(str(v))<480 and k in "JIBYZX"}, flush=True)
    print("complete")


if __name__ == "__main__":
    main(sys.argv[1])
