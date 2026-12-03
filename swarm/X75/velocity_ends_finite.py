"""Uniform fixed-position restrictions of the raw output in the a=1 chart."""
from collections import defaultdict
import sys
from velocity_ends import ROOT, RAW, LEVEL_FIVE, full_field, weight
from velocity_ends import a,u,v,t,c,d,j
import sympy as s

sys.path.insert(0,str(ROOT))
from qslib import singular


def normalized_rows():
    """Return (Y,Z,b,G), principal D/a, and polynomials for Xi and LEVEL_FIVE."""
    y,z,b,g=s.symbols("y z b g")
    vars=(y,z,b,g)
    poly=lambda f:s.Poly(f,*vars,domain=s.QQ)
    derivs=list(map(poly,(y/2-y*y+2*g,(1-y)*z+2*b,(s.Rational(9,2)-y)*b-5*z/4,(2-y)*g)))
    def deriv(f):
        return sum((f.diff(x)*p for x,p in zip(vars,derivs)),poly(0))
    factors={"K0":1,"Kb0":1/t,"g0":1,"gb0":1/t,"u0":1,"ub0":t,
             "q0":1/(t*c),"qb0":t/d,"I":s.I}
    mon={"J":poly(b)}
    factors["J"]=-s.I*c*d
    for base,unit,vel in (("Q",t*c,poly((y+z)/2)),("Qb",d/t,poly((y-z)/2))):
        f=poly(1)
        for n in range(7):
            key=base+str(n)
            factors[key]=unit
            mon[key]=f
            f=deriv(f)+(vel-poly(n))*f
    om=s.Symbol("omF")
    f=full_field()[1].subs({a:1,u:(y+z)/2,v:(y-z)/2,j:b,
                            om:4+16*c*d*t*g},simultaneous=True)
    rows=[poly(s.cancel(f/(c*d*t*t)))]
    for name in LEVEL_FIVE:
        group=defaultdict(lambda:poly(0))
        terms=RAW[name]
        scores=[sum(weight(k)*e for k,e in m) for _,_,m in terms]
        degree=max(scores)
        for (num,den,m),score in zip(terms,scores):
            if score<degree:
                continue
            h=s.sympify(s.prod(factors.get(k,s.Symbol(k))**e for k,e in m))
            co,h=h.as_coeff_Mul()
            base=s.Rational(num,den)*co
            group[h]+=base*s.prod(mon[k]**e for k,e in m if k in mon)
        group={key:o for key,o in group.items() if o}
        assert len(group)==1,(name,list(group))
        (unit,p),=group.items()
        print(name,"unit",unit,"terms",len(p.terms()),flush=True)
        rows.append(p)
    return vars,deriv,rows


def main():
    vars,deriv,rows=normalized_rows()
    polys=[row.as_expr() for row in rows]
    names=[str(x) for x in vars]
    src=singular.ring(0,names)+"\n"+singular.ideal(polys,variables=names,char=0)+"\n"
    src+="option(redSB); ideal G=std(I); ideal U=3*y-4*g,2*b-z,z^2-y^2; ideal GU=std(U);\n"
    y,z,b,g=vars
    gradients=[deriv(s.Poly(p,*vars,domain=s.QQ)).as_expr() for p in
               (3*y-4*g,2*b-z,z*z-y*y)]
    src+=singular.ideal(gradients,variables=names,char=0,name="DU")+"\n"
    src+=singular.emit("derivative_error","size(reduce(DU,GU))")+"\n"
    src+=singular.emit("basis","G")+"\n"
    src+=singular.emit("contains","size(reduce(I,GU))")+"\n"
    src+=singular.emit("equal","size(reduce(U,G))")+"\n"
    src+="matrix M=lift(I,U); matrix N=lift(U,I);\n"
    src+="ideal first=ideal(matrix(I)*M-matrix(U)); ideal second=ideal(matrix(U)*N-matrix(I));\n"
    src+=singular.emit("first_product_error","size(first)")+"\n"
    src+=singular.emit("second_product_error","size(second)")+"\n"
    ret=singular.run(src,timeout=130,max_rss_gb=2)
    print("order zero",ret.summary(),flush=True)
    if not ret.ok:
        print(ret.error_lines,flush=True);raise SystemExit(3)
    print(ret.values,flush=True)
    assert all(ret.values[key]=="0" for key in
               ("contains","equal","first_product_error","second_product_error","derivative_error"))


if __name__=="__main__":
    main()
