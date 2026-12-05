"""Unrestricted lower rows on the ordinary finite-F graph for limits at its singular loci."""
from affine_graph import sym
from halfwall import run
from contextlib import redirect_stdout
from io import StringIO
import sympy as s
import sys


def main(engine):
    with redirect_stdout(StringIO()):_,_,rows=run(engine,"full")
    c,d,hf,og,gamma=s.symbols("c d hF omG gamma")
    for k in ("H31","H32","H33"):
        v=sym(rows[k]);n,den=s.fraction(v)
        pp=s.expand(n.subs({hf:1,og:gamma}))
        assert s.expand(pp.subs(gamma,hf*og)-n)==0
        print(k,"denominator",s.factor(den),flush=True)
        print(k,"position coefficients",[s.factor(x) for x in s.Poly(pp,c,d).coeffs()],flush=True)
    print("complete")


if __name__=="__main__":main(sys.argv[1])
