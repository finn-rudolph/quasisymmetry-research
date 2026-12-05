"""Remove the second-order normal displacements from the nonradial cubic equations."""
from affine_graph import Scalars,tables,graph,sym
from covectors import covectors
import sys
import sympy as sp


def main(engine):
    sc=Scalars({"kap":0,"rho":0})
    keys=("W30","W31","H41","H42","DW30","DW31","DH41","DH42")
    t=tables(engine,2,sc,keys)
    det,series,out=graph(t,sc,1,("W30","W31"))
    d=[v[1] for v in series]
    print("first n,z",sym(d[0]),sym(d[1]),flush=True)
    cov=covectors(engine)
    w,b=[[t[k].get(m,sc.Z) for m in ((1,0,0),(0,1,0))] for k in ("W30","W31")]
    for k in keys[2:]:
        a0,b0=[sc.from_expr(x) for x in cov[k]]
        C=[sc.Z,sc.Z]
        for ex in ((2,0,0),(0,2,0),(1,1,0),(1,0,1),(0,1,1)):
            f=t[k].get(ex,sc.Z)-a0*t["W30"].get(ex,sc.Z)-b0*t["W31"].get(ex,sc.Z)
            for j in range(2):
                if ex[j]:
                    diff=list(ex);diff[j]-=1
                    C[j]=C[j]+f*d[diff.index(1)]*sc.from_expr(ex[j])
        a1=(C[0]*b[1]-C[1]*b[0])/det
        b1=(C[1]*w[0]-C[0]*w[1])/det
        print(k,"linear corrections denominators",sym(type(a1)(a1.d,sc.one)),sym(type(b1)(b1.d,sc.one)),flush=True)
    print("complete")


if __name__=="__main__":main(sys.argv[1])
