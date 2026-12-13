"""X162. Verify the four-row alternative to the steep determinant and B lift.

Use only Q,C,M,N from the independent Cartesian disk, with all oscillators
as symbols. See projection.md. No import of X161 calculations.
"""
import traceback
import sympy as s
from flint import fmpq as Q
from cartesian import raw,reduced,g,names,osc
from faces import terms,degree
from ordinary_check import Local


def steep(tab):
    # Both vertices of the signed weight cone, including powers of y.
    a,G,d,y = s.symbols("slope G d0 y")
    j=g["u"]
    mp=[j*(g[t]-g["P"+t[1:]]) if t.startswith("T") else g[t] for t in names]
    env={t:s.Symbol(t) for t in names}
    env.update(x=a*y,u=s.I,k=1,ki=1,ni=1/env["nu"],pp=2-4*env["b20"]+2*env["b02"]-d)
    P,Z=(a+1)*y,G/(2*(a+1)*y)
    for i in range(13):
        env[f"P{i}"],env[f"T{i}"]=P,Z
        P,Z=P*(i+1)*a*y,Z*(2+(i-1)*a)*y
    eq=[]
    for name,cap in zip("QCN",(2,3,5)):
        f=tab[name].compose(*mp)%(j*j+1)
        expr=0
        for powers,c in terms(f):
            k,r,h=degree(powers)
            assert r-h<=cap and k+r+h<=2+cap
            if r-h==cap and k+r+h==2+cap:
                expr+=s.Rational(str(c))*s.prod(env[z]**i for z,i in powers.items())
        v=s.cancel(expr/y**cap)
        assert not v.has(y)
        eq.append(v)
    dval=4+4*G+4*(1+4*G)/a
    assert not s.cancel(eq[0]-a*a*(d-dval)/3)
    c=s.cancel(eq[1].subs(d,dval))
    f=4*a*a-a-2
    gval=(5*a*a+16*a+8)/(16*f)
    assert not s.cancel(c+4*s.I*(a+1)*f*(gval-G))
    print("steep d0",dval,"G",gval)
    # Keep all oscillators free through the top N comparison.
    moving=s.factor(eq[2]-eq[2].subs({env[t]:0 for t in osc}))
    expected=-s.I*a*a*(a-2)*(a+1)*(a+2)*env["a"]/(5*env["nu"])
    assert not s.cancel(moving-expected)
    print("N oscillator term",moving)
    gv=s.cancel(gval.subs(a,2))
    dv=s.cancel(dval.subs({a:2,G:gv}))
    residual=s.cancel(eq[2].subs({a:2,G:gv,d:dv}))
    print("slope 2 leaves G,d0,N",gv,dv,residual)
    assert residual==-s.Rational(23328,5)


def linear(tab,y2,lam,pivot,estar,residual):
    r=Local(tab,y2,"linear")
    assert "B" not in r.eq
    a,b,d,E,B=r.get("a b d E b11")
    eq=r.equations()
    r.impose(eq,"M","c30")
    assert not any(eq.values())
    for order in (1,2):
        r.append()
        eq=r.equations()
        for label,sym in [("R","rv"),("Q","rx"),("C","ru")]:
            r.impose(eq,label,sym)
        if order==1:
            comb=r.trim((eq["N"]+4*eq["M"]/(15*y2))*r.h)
            assert comb==lam*B
            r.insert(b11=r.z)
            m=r.trim(r.n**2*eq["M"].subs({"b11":0}))
            ma=m.derivative("a")
            assert m==a*ma and ma.derivative("c12")==pivot
            c=r.solve(ma,"c12")
            r.insert(c12=c)
            print("linear",y2,"first combination",comb,"c12 pivot",pivot)
        else:
            expr=r.trim(r.n*eq["M"])
            moving=expr-expr.subs(dict.fromkeys(osc,0))
            assert moving==4*(E-estar)*b+4*d
            val=r.trim((eq["N"]+2*eq["M"]/(5*y2))*r.h**2)
            out=r.sub(val,E=estar*r.o)
            print("n M2 oscillators",moving,"residual",out)
            assert out==residual


if __name__=="__main__":
    try:
        tab=reduced(raw(),width=4)
        assert set(tab)==set("QCMN")
        steep(tab)
        linear(tab,Q(-1,9),735,Q(-9,7),Q(-13,18),Q(1056,25))
        linear(tab,Q(5,583),Q(-5149037927,105375),Q(-583,2163),Q(1949,1166),Q(242186048,87875))
        print("PASS. Four-row steep and linear alternatives.")
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
