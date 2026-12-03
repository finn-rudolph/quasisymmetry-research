"""Initial equations at the corner x,l=O(k^-1/4), z~Z sqrt(k) in the hF=0 chart."""
import sympy as s
from alt1_zero_slow import rows_and_limits
from curvature_pole import at_limits
from alt2_certificate import certify_unit
from alt1_zero_faces import check_log_factors
from qslib import singular


def main():
    C,rows,_=rows_and_limits(-1,harmonics=True)
    check_log_factors(C,rows)
    X,L,Z=s.symbols("X L Z",nonzero=True)
    R,U=s.symbols("R U")
    scalar=(1-R/4)
    h=lambda e:e[0]-s.Rational(e[1]+e[2],4)+s.Rational(e[3],2)
    eq={}
    for name,groups in rows.items():
        w=max(map(h,groups))
        keys={k:p for k,p in groups.items() if h(k)==w}
        f=at_limits(C,keys,-s.Rational(1,4),s.Rational(1,2))
        val=s.Poly(f.subs({L:R*X,Z:scalar*X**2}),X)
        if val.is_zero:
            print(name,"degree",w,"face cancels",flush=True)
            continue
        residue=min(int(mon[0]) for mon,c in val.terms())%4
        assert all((int(mon[0])-residue)%4==0 for mon,c in val.terms()),(name,val)
        val=sum(c*U**((int(mon[0])-residue)//4) for mon,c in val.terms())
        eq[name]=val
        print(name,"degree",w,"residue",residue,"terms",len(s.Poly(val).terms()),flush=True)
    # The trace and mixed sum fix the lower and upper radial derivatives of log|w|.
    lff,mfff=s.symbols("lFF mFFF")
    hfg=s.symbols("lFG")
    fix={}
    for n,var in (("W",lff),("P",mfff)):
        f=s.expand(eq[n].subs(fix))
        slope=f.diff(var)
        assert slope!=0 and not slope.free_symbols
        fix[var]=s.cancel(var-f/slope)
    o=s.Symbol("omF")
    fs=[]
    for name,val in eq.items():
        out=s.cancel(val.subs(fix,simultaneous=True))
        if not out:
            continue
        print(name,"fixed",s.factor(out),flush=True)
        if not(out.free_symbols-{U,R,o}):
            # U=X^4 and R-4 are units at this corner.
            f=s.Poly(out,U,R,o)
            for guard in (s.Poly(U,U,R,o),s.Poly(R-4,U,R,o)):
                while not f.rem(guard):
                    f=f.exquo(guard)
            fs.append(f.as_expr())
    print("profile-free equations",len(fs),flush=True)
    ib=s.Symbol("ib")
    generators=fs+[ib*U*(R-4)-1]
    G=s.groebner(generators,ib,U,R,o,order="grevlex")
    print("basis degree",len(G.polys),[(f.total_degree(),len(f.terms())) for f in G.polys],flush=True)
    print("basis",G,flush=True)
    assert len(G.polys)==1 and G.polys[0].as_expr()==1
    varnames=["ib","U","R","omF"]
    certify_unit("hF=0, r=1/4, q=1/2",varnames,[singular.poly(f,varnames) for f in generators])


if __name__=="__main__":
    main()
