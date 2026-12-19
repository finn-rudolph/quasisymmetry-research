"""Finite Sturm and tridiagonal tests for spatial return, with rational inputs.

Full speed starts from P5 and regularity of two earlier coefficients.
At the fifth shape only the linear response to one pole is needed.
The other six boxes test the geometric lemma alone.
"""
import io
import traceback
from contextlib import redirect_stdout

from flint import fmpq, arb, ctx
import sympy as sp

from eliminate import R, v, u, reduce_by, strip, transform
from regular import Regular, pole_test


def ball(z):
    z = sp.Rational(z)
    return arb(fmpq(int(z.p), int(z.q)))


def interval(a, b):
    a,b = sp.Rational(a),sp.Rational(b)
    assert a < b
    return ball((a+b)/2) + arb(0,ball((b-a)/2))


def ev(f, z):
    p = arb(0)
    for c in sp.Poly(f,u).all_coeffs():
        p = p*z + ball(c)
    return p


def check_recurrence():
    j, r, a, b = sp.symbols("j r a b")
    ap, bp = (a+b)/2, (a-b)/2
    # a = sqrt(A+Delta)/omega, b = sqrt(A-Delta)/omega
    h, g = (a**2+b**2)/2, a*b
    diag = 2*j-ap**2/(j-1+r)-bp**2/(j+1+r)-bp**2/(j-1-r)-ap**2/(j+1-r)
    target = 2*j*(1-(h*(j*j-1-r**2)-2*r*g)/((j*j-1-r**2)**2-4*r**2))
    assert sp.cancel(diag-target) == 0
    off = ap*bp*(1/(j+1+r)+1/(j+1-r))
    assert sp.cancel(off**2-(h**2-g**2)*(j+1)**2/((j+1)**2-r**2)**2) == 0
    # The sign of alpha, not its absolute value, enters the diagonal.
    print("Jacobi diagonal and off-diagonal verified.")


def exclude(rr, h, k, e, cap=20):
    """rr = r^2, h = A/omega^2, k = r/omega^2, e = (A^2-1)/omega^4."""
    assert rr >= 0 and h > 0 and e > 0
    assert rr < 9 and not rr.contains(1)
    def diag(j):
        t = j*j-1-rr
        return 2*j*(1-(h*t-2*k)/(t*t-4*rr))
    def sq(j):
        return e*(j+1)**2/((j+1)**2-rr)**2
    # b_j and b_{j-2} are the two preceding leading determinants,
    # for the submatrix starting at angular index 2.
    b, prev = arb(1),arb(0)
    for j in range(2,cap+1,2):
        d, down, up = diag(j),sq(j-2),sq(j)
        gap = d*d-2*(down+up)
        if ((j-1)**2 > rr and d > 0 and gap > 0
            and b*b-down*prev*prev > 0):
            diff = b*b-down*prev*prev
            print("  excluded J",j,"tail gap at least",gap.lower().str(7),
                  "determinant gap at least",diff.lower().str(7))
            return j
        b,prev = d*b-down*prev, b
    raise AssertionError(("tail test did not decide",rr,h,k,e))


def controls():
    # X31 pressure_fourth_candidate_cert, X158 sharpness, X164 slope.
    # The last four inputs tabulate omega^2 rather than omega.
    for name, a,r,w,sq in [
        ("half particular", ("1.104","1.105"), (".464",".465"), (".1503",".1504"),False),
        ("half cubic", ("2.0514","2.0515"), ("1.1700","1.1701"), (".2231",".2232"),False),
        ("pp0 particular 1", ("1.00133","1.00134"), (".24605",".24606"), ("52.867","52.868"),True),
        ("pp0 particular 2", ("4.7379","4.7380"), (".4814",".4816"), (".2827",".2828"),True),
        ("pp0 quadratic 1", ("1.00393","1.00394"), (".2431",".2432"), ("33.682","33.683"),True),
        ("pp0 quadratic 2", ("4.8644","4.8645"), (".3912",".3914"), (".4753",".4754"),True)]:
        print(name, "A",a,"r",r,"omega^2" if sq else "omega",w)
        A,r,w = (interval(*z) for z in (a,r,w))
        if not sq:
            w = w*w
        exclude(r*r,A/w,r/w,(A*A-1)/(w*w))


