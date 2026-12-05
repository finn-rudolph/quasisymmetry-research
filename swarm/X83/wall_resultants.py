"""Eliminate on a rational three-coordinate chart with B varying. Arithmetic over Q."""
from flint import fmpz_mpoly_ctx
import sympy as sp

def check(var, field, base, guard, *, show=False):
    names=tuple(map(str,var))
    ctx=fmpz_mpoly_ctx.get(names)
    B,z,y=ctx.gens()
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
    base=[strip(aspoly(f)) for f in base if f!=0]
    print("chart variables",names,"base degrees",[f.degrees() for f in base],flush=True)
    # For any solution, every pair of the differential consequences has
    # zero resultant in z. GCD over Q[B,y] is necessary for a common root
    # over an extension of Q(B), since this gives the gcd in Q(B)[y] up to a unit.
    # We use exact bivariate Bézout over Q(B) in this projection.
    cur=base[0]
    test=base[1:]
    ans=ctx.constant(0)
    for i in range(1,6):
        if not test:
            cur=D(cur)
            test=[cur]
        f=test.pop(0)
        R=base[0].resultant(f,1)
        print("pair",i,"rhs degrees",f.degrees(),"resultant degrees",R.degrees(),flush=True)
        if not R: continue
        ans=strip(ans.gcd(R))
        print("projected gcd degrees", ans.degrees(),flush=True)
        if ans.degrees()[2]==0:
            print("nonzero projected polynomial in B alone; no solution with B varying")
            return
        if i>=2: print("projected factors",[(g.degrees(),e,str(g)[:160]) for g,e in ans.factor()[1]],flush=True)
    print("NO ANSWER: surviving projected factors"); raise SystemExit(3)
