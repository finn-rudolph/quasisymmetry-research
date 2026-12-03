"""Residue field at the common center and position speed p=m=1."""
from collections import defaultdict
from math import comb
from fractions import Fraction
from pathlib import Path
import sympy as sp
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X75"))
from velocity_ends import FLOW

c,d,r,U,V,B,delta=sp.symbols("c d r U V B delta",nonzero=True)
def face(data,target):
    out=defaultdict(lambda:0)
    for num,den,mon in data:
        m=dict(mon)
        n=Fraction(num,den)*4**m.pop("omF",0)
        i=m.pop("I",0)-m.get("J",0)
        for inv,k in (("u0","K0"),("ub0","Kb0"),("q0","Q0"),("qb0","Qb0")):
            m[k]=m.get(k,0)-m.pop(inv,0)
        j=m.pop("J",0);m.pop("K0",None);kb=m.pop("Kb0",0)
        g,gb=m.pop("g0",0),m.pop("gb0",0)
        nq,nb=m.pop("Q0",0),m.pop("Qb0",0)
        q,b=m.pop("Q1",0),m.pop("Qb1",0)
        tbase=-kb-gb+nq+q-nb-b
        for h in range(gb+1):
            deg=g+gb-h+2*j+q+b
            kt=tbase+h
            if kt-deg!=target:continue
            v=sp.Rational(n.numerator,n.denominator)*sp.I**i*comb(gb,h)*delta**h*c**(nq+q+j)*d**(nb+b+j)*U**q*V**b*B**j
            for k,e in m.items():v*=sp.Symbol(k)**e
            out[deg]+=v
    return sum(sp.factor(v)*r**deg for deg,v in out.items())
def main():
    # Divide by a^degree t^unit where Q2,Qb2,ImQQ3 have (2,1),(2,-1),(3,0).
    q=sp.factor(face(FLOW["Q2"],-1)/(c*r**2))
    b=sp.factor(face(FLOW["Qb2"],-3)/(d*r**2))
    im=sp.factor(sp.I*face(FLOW["ImQQ3"],-3)/(c*d*r**3))
    eu=sp.expand(q-U*U+U);ev=sp.expand(b-V*V+V)
    eB=sp.expand((V*q-U*b)/2+im-B*(U+V)+2*B)
    for name,f in (("EU",eu),("EV",ev),("EB",eB)):
        print(name,sp.collect(f,r),flush=True)
    xi=sp.factor(face(FLOW["Xi"],-3))
    assert sp.expand(xi+2*r**3*(sp.Symbol("lFG")+2*sp.Symbol("omG")))==0
    print("strong Xi",xi,flush=True)
    field={r:-3*r,c:c*U,d:d*V,U:eu,V:ev,B:eB}
    def E(f):return sp.cancel(sum(v*sp.diff(f,k) for k,v in field.items()))
    product=c*d
    first=E(product)-product/2-(c+d+2*sp.Symbol("hF")*sp.Symbol("omG")/3)/(8*r)
    assert E(first)==0
    print("quadratic-position first integral checked",flush=True)
    print("EXIT 0")

if __name__=="__main__":main()
