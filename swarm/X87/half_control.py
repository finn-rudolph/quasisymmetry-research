"""Evaluate the single-place half-speed unit on X31's validated lower point."""
import json
import sympy as sp
from flint import arb,ctx
from controls import RUNS,evaluate


def main():
    ctx.dps=100
    pt=json.loads((RUNS/"pressure_fourth_candidate_cert.json").read_text())
    rad=arb(pt["radius"])
    A,r,x=[arb(pt["center"][s])+arb(0,rad) for s in ("A","r","x")]
    om=x.sqrt()
    nu=2*om
    Ic=r*om
    I2=Ic+om*A
    syms=sp.symbols("A J om nu")
    low=json.loads((RUNS/"pressure_frequency_solutions.json").read_text())["Q2"]
    b20,pp=[evaluate(low[s],syms,(A,Ic,om,nu)) for s in ("b20","pp")]
    D=6*I2*nu+2*b20-6*nu**2*A+pp
    real52=nu**3*D/12
    signed53=nu**3*(D-1)/18
    real54=-nu**3*(D-2)/72
    realQ=-nu**4*(4*D+5)/18
    for s,y in [("C52",real52),("C53/J",signed53),("C54",real54),("Q5",realQ)]:
        assert not y.contains(0)
        print("at either infinity [k^4]",s,y)
    assert (12*real52-18*signed53-nu**3).contains(0)
    prior=json.loads((RUNS/"pressure_fifth_exact_certificate.json").read_text())["values"]
    for key,local in [("C52_k4",real52),("C53_k3w",signed53),("C54_k4",real54),("Q5_k4",realQ)]:
        class_value=arb(prior[key])
        if key=="C53_k3w":
            # w/k -> -J*omega on this sheet.
            class_value=-om*class_value
        assert class_value.contains(local)
    print("Each local enclosure is contained in X31's class enclosure after converting w/k.")
    print("HALF_CONTROL_LOCAL_PASS")


if __name__=="__main__":
    main()