def certify_linear(p,q,lin):
    """Check that the candidate linear subresultant belongs to (p,q).

    Append coefficient rows for degrees 11 down to 2 to the row for j=0
    or 1. The two determinants are the image of the same cofactor vector.
    Both determinants are checked as polynomial identities in u.
    """
    polys = ([(p,i) for i in range(6)]+[(q,i) for i in range(5)])
    cols = [[sp.Poly(term,v).nth(j-i) if j>=i else 0 for j in range(12)]
            for term,i in polys]
    for j in (0,1):
        cand = sp.Poly(lin,v).nth(j)
        assert sp.degree(cand,u) <= 71
        mat = sp.Matrix([[col[k] for col in cols] for k in (j,*range(2,12))])
        det = mat.det(method='domain-ge')
        if j == 0:
            sign = 1 if sp.expand(det-cand) == 0 else -1
        assert sp.expand(sign*det-cand) == 0
    print("  verified degree-one subresultant by two 11 by 11 minors.")


def branch(d, i):
    print("full speed",("particular","quadratic")[i])
    val = (d.n*(1-2*d.A*d.I**2)/4 if i else d.O)
    fs = []
    for z in (d.y3, d.d4, d.y4):
        t = transform(d,d.replace(z,{"V":val}))
        fs.append(reduce_by(t,fs))
    F,D,J = fs
    for name,h in zip("FDJ",fs):
        print(name, "=", h)
    lin, c0 = sp.Poly(J,R).all_coeffs()
    assert c0 == 12*u**2*v**2-12*u*v+8*u+12
    # This is 12*(uv-1/2)^2+9+8u. A solution must have lin != 0.
    p,q = (strip(sp.resultant(J,f,R)) for f in (F,D))
    assert [(sp.degree(f,v),sp.degree(f,u)) for f in (p,q)] == [(6,6),(7,7)]
    a0 = {u:sp.Rational(3,8)}
    assert sp.gcd(p.subs(a0),q.subs(a0)) == 1
    seq = sp.subresultants(p,q,v)
    assert sp.degree(seq[-2],v) == 1
    certify_linear(p,q,seq[-2])
    a,b = sp.Poly(seq[-2],v).all_coeffs()
    t = strip(sp.resultant(p,q,v))
    assert strip(seq[-1]) in (t,-t)
    div6 = (576*u**6-2112*u**5+5536*u**4-2688*u**3+1440*u**2-216*u+81 if not i else
            2304*u**6+1056*u**5-176*u**4+528*u**3+540*u**2-108*u+81)
    assert sp.Poly(div6,u).count_roots(0,sp.oo)==0
    f,rem = sp.div(t, (8*u-3)*div6**4, u, domain=sp.QQ)
    assert not rem and sp.degree(f,u) == 20+i
    f = sp.Poly(f,u,domain=sp.QQ).primitive()[1].as_expr()
    print("  remaining polynomial =",f)
    assert sp.gcd(a,f) == 1
    r = sp.rem(-b*sp.invert(a,f,u),f,u)
    assert sp.rem(a*r+b,f,u) == 0
    z = sp.Poly(f,u)
    roots = z.intervals(inf=0,eps=sp.Rational(1,10**85))
    count = z.count_roots(0,sp.oo)
    assert len(roots) == count == 5-i
    print("  total positive roots",count)
    last = 0
    possible = 0
    for (lo,hi),m in roots:
        assert m == 1 and last < lo < hi and z.eval(lo)*z.eval(hi) < 0
        last = hi
        x = interval(lo,hi)
        y = ev(r,x)
        assert not y.contains(0)
        def val(h):
            return sum((ball(c)*x**j*y**k for (j,k),c in sp.Poly(h,u,v).terms()),arb(0))
        c = val(lin)
        assert not c.contains(0)
        w = -val(c0)/c
        print("  u",x.str(12),"v",y.str(12),"R",w.str(12))
        if w < 1:
            continue
        assert w > 1
        possible += 1
        # omega^2 = v^2 A u. No roots or transcendental constants needed.
        rr = 1/(y*y*w)
        h = 1/(y*y*x)
        k = 1/(y**3*w*x)
        e = (w-1)/(y**4*w*x*x)
        exclude(rr,h,k,e)
    assert possible == i+1


if __name__ == "__main__":
    try:
        if not __debug__:
            raise RuntimeError("Run with assertions enabled")
        ctx.prec = 512
        check_recurrence()
        controls()
        pole_test()
        with redirect_stdout(io.StringIO()):
            d = Regular(1)
            d.complete3()
            d.complete4()
        for h in (0,1):
            branch(d,h)
        print("PASS. All positive candidates tested. Only a pole response needed at shape five.")
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
