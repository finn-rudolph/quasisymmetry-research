"""Which leading finite-F coefficients of the full physical W graph are position scalars?"""
from affine_graph import Rat
from halfwall import run
from contextlib import redirect_stdout
from io import StringIO
import sympy as sp
import sys


def main(engine):
    with redirect_stdout(StringIO()):ring,H,rows=run(engine,"full",True)
    ns=ring.names();g=dict(zip(ns,ring.gens()))
    one=ring.constant(1)
    a,b=(rows[k] for k in ("H41","H42"))
    candidates={"H":H,"DH":rows["DH30"]}
    def scalar(p):
        return all((not f or not any(f.degrees()[ns.index(t)] for t in ("c","d","ic","id")))
                   for f in (p.n,p.d))
    for sign,v in (("sum",a+b),("difference",a-b)):
        for x in ("c","d"):
            q=Rat(g[x],one)*v
            if scalar(q):candidates[x+"_"+sign]=q
    for k,p in candidates.items():
        assert scalar(p),k
        print(k,"scalar denominator terms",len(p.d),"numerator terms",len(p.n),flush=True)
    print("complete")


if __name__=="__main__":main(sys.argv[1])
