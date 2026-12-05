"""The local order k^4 obstruction at the r=-1/2 pole is a nonzero constant."""
from pole_series import PoleSeries


def check():
    calc=PoleSeries(2,4)
    calc.lower()
    rows=calc.raw(5)
    r=calc.r;g=r.g;J=calc.J;nu=r.nu
    assert all(set(ps).issubset({6}) for ps in rows.values())
    terms={s:ps[6] for s,ps in rows.items() if 6 in ps}
    for nm,pivot in [("C32","I4"),("C42","e40"),("C43","e31"),("Q4","e22")]:
        assert calc.pivot(terms[nm],pivot,nm)
    D=J*g["b11"]+6*g["I2"]*nu+2*g["b20"]+12*nu**2*g["z0"]+g["pp"]
    # All reductions above use only constants that are units on the axis chart.
    vals={s:calc.image(terms[s]) for s in ("C52","C53","C54","Q5")}
    expect={"C52":nu**3*D/12,"C53":J*nu**3*(D-1)/18,
            "C54":-nu**3*(D-2)/72,"Q5":-nu**4*(4*D+5)/18}
    assert all(r.red(vals[s]-w)==0 for s,w in expect.items())
    assert r.red(12*vals["C52"]+18*J*vals["C53"]-nu**3)==0
    print("k^4 row residues after the lower pivots:")
    for s in vals:print(s,vals[s])
    print("12 [k^4]C52 + 18 J [k^4]C53 = nu^3")
    print("BOUNDED_HALF_POLE_EXCLUDED")
    return calc,vals


if __name__=="__main__":
    check()
