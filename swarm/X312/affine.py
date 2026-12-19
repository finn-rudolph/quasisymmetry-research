"""V chart in both frames. Exclude all moving affine data using six V rows.

SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/affine.py
"""
from swarm.X157.disk import Disk
from gram import Affine
import traceback
import sympy as sp
from math import prod


def compare(r):
    a = Disk("V", 4, bc=1)
    orig = a.run()
    print("Sheared source lengths", [(k, len(v)) for k, v in orig.items()])
    w, q, R, U, b = r.get("w q R U b")
    X = R*w*q
    p = (1+b)*X
    T = (1+b)*R*(2*q-1)/2
    assert not r.red(r.D(X)-X**2-2*T*r.r+r.r**2)
    assert not r.red(r.D(r.K)-2*r.K*(p-X))
    assert not r.red(p*p+T*T-(1+b)**2*R**2/4)
    env = {**r.g, "d": r.zero, "H31": r.zero, "K": r.K, "r": r.r, "X": X, "s": -X}
    for l, z in [("p", p), ("t", T)]:
        for i in range(10):
            env[l+str(i)] = z
            z = r.D(z)
    data = [env.get(n, r.zero) for n in a.names]
    raw = {}
    for k, z in orig.items():
        assert all(not d or n in env for d, n in zip(z.degrees(), a.names))
        raw[k] = r.red(z.compose(*data))

    # Substitute z = y + t x in the entire solved residual. At the final
    # order these combinations vanish regardless of previous solves.
    t, D = -X, r.D
    out = {(2, 0): raw[2, 0]}
    C = raw[3, 2]
    out[3, 2] = C
    out[3, 0] = r.red(raw[3, 0]+t*t*C+D(t*C)-2*p*t*C)
    C, N = raw[4, 2], raw[4, 3]
    out[4, 3] = N
    out[4, 2] = r.red(C+3*t*N)
    d1 = 2*t*C+3*t**2*N
    out[4, 0] = r.red(raw[4, 0]+t*t*C+t**3*N+(D(d1)-2*p*d1)/3)
    print("Fixed-disk sizes", [(k, len(z)) for k, z in r.rows.items()])
    for k in [(2, 0), (3, 0), (3, 2)]:
        assert out[k] == r.rows[k]
    print("Rows two and three agree as polynomials before imposing the lower equations.")
    return out


def bezout(p, q, x):
    f, h = (sp.Poly(z, x, domain=sp.QQ) for z in (p, q))
    s, t, d = sp.gcdex(f, h)
    assert d == s*f+t*h
    print("  degrees", f.degree(), h.degree(), "checked gcd", d.as_expr())
    return d.as_expr()


def test():
    r = Affine()
    r.run()
    v = compare(r)
    w, q, R, U, b, I, P, e, j, H40, H22, H13, H32 = r.get("w q R U b I P e j H40 H22 H13 H32")
    # I denotes the shifted current after the first substitution.
    H = I+(1+b)*R/2
    p = 2*H + R*(1-b*b-b*e-b-3*e/2)
    V = 3-2*b-2*e
    assert r.sub(v[2, 0], I=H) == 2*(p-P)+2*R*q*(1+b)*(R*I**2-V-w*R*j)
    print("R20 fixes P. For b != -1 it also gives j=0 and R i^2 = 3-2b-2e.")

    def cf(z, i, l=0):
        return r.coeff(z, w=i, q=l)

    z = r.sub(v[3, 0], b=-1, P=2*I+(2-e)*R/2)
    assert cf(z, 1, 1) == R**2*j*(2*e-3)
    assert cf(z, 1, 2) == 2*R**2*j*(2*e-5)
    assert cf(z, 0, 1) == -2*R*(R*I**2+2*e-5)
    print("The projected R30 gives the same conclusions at b = -1.")

    def reduce_i(z):
        d = max(0, z.degrees()[r.idx["I"]])
        return r.red(sum((r.coeff(z, I=i)*I**(i % 2)*(V*U)**(i//2)
                          for i in range(d+1)), r.zero))

    def apply(z):
        return reduce_i(r.sub(z, j=0, P=p, I=H))

    R30, R32 = apply(v[3, 0]), apply(v[3, 2])
    assert cf(R30, 2) == 12*U*H40
    assert cf(R32, 1) == 6*H13
    assert cf(R32, 2) == -U*(e-4*H22)/2
    extra = dict(H13=0, H22=e/4, H40=0, H50=0)
    # H50 follows from the extremum, as in the actual hypotheses of 13.
    B = r.sub(R32, **extra)
    assert B.derivative("P1") == r.one/2 and B == cf(B, 0)
    sol = r.g["P1"]-2*B
    assert not r.sub(B, P1=sol)
    c = -(6*b*b*e-12*b*b+6*b*e*e-4*b*e-16*b+12*e*e-36*e+24)/16
    L = 3*(b+e-2)**2+b*(3*(b+e)-2)
    assert r.sub(R30, **extra) == 8*(I-c*R)+2*q*R*(b+1)*L
    print("H40=H13=0, H22=e/4, solve P1 and i. Remaining equation (b+1)L=0.")

    def on_c32(z):
        return reduce_i(r.sub(apply(z), P1=sol, **extra))

    # A shift of the free third coefficient proportional to R32 makes
    # off-equation fourth rows differ. Compare only after that row.
    for k in [(4, 0), (4, 2), (4, 3)]:
        assert not on_c32(v[k]-r.rows[k])
    print("All fourth projections agree after R32 and the displayed lower substitutions.")

    def use(z):
        return r.sub(on_c32(z), I=c*R)

    assert cf(use(v[4, 2]), 2) == 6*H32*U
    W = r.sub(use(v[4, 0]), H32=0)
    sy = dict(zip(r.names, sp.symbols(" ".join(r.names))))
    def expr(t):
        return sum((sp.Rational(int(a.p), int(a.q))*prod(x**i for x, i in zip(sy.values(), m) if i)
                    for m, a in t.to_dict().items()), sp.S.Zero)

    # The necessary expressions can also be formed from the fixed-disk
    # recurrence alone. R43 is used in changing the original projections.
    g = sy["e"]
    z = r.sub(W, b=-1)
    f0, f1 = (sp.factor(expr(cf(z, 0, j))/sy["R"]) for j in (0, 1))
    print("b = -1", f0, f1)
    assert bezout(f0, f1, g) == 1

    s = sp.Symbol("s")
    bt = -3*(s-2)**2/(3*s-2)
    def sub(z):
        return sp.factor(expr(z).subs({sy["b"]: bt, sy["e"]: s-bt}))
    assert not sub(L) and (3*(s-2)**2).subs(s, sp.Rational(2, 3)) != 0
    f0 = sp.factor(sub(cf(W, 0))*(3*s-2)**2/(6*sy["R"]))
    f1 = sp.factor(-sub(cf(W, 0, 1))*(3*s-2)/(8*sy["R"]*(1+bt)))
    print("b != -1", f0, f1)
    assert bezout(f0, f1, s) == s-2
    assert bt.subs(s, 2) == 0
    print("PASS. No moving affine V branch, with arbitrary real profiles and either sign of the slope.")


if __name__ == "__main__":
    try:
        if not __debug__:
            raise RuntimeError("Run with assertions enabled")
        test()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

