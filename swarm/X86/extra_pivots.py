"""Search lower raw constraints and their derivatives for a lost static finite-F pivot."""
from affine_graph import Free
from axial_free import expr
from itertools import combinations
import sympy as s
import sys


def main(engine):
    ch=Free(engine,1);orig=dict.fromkeys(ch.r.small,0)
    r,h,c,d,U,V,L=s.symbols("r h c d U V L")
    vals={U:(1+r)/16,V:(1+h)/16,L:1}
    fs={k:ch.row(k) for k in ("H30","H31","H32","H33","W30","W31","H40","H41","H42","H43","H44")}
    for k in tuple(fs):
        fs["D"+k]=ch.E(fs[k]);fs["DD"+k]=ch.E(fs["D"+k])
    raw={k:tuple(s.factor(s.sympify(expr(ch,p.derivative(i).subs(orig))).subs(vals)) for i in ("n","z","A")) for k,p in fs.items()}
    p=2*r**2+11*r-3
    for name,subs in (("origin",{r:0,h:0}),("first pair",{h:(1+r)/(3*r-1)})):
        def val(y):
            z=s.factor(y.subs(subs))
            if name=="origin":return z
            a,b=s.fraction(z)
            return s.factor(s.rem(a,p,r)/s.rem(b,p,r))
        rows={k:[val(t) for t in v] for k,v in raw.items()}
        found={}
        for i,j in ((0,1),(0,2),(1,2)):
            a=next((k for k in rows if rows[k][i] or rows[k][j]),None)
            if a is None:continue
            for b in rows:
                if b==a:continue
                M=rows[a];N=rows[b]
                D=s.factor(M[i]*N[j]-M[j]*N[i])
                if name!="origin":
                    n,d=s.fraction(D);D=s.factor(s.rem(n,p,r)/s.rem(d,p,r))
                if D:
                    found[(i,j)]=(a,b,D);break
        print(name,"nonzero minors",found,flush=True)
        print("H30 and lower rows",[(k,rows[k]) for k in ("H30","H31","H32","H33")],flush=True)
    print("complete")


if __name__=="__main__":main(sys.argv[1])
