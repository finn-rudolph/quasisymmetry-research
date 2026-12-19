"""Test a disk frame with Gram matrix, on the four real moving P5 branches.

Run from the root with SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/conic.py
Arclength, signed n. X87 supplies the source polynomials and elementary
pairings. X151 supplies Laurent coefficient extraction and unit pivots.
"""
from flint import fmpq_mpoly_ctx, fmpq
from swarm.X87.boozer import AxisRing, Geometry, Sources, PROFILES, series
from swarm.X151.ellipse_direct import Family
import sympy as sp
import traceback

pairs = ["U", "V", "a2", "b2", "a4", "b4"]


def conic_ring(a):
    assert a in (1, 2)
    r = AxisRing(["w", "L", "omi", "k", "om", "A"] + pairs)
    w, L, oi, k, om, A = [r.g[s] for s in r.names[:6]]
    r.rules = [w*w-om**2*(2*A-k*k-L*L), L*k-1, oi*om-1]
    r.derivatives.update(w=om**2*(-k+L**3), k=w, L=-L**2*w)
    r.k, r.ki, r.nu, r.ni = k, L, a*om, oi/a
    r.sigma = L*w*oi
    r.tau = r.g["I2"]+(1-a)*om*A-om*L**2
    return r


def sources(r, a):
    """Use a common ring. Specialize only to genuine branches below.

    Extra pairs at degree a+1, index 3-a, have frequency 2*om.
    Free transform jets and arbitrary pairs coexist only as symbols.
    """
    s = Sources(r, {"c03": 0})
    xi, eta = r.k**2-r.g["A"], -r.k*r.g["w"]*r.g["omi"]
    assert r.red(xi**2+eta**2+1-r.g["A"]**2) == 0
    for degree, index, left, right in [(a+1, 3-a, "U", "V"),
                                        (4, 2, "a2", "b2"), (4, 4, "a4", "b4")]:
        p, q = r.g[left], r.g[right]
        for j in range(a*index//2):
            p, q = r.red(xi*p-eta*q), r.red(eta*p+xi*q)
        x, y = r.one, r.zero
        for j in range(index):
            x, y = r.u*x-r.v*y, r.u*y+r.v*x
        wave = r.red((x*p+y*q)*r.q**((degree-index)//2))
        assert not r.red(r.D(wave)+r.nu*r.angle(wave))
        if degree % 2 == 0:
            assert not r.mean(wave, degree)
        s.beta[degree] += wave
    s.betaS = {d: series(r, s.beta, s.S, d) for d in range(5)}
    return s


class Gram(Geometry):
    """Area coordinates along the linear disk, then the unit tangent."""
    def __init__(self, r, src, a):
        super().__init__(r, src)
        self.V[1] = r.u, r.v, r.zero
        self.A = 2*r.g["A"]-r.k**2
        self.B = r.k*r.g["w"]*r.g["omi"]
        self.C = r.k**2
        self.alpha = r.g["I2"]+(1-a)*r.g["A"]*r.g["om"]
        assert r.red(self.A*self.C-self.B**2) == 1

    def xs(self, d):
        r = self.r
        if d == 0:
            return r.zero, r.zero, r.one
        x, y, t = self.V.get(d, self.zero_vec)
        a, b, c = self.A, self.B, self.C
        h, om = self.alpha, r.g["om"]
        return (r.red(r.D(x)+om*y-h*(b*x+c*y)+c*t),
                r.red(r.D(y)-om*x+h*(a*x+b*y)-b*t),
                r.red(r.D(t)-x))

    def dot(self, v, w):
        x, y, t = v
        i, j, l = w
        return self.r.red((self.A*x+self.B*y)*i+(self.B*x+self.C*y)*j+t*l)

    def level(self, m):
        """Use the dual obstruction without reinserting the last free shape."""
        r = self.r
        t = -self.E1(m)/m
        self.V[m] = r.zero, r.zero, t
        x = self.E3(m)/2
        self.V[m] = x, r.zero, t
        y = -self.E4(m-1).integral(r.idx["v"])
        self.V[m] = x, y, t
        assert not any([self.E1(m), self.E3(m), self.E4(m-1)])
        c = self.projected(m+1)
        z = [r.coeff(c, m-1-i, i) for i in range(m)]
        if m == 5:
            self.before_solve = z
        p = r.g["w"]*r.ki-r.nu*r.sigma
        out = {f"C{m}{j}": z[j] for j in range(2, m)}
        out[f"Q{m}"] = r.red((m-1)*r.nu*z[0]+r.D(z[1])-2*p*z[1])
        if m < 5:
            f = r.red(z[1]*r.ni*r.ki**2*fmpq(m+1, m*(m-1)))
            self.V[m] = x, y+f*r.u**m, t
        return out


class Branch(Family):
    """Use X151's Laurent reductions with amplitudes present from the start."""
    def __init__(self, a):
        self.mult = a
        self.r = r = conic_ring(a)
        src = sources(r, a)
        self.geo = Gram(r, src, a)
        self.standard = Geometry(r, src)
        self.geo.first()
        self.standard.first()
        self.names = ["Ai", "omi", "A", "om"] + PROFILES + pairs
        self.ctx = c = fmpq_mpoly_ctx.get(self.names)
        self.g = g = dict(zip(self.names, c.gens()))
        self.idx = {t:i for i,t in enumerate(self.names)}
        self.rules = [g["Ai"]*g["A"]-1, g["omi"]*g["om"]-1]
        self.Z, self.U = c.constant(0), c.constant(1)
        self.sub = dict(g)
        self.eqs, self.raw, self.moves = {}, {}, []

    def add(self, m, keep=None):
        super().add(m, keep)
        # Compare before all pivots. Never assume earlier rows vanish here.
        for nm, f in self.standard.level(m).items():
            assert self.collect(nm, f) == {k:y for k,y in self.raw.items() if k[0] == nm}
        if m == 5 and self.mult == 1:
            # Only five coefficients of the unsolved c1 enter the two Q5 slots.
            z = self.geo.before_solve
            slots = {key: value for i in (0, 1)
                     for key, value in self.collect(i, z[i]).items()}
            om, a = self.g["om"], self.g["A"]
            for j in (-4, 0):
                def odd(t):
                    return slots.get((1, t, 1), self.Z)
                diff = om**2*(2*(j+1)*a*odd(j+1)-j*odd(j-1)-(j+2)*odd(j+3))
                q = self.red(4*om*slots.get((0, j, 0), self.Z)+diff)
                assert q == self.raw["Q5", j, 0]
            print("Q5[-4,0] and Q5[0,0] agree with the undifferentiated projections")
        if m < 5:
            x, y, t = self.geo.V[m]
            r = self.r
            ref = self.standard.V[m]
            assert (r.red(x*r.ki), r.red(r.k*(y+r.sigma*x)), t) == ref
        print("identical to Frenet, level", m, flush=True)

    def lower(self):
        self.add(2)
        self.add(3)
        common = [("Q2",1,1,"b11"), ("C32",1,1,"c21"), ("Q2",2,0,"b02")]
        table = {
            1: [("Q3",-2,0,"b20"), ("C32",2,0,"j2"), ("Q3",2,0,"c12"),
                ("Q2",0,0,"pp"), ("C32",0,0,"I4"), ("Q3",0,0,"c30")],
            2: [("C32",2,0,"j2"), ("Q3",2,0,"c12"), ("Q2",-2,0,"b20"),
                ("Q2",0,0,"pp"), ("Q3",-2,0,"c30"), ("C32",0,0,"I4")]
        }
        for nm, j, l, name in common+table[self.mult]:
            self.pivot((nm,j,l),name)
        self.add(4)
        for nm, j, l, name in [("C43",0,0,"e13"), ("C42",1,1,"e31"),
                               ("C43",1,1,"e04"), ("C42",2,0,"e22"),
                               ("Q4",2,0,"e40"), ("Q4",0,0,"pp2")]:
            self.pivot((nm,j,l),name)


def build(a):
    b = Branch(a)
    b.lower()
    b.add(5)
    assert len(b.moves) == 15
    for key, f in b.raw.items():
        assert b.replace(f, b.sub) == b.eqs.get(key, b.Z)
    print("Both frames, all Laurent coefficients rechecked after 15 lower pivots:", len(b.raw))
    return b


A, x, r = sp.symbols("A x r")


def scale(b, f):
    """Primitive part after extracting nonzero powers. See conics.md."""
    f = b.red(f)
    allowed = {"A", "Ai", "om", "omi", "I2"}
    assert all(n in allowed or d <= 0 for n, d in zip(b.names, f.degrees()))
    assert f
    terms = {}
    for m, c in f.to_dict().items():
        exponent = m[2]-m[0], m[3]-m[1], m[b.idx["I2"]]
        assert exponent not in terms
        terms[exponent] = sp.Rational(int(c.p), int(c.q))
    lo = min(i for i, j, l in terms)
    low = min(j for i, j, l in terms)
    base = min(j+l for i, j, l in terms)
    assert all((j+l-base) % 2 == 0 for i, j, l in terms)
    # Full speed: x=I2^2, r=om/I2. Half speed: x=om^2, r=I2/om-A.
    expr = sum(c*A**(i-lo)*x**((j+l-base)//2) *
               (r**(j-low) if b.mult == 1 else (A+r)**l)
               for (i, j, l), c in terms.items())
    return sp.Poly(expr, A, x, r, domain=sp.QQ).primitive()[1].as_expr()


def reduce_by(f, basis):
    q, rem = sp.reduced(f, basis, A, x, r, order="grevlex", domain=sp.QQ)
    assert sp.expand(f-rem-sum(p*g for p, g in zip(q, basis))) == 0
    return rem


def full():
    b = build(1)
    g, h = b.g, b.coefficient
    om, i, a, ai = (g[n] for n in ("om", "I2", "A", "Ai"))
    assert h("Q3", 1, 1) == -4*g["U"]
    V0 = om*(1-2*a*i**2)/4
    assert b.sub["j2"] == V0-g["V"]
    # X31's second left vector with the fourth-harmonic response removed.
    H = h("Q5", -4)
    L = (h("Q5", 0) - 2*om*h("C52", 0) + 4*a*om*h("C52", 2)/3
         - 4*a*om**2*h("C53", 1, 1) + 8*(3*a**2+1)*om*h("C52", 4)/3)
    print("Full speed. U = 0 and j2 + V =", V0)
    # X151's scaling and small resultant strategy. The same test applies twice.
    from flint import fmpq_poly
    ctx = fmpq_mpoly_ctx.get(("R", "v", "u"))
    R, v, u = ctx.gens()

    def strip(p):
        assert p
        for z in (u, v, R, R-1):
            while True:
                q, rem = divmod(p, z)
                if rem:
                    break
                p = q
        return p/p.leading_coefficient()

    def convert(p):
        # R = A^2, u = A x, v = r/A.
        terms = sp.Poly(p, A, x, r, domain=sp.QQ).terms()
        d = min(a-l+j for (a,l,j),cc in terms)
        assert all((a-l+j-d)%2 == 0 for (a,l,j),cc in terms)
        raw = {((a-l+j-d)//2,j,l): fmpq(int(cc.p), int(cc.q))
               for (a,l,j),cc in terms}
        assert len(raw) == len(terms)
        return strip(ctx.from_dict(raw))

    def res(f, g, j):
        assert min(f.degrees()[j], g.degrees()[j]) > 0
        out = strip(f.resultant(g, j))
        print("  Sylvester size", f.degrees()[j]+g.degrees()[j],
              "remaining degrees", out.degrees())
        return out

    def univariate(p):
        t = [0]*(int(p.degrees()[2])+1)
        for (i, j, l), c in p.to_dict().items():
            assert i == j == 0
            t[l] = c
        return fmpq_poly(t)

    for name, value in [("particular", b.Z), ("quadratic", V0)]:
        print("Full, " + name)
        def specialize(f):
            return b.replace(f, {"U": b.Z, "V": value})
        assert specialize(h("Q4",-2)).subs({"I2": 0}) == (a-ai)*om**4+3*om**2/2
        # This positive expression rules out I2=0 before scaling.
        inputs = [h("Q4",-4), h("C42",0), H, L]
        p, q, e, y = [scale(b, specialize(f)) for f in inputs]
        e = reduce_by(e, [p, q])
        y = reduce_by(y, [p, q, e])
        F, D, J, B = [convert(f) for f in (p, q, e, y)]
        print("  Scaled F, D, H, L terms", *(len(f) for f in (F, D, J, B)))
        fj, fd, jb = res(F,J,0), res(F,D,0), res(J,B,0)
        left = univariate(res(fj,fd,1))
        right = univariate(res(fj,jb,1))
        d, s, t = left.xgcd(right)
        assert d == 1 and s*left+t*right == 1
        print("  Degrees", left.degree(), right.degree(), "checked Bezout gcd", d)
        # Negative test. Two tempting replacements add nothing after F,D,H.
        for key in [("Q5",-2), ("C52",-2)]:
            assert not reduce_by(scale(b, specialize(h(*key))), [p,q,e])
        print("  Q5[-2,0] and C52[-2,0] reduce to zero modulo F,D,H")


def half():
    b = build(2)
    g, h = b.g, b.coefficient
    om, a, i = (g[n] for n in ("om", "A", "I2"))
    assert h("C43", 2) == -2*g["U"]/15
    B = h("C52", 4)-(5*a**2+1)*h("C52", 8)
    # No V dependence and no quartic amplitude or other upper profile remains.
    S = A*(r**2+13)-10*r
    Sx = a*(i-a*om)**2+13*a*om**2-10*(i-a*om)*om
    assert b.red(B.subs({"U":0})+2*om**3*(Sx-2)/3) == 0
    print("Half speed. U = 0. Projection = -2 om^3 (S om^2 - 2)/3")
    q4 = h("Q4",-2).subs({"U":0})
    c42 = h("C42",0).subs({"U":0})
    assert q4.derivative("V") == -8*om/5
    assert c42.derivative("V") == -16*a/15
    # Eliminate V without choosing a branch. V*j2=0 by transport.
    raw = [h("Q3",0).subs({"U":0}), 3*om*c42-2*a*q4, b.sub["j2"]*q4.subs({"V":0})]

    def project(f):
        p = scale(b, f)
        degree = sp.degree(p,x)
        v = sp.Poly(sp.cancel(S**degree * p.subs(x,2/S)), A, r, domain=sp.QQ)
        assert v
        for unit in (A, A-1, A+1, S):
            while True:
                q, rem = v.div(sp.Poly(unit, A, r, domain=sp.QQ))
                if rem:
                    break
                v = q
        return v.primitive()[1].as_expr()

    f, g, h0 = [project(t) for t in raw]
    print("  Bidegrees", *(sp.Poly(p,A,r).degree_list() for p in (f,g,h0)))
    left, right = [sp.Poly(sp.resultant(f,p,r), A, domain=sp.QQ) for p in (g,h0)]
    s, t, d = sp.gcdex(left, right)
    assert s*left+t*right == d
    assert d == sp.Poly(A**2*(A-1)**2*(A+1)**2*(A**2+sp.Rational(25,36)), A, domain=sp.QQ)
    print("  Degrees", left.degree(), right.degree(), "checked Bezout gcd", sp.factor(d.as_expr()))


if __name__ == "__main__":
    try:
        if not __debug__:
            raise RuntimeError("Run with assertions enabled")
        full()
        half()
        print("PASS. Conic tests for both speeds, including quadratic and cubic transport.")
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
