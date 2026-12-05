"""Taylor coefficients at the double zero of the shifted finite-F rates."""
from affine_graph import Scalars,tables,sym
import sys
import sympy as sp


def main(engine):
    sc=Scalars({"r":0,"h":0,"kap":0,"rho":0})
    keys=("W30","W31","H30","J","I","B","H31","H32","H33","H40","H41","H42","H43","H44","DH30")
    t=tables(engine,2,sc,keys)
    n,z,A,c,d=sp.symbols("n z A c d")
    lin={k:sum((sym(v)*n**i*z**j*A**a for (i,j,a),v in tab.items() if i+j+a==1),sp.S.Zero) for k,tab in t.items()}
    print("linear rows",[(k,sp.factor(p)) for k,p in lin.items()],flush=True)
    pb=next(k for k in ("H30","W30","W31","J") if n in lin[k].free_symbols)
    nb=sp.solve(lin[pb],n)[0]
    def deg2(k):
        return sum(sym(v)*nb**i*z**j*A**a for (i,j,a),v in t[k].items() if i+j+a==2)
    for k in keys:
        p=sp.factor(deg2(k)-lin[k].diff(n)/lin[pb].diff(n)*deg2(pb))
        print(k,"on",pb,"quadratic",p,flush=True)
    print("complete")


if __name__=="__main__":main(sys.argv[1])
