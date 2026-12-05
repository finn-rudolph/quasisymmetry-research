"""The intersections of the first finite-forcing factor with the other singular guards."""
from affine_graph import Scalars,tables,graph,sym
from covectors import covectors
import sympy as s
import sys


def main(engine):
    r,h,c,d=s.symbols("r h c d")
    cf=covectors(engine)["H30"]
    for shifts,keys in [({"r":-1,"h":0},("W30","J")),({"r":0,"h":-1},("W30","J")),
                        ({"h":"(r+1)/(3*r-1)"},("W30","H30"))]:
        sc=Scalars({**shifts,"kap":0,"rho":0})
        allkeys=tuple(dict.fromkeys((*keys,"H30","W30","W31")))
        t=tables(engine,2,sc,allkeys)
        det,ser,out=graph(t,sc,2,keys,clock=1)
        assert not ser[2][1].n
        print("rates",shifts,"pivots",keys,"det",sym(det),flush=True)
        print("n/z",sym(ser[0][1]),flush=True)
        if "J" in keys:
            subs={r:shifts["r"],h:shifts["h"]}
            a,b=(s.factor(x.subs(subs)) for x in cf)
            val=s.factor(sym(out[2]["H30"])-a*sym(out[2]["W30"])-b*sym(out[2]["W31"]))
            assert val and not (val.free_symbols-{c,d})
            print("projected radial quadratic",val,flush=True)
        else:
            assert not out[1]["W31"].n
            w=sym(out[2]["W31"])
            print("W31 quadratic",w,flush=True)
            q=7*r**2+4*r+1
            for label,p in (("pivot",sym(det)),("quadratic",w)):
                num,den=s.fraction(p)
                assert s.gcd(num,q)==1 and s.gcd(den,q)==1
                print(label,"numerator and denominator coprime to the intersection factor")
    print("complete")


if __name__=="__main__":main(sys.argv[1])
