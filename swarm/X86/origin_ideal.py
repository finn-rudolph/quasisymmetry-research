"""Eliminate the free radial profile from the shifted-rate origin quadratics."""
from pathlib import Path
from functools import reduce
import sympy as s
import sys


def main(source):
    lines=Path(__file__).with_name(source).read_text().splitlines()
    assert lines[-1]=="complete"
    forms={v.split(" ",1)[0]:s.sympify(v.split(" quadratic ",1)[1]) for v in lines if " quadratic " in v}
    eta,Z,S,o,c,d=s.symbols("eta Z S o c d")
    row=forms["W31"]
    assert s.factor(row.diff(eta)) and not s.factor(row.diff(eta,2))
    eta0=s.factor(-row.subs(eta,0)/row.diff(eta))
    polys=[]
    for k,p in forms.items():
        q=s.factor(p.subs(eta,eta0).subs(Z,(19+S)/32))
        if q:
            print(k,"after radial elimination",q,flush=True)
            polys.append(s.fraction(q)[0])
    gcd=reduce(s.gcd,polys)
    print("gcd over generic positions and omega",s.factor(gcd))
    print("eta at canonical acceleration",s.factor(eta0.subs(Z,s.Rational(19,32))))
    print("complete")


if __name__=="__main__":main(sys.argv[1])
