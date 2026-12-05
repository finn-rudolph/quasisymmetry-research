"""Read the exact support and form a nominal Puiseux face with free exponents."""
import argparse
import json
from functools import cache
from fractions import Fraction

import sympy as sp

from euler_rows import SCRATCH


a,b,c,X,Y,Z,nu,ni = sp.symbols("a b c X Y Z nu ni")
abc = (a,b,c)
amplitudes = (X,Y,Z)


@cache
def support(chart,order):
    data = json.loads((SCRATCH/f"{chart}_{order}.json").read_text())
    return {nm:{tuple(map(int,key.split())):value for key,value in groups.items()} for nm,groups in data.items()}


@cache
def parse_coefficient(value):
    return sp.sympify(value.replace("^","**"),locals={s.name:s for s in abc})


def face(rows,name,side,weights,zero=(),sub=None):
    points = {w:val for w,val in rows[name].items() if not any(w[j+1] for j in zero)}
    if not points:
        return (),sp.S.Zero
    def weight(w):
        return w[0]+sum(n*t for n,t in zip(w[1:],weights))
    value = (min if side=="zero" else max)(map(weight,points))
    top = [w for w in points if weight(w)==value]
    sub = sub or {}
    expr = sum(parse_coefficient(points[w]).xreplace(sub)
               *sp.prod(sub.get(t,t)**n for t,n in zip(amplitudes,w[1:])) for w in top)
    return tuple(sorted(top)),sp.factor(expr.subs(ni,1/nu))


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("chart")
    parser.add_argument("side")
    parser.add_argument("weights",nargs="+")
    parser.add_argument("--order",default=3,type=int)
    opts = parser.parse_args()
    rows = support(opts.chart,opts.order)
    for ws in opts.weights:
        w = tuple(Fraction(t) for t in ws.split(",") if t)
        w += (0,)*(3-len(w))
        print(opts.side,w)
        for nm in rows:
            top,expr = face(rows,nm,opts.side,w)
            print(nm,top,expr)
