"""Eliminate on a rational three-coordinate chart with B varying. Arithmetic over Q."""
from flint import fmpz_mpoly_ctx
import sympy as sp

def check(var, field, equation, guard):
    names=tuple(map(str,var))
    ctx=fmpz_mpoly_ctx.get(names)
    def aspoly(f):
        p=sp.Poly(f,*var).clear_denoms()[1]
        return ctx.from_dict({m:int(c) for m,c in p.terms()})
    den=sp.lcm([sp.denom(sp.cancel(f)) for f in field])
    # Clear one COMMON rational scalar for all velocities.
    vp=[sp.Poly(sp.cancel(den*f),*var) for f in field]
    lc=sp.ilcm(*[int(p.clear_denoms()[0]) for p in vp])
    speeds=[aspoly(lc*p.as_expr()) for p in vp]
    gd=aspoly(guard)
    def strip(f):
        if not f: return f
        f=f.primitive()[1]
        while True:
            g=f.gcd(gd)
            if g.is_constant(): return f
            f=f//g
    def D(f): return strip(sum(s*f.derivative(i) for i,s in enumerate(speeds)))
    equation=strip(aspoly(equation))
    print("chart variables",names,"base degrees",equation.degrees(),flush=True)
    # In Q(B)[last variable] this gcd, computed over Z[B,last variable],
    # differs from the univariate gcd only by a unit. B is transcendental.
    current=equation
    projected=ctx.constant(0)
    for order in (1,2):
        current=D(current)
        resultant=equation.resultant(current,1)
        assert resultant
        print("pair",order,"rhs degrees",current.degrees(),"resultant degrees",resultant.degrees(),flush=True)
        projected=strip(projected.gcd(resultant))
        print("projected gcd degrees",projected.degrees(),flush=True)
    if not projected or projected.degrees()[1:]!=(0,0):
        print("NO ANSWER: projected gcd depends on a remaining variable")
        raise SystemExit(3)
    print("nonzero projected polynomial in B alone:",projected)
