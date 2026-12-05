"""The odd third jet of logarithmic speed must vanish already at level 5."""
from pole_series import PoleSeries


def check():
    calc=PoleSeries(1,5)
    calc.lower()
    r,g,J=calc.r,calc.r.g,calc.J
    rows=calc.raw(4)
    assert calc.val["z0"]==r.zero
    a=rows["Q3"][7]
    b=rows["C42"][7]
    assert r.red(5*b+4*r.nu*a+6*J*g["l3"]*r.nu**3)==0
    print("z0 = 0 from the second Riccati coefficient.")
    print("5 [t^7](h^4 C42) + 4 nu [t^7](h^3 Q3) = -6 J nu^3 l3.")
    print("BOUNDED_ONE_EVEN_CERTIFIED")


if __name__=="__main__":
    check()
