"""Triangular coefficient elimination in the alternative-2 expansion."""
import argparse
from flint import fmpq
import sympy as s

from pole_series import Expansion

def fixed(g):
    X = g["X"]
    zero = 0*X
    return dict(b=zero+1, v1=zero, z1=zero, hF=2*X**2,
                hFF=X**2*(fmpq(29,2)-g["omF"]-4*X*g["omG"]))

def normalized(value):
    return s.factor(str(value).replace("^","**"))

def rows(e, names):
    for name in names:
        if name == "W":
            l,r = (e.row("L5_W"+x) for x in ["12","21"])
            yield "W_common", {i:l[i]-r[i]*fmpq(1,4) for i in l}
            yield "W_diff", {i:l[i]+r[i]*fmpq(1,4) for i in l}
        else:
            yield name,e.row(name)

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("order",type=int)
    p.add_argument("names",nargs="*")
    a=p.parse_args()
    e=Expansion(a.order,fixed)
    for name,series in rows(e,a.names or ["C3","L4_W11","L4_H03","W","L5_H22","L5_H04"]):
        print(name,flush=True)
        for i,u in series.items():
            if u:print(i, normalized(u) if len(u)<45 else f"{len(u)} terms",flush=True)
