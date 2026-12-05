"""Print exact terminal polynomials on a built-in or user-supplied axis chart."""
import argparse
from runpy import run_path

from boozer import AxisRing, Geometry, Sources, UPPER, ellipse


def laurent():
    """k=t, t'=t, nu=1, sigma=0; Riccati sets the spin."""
    r=AxisRing(["L","t"])
    L,t=r.g["L"],r.g["t"]
    r.rules=[L*t-1]
    r.derivatives.update(t=t,L=-L)
    r.k,r.ki,r.nu,r.ni,r.sigma=t,L,r.one,r.one,r.zero
    r.tau=r.g["I2"]-(t**2+L**2)/2
    return r


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chart",help="g0, double, laurent, or a Python file defining make_axis()")
    parser.add_argument("--level",type=int,choices=range(3,7),default=6)
    parser.add_argument("--offset",action="store_true",help="set the level-six upper constants to zero")
    parser.add_argument("--sizes",action="store_true",help="give term counts in place of full polynomials")
    args=parser.parse_args()
    charts={"g0":lambda:ellipse(1),"double":lambda:ellipse(2),"laurent":laurent}
    if args.chart in charts:
        r=charts[args.chart]()
    else:
        r=run_path(args.chart)["make_axis"]()
    field=Geometry(r,Sources(r,{nm:0 for nm in UPPER} if args.offset else None))
    field.first()
    for m in range(2,args.level):
        rows=field.level(m)
    for name,p in rows.items():
        print(name,len(p) if args.sizes else p)
