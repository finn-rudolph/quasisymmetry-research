"""Exact final full-speed arithmetic starting from regular.py."""
import io
import traceback
from contextlib import redirect_stdout

import sympy as s
from regular import Regular

R,v,u = s.symbols("R v u")


def strip(p):
    z = s.Poly(s.expand(p), R,v,u, domain=s.QQ)
    assert z
    for term in (R, R-1, v, u):
        h = s.Poly(term,R,v,u,domain=s.QQ)
        while True:
            q,rem = z.div(h)
            if rem:
                break
            z = q
    return z.primitive()[1].as_expr()


def transform(d,f):
    """Use R=A^2, u=A I^2, v=om/(A I)."""
    f = d.reduce(f)
    assert all(n in "A Ai om omi I2".split() or k <= 0 for n,k in zip(d.names,f.degrees()))
    assert f
    out = {}
    for powers,c in f.to_dict().items():
        def get(n):
            return powers[d.names[n]]
        i = get("A")-get("Ai")
        j = get("om")-get("omi")
        l = get("I2")
        key = 2*i+j-l,j,j+l
        assert key not in out
        out[key] = s.Rational(int(c.p),int(c.q))
    a,b,c = [min(z) for z in zip(*out)]
    assert all((i-a)%4 == (j-c)%2 == 0 for i,h,j in out)
    return strip(sum(cc*R**((i-a)//4)*v**(h-b)*u**((j-c)//2)
                     for (i,h,j),cc in out.items()))


def reduce_by(f, terms, variables=(R,v,u), order="grevlex"):
    if not terms:
        return strip(f)
    q,r = s.reduced(f, terms, *variables, order=order, domain=s.QQ)
    assert not s.expand(f-r-sum(a*b for a,b in zip(q,terms)))
    return strip(r)


def init():
    d = Regular(1)
    with redirect_stdout(io.StringIO()):
        d.run()
    return d


def equations(d,i):
    val = (d.n*(1-2*d.A*d.I**2)/4 if i else d.O)
    return tuple(transform(d,d.replace(f,{"V":val})) for f in (d.y3,d.d4,d.y4,d.top))


def desc(f):
    p = s.Poly(f,R,v,u)
    return p.degree_list(),len(p.terms())


def explore():
    d = init()
    for i in (0,1):
        pp = equations(d,i)
        print("branch",i, "raw", *(desc(f) for f in pp))
        out = []
        for f in pp:
            h = reduce_by(f,out)
            out.append(h)
            print("  lowered", desc(h), s.factor(h))
        F,D,J,L = out
        p,q = (strip(s.resultant(F,h,R)) for h in (J,D))
        print("Proj",desc(p),desc(q))
        t = strip(s.resultant(p,q,v))
        print("last",desc(t))
        for f,k in s.factor_list(t)[1]:
            z = s.Poly(f,u)
            print("  degree",z.degree(), "power",k,"positives",z.count_roots(0,s.oo))


if __name__ == "__main__":
    try:
        if not __debug__:
            raise RuntimeError("Run with assertions enabled")
        explore()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

