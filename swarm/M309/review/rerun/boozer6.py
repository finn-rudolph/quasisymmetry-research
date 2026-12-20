"""M309 copy of swarm/X87/boozer.py with STRENGTH[6] (b_6 = h60..h06) added; nothing else changed.

Direct E1--E5 exporter, extending the X85 referee's indep_rows.py.

The coefficient algebra is supplied by the caller. It may be a differential
Laurent ring or a finite algebraic extension with a specified normal form.
The only geometric inputs are kappa, its inverse, sigma, torsion, nu and
its inverse. No M23, X31 or X28 code is used.
"""
from math import prod

import sympy as sp
from flint import Ordering, fmpq, fmpq_mpoly_ctx


STRENGTH = {
    2: "b20 b11 b02".split(), 3: "c30 c21 c12 c03".split(),
    4: "e40 e31 e22 e13 e04".split(), 5: "g50 g41 g32 g23 g14 g05".split(),
    6: "h60 h51 h42 h33 h24 h15 h06".split(),   # M309: b_6 added (only change besides this docstring line)
}
PROFILES = sum(STRENGTH.values(), []) + "j2 j4 I2 I4 I6 pp pp2 pp4".split()
UPPER = STRENGTH[5] + ["j4", "I6", "pp4"]  # unused here


class AxisRing:
    """Monic reduction rules in triangular order, and D on generators."""
    def __init__(self, axis_names):
        self.names = axis_names + ["u", "v", "F", "Fp"] + PROFILES
        self.ctx = fmpq_mpoly_ctx.get(self.names, Ordering.lex)
        self.g = dict(zip(self.names, self.ctx.gens()))
        self.idx = {s: i for i, s in enumerate(self.names)}
        self.one, self.zero = self.ctx.constant(1), self.ctx.constant(0)
        self.u, self.v = self.g["u"], self.g["v"]
        self.q = self.u**2 + self.v**2
        self.rules = []
        self.derivatives = {"F": self.g["Fp"]}
        self.last_jets = ["Fp"]

    def red(self, p):
        for rule in self.rules:
            p = divmod(p, rule)[1]
        return p

    def D(self, p):
        if not p:
            return self.zero
        degrees = p.degrees()
        for name in self.last_jets:
            assert degrees[self.idx[name]] <= 0, f"derivative beyond available jet {name}"
        return self.red(sum((p.derivative(self.idx[s]) * val for s, val in self.derivatives.items()
                             if degrees[self.idx[s]] > 0), self.zero))

    def angle(self, p):
        return self.u * p.derivative(self.idx["v"]) - self.v * p.derivative(self.idx["u"])

    def coeff(self, p, i, j):
        iu, iv = self.idx["u"], self.idx["v"]
        out = {}
        for mon, val in p.to_dict().items():
            if mon[iu] == i and mon[iv] == j:
                exp = list(mon)
                exp[iu] = exp[iv] = 0
                out[tuple(exp)] = val
        return self.ctx.from_dict(out)

    def mean(self, p, d):
        """Mean divided by q^(d/2) for a homogeneous form of even degree."""
        def odd_product(m):
            return prod(range(m, 0, -2))
        return self.red(sum((self.coeff(p, d-i, i) * fmpq(odd_product(i-1) * odd_product(d-i-1),
                                                           odd_product(d)) for i in range(0, d+1, 2)),
                            self.zero))

    def primitive(self, p, d):
        mat = sp.zeros(d + 1)
        rhs = [self.coeff(p, d-i, i) for i in range(d+1)]
        for i in range(d + 1):
            if i:
                mat[i-1, i] = i
            if i < d:
                mat[i+1, i] = i-d
        if d % 2 == 0:
            assert self.mean(p, d) == 0
            for i in range(d+1):
                moment = self.mean(self.u**(d-i) * self.v**i, d)
                c = moment.to_dict().get((0,) * len(self.names), fmpq(0))
                mat[d, i] = sp.Rational(int(c.p), int(c.q))
            rhs[d] = self.zero
        inv = mat.inv()
        ans = self.zero
        for i in range(d+1):
            co = sum((fmpq(int(inv[i,j].p), int(inv[i,j].q)) * rhs[j] for j in range(d+1)), self.zero)
            ans += self.u**(d-i) * self.v**i * co
        ans = self.red(ans)
        assert self.red(self.angle(ans)-p) == 0
        return ans

    def check_geometry(self, I2):
        assert self.red(self.k * self.ki - 1) == self.red(self.nu * self.ni - 1) == 0
        assert self.D(self.nu) == 0, "nu must be constant on the orbit"
        for rule in self.rules:
            assert self.D(rule) == 0, "derivation does not descend to the quotient"
        ric = self.D(self.sigma) + self.nu * (1 + self.sigma**2 + self.ki**4)
        assert self.red(ric + 2 * (self.tau - I2) * self.ki**2) == 0, "Riccati equation"


def series(ring, a, b, degree):
    return ring.red(sum((value * b[degree-i] for i, value in a.items() if degree-i in b), ring.zero))


class Sources:
    """Build all profiles from the strength and E5, including G6 and beta4."""
    def __init__(self, r, constants=None):
        c = {nm: r.g[nm] for nm in PROFILES}
        if constants:
            if not set(constants) <= set(c):
                raise ValueError("unknown profile coefficient")
            c.update({nm: r.ctx.constant(v) if isinstance(v, (int, fmpq)) else v for nm, v in constants.items()})
            assert all(r.D(c[nm]) == 0 for nm in constants), "profile coefficient varies along orbit"
        self.constants = c
        r.check_geometry(c["I2"])
        q, z = r.q, r.zero
        B = {0: r.one, 1: r.u}
        for d, names in STRENGTH.items():
            B[d] = sum((c[nm] * r.u**(d-j) * r.v**j for j,nm in enumerate(names)), z)
        B2 = {d: series(r, B, B, d) for d in range(7)}
        inv = {0: r.one}
        for d in range(1,7):
            inv[d] = r.red(-sum((B2[j] * inv[d-j] for j in range(1,d+1)), z))

        self.io = {0: r.nu, 2: c["j2"] * q, 4: c["j4"] * q**2}
        I = {2: c["I2"]*q, 4: c["I4"]*q**2, 6: c["I6"]*q**3}
        Ip = {0: 2*c["I2"], 2: 4*c["I4"]*q, 4: 6*c["I6"]*q**2}
        pp = {0: c["pp"], 2: c["pp2"]*q, 4: c["pp4"]*q**2}
        G, self.Gcoef = {0: r.one}, {}
        S, Gp, beta = {}, {}, {0: z}
        for d in range(7):
            numerator = {i: G.get(i,z) + series(r,self.io,I,i) for i in range(d+1)}
            S[d] = series(r,numerator,inv,d)
            if d > 4:
                continue
            rhs = r.red(series(r,self.io,Ip,d) + series(r,pp,S,d))
            if d % 2 == 0:
                gd = r.red(-r.mean(rhs,d)/(d+2))
                self.Gcoef[d+2] = gd
                G[d+2] = gd*q**(d//2+1)
                Gp[d] = (d+2)*gd*q**(d//2)
                rhs = r.red(rhs+Gp[d])
            old = sum((coef*r.angle(beta[d-i]) for i,coef in self.io.items() if i and d-i in beta), z)
            if d:
                beta[d] = r.primitive(r.red((rhs-old)*r.ni),d)
            assert r.red(old+r.nu*r.angle(beta[d])-rhs) == 0
        self.S, self.beta = S, beta
        self.IS = {d: series(r,I,S,d) for d in range(7)}
        self.GS = {d: series(r,G,S,d) for d in range(7)}
        self.betaS = {d: series(r,beta,S,d) for d in range(5)}


class Geometry:
    """Literal Frenet dot products and Cartesian Jacobian coefficients."""
    def __init__(self, r, sources):
        self.r, self.sources = r, sources
        z = r.zero
        self.zero_vec = (z,z,z)
        self.V = {1: (r.ki*r.u, r.red(r.k*(r.sigma*r.u+r.v)), z)}

    def xs(self, d):
        r = self.r
        if d == 0:
            return r.zero,r.zero,r.one
        X,Y,Z = self.V.get(d,self.zero_vec)
        return (r.red(r.D(X)-r.tau*Y+r.k*Z), r.red(r.D(Y)+r.tau*X),
                r.red(r.D(Z)-r.k*X))

    def xth(self, d):
        return tuple(self.r.angle(p) for p in self.V.get(d,self.zero_vec))

    def Dx(self, d):
        out = list(self.xs(d))
        for i,scale in self.sources.io.items():
            if d-i in self.V:
                for j,p in enumerate(self.xth(d-i)):
                    out[j] += scale*p
        return tuple(self.r.red(y) for y in out)

    def dot(self, a, b):
        return self.r.red(sum((p*x for p,x in zip(a,b)),self.r.zero))

    def E1(self, d):
        r = self.r
        val = sum((i*self.dot(self.Dx(d-i),v) for i,v in self.V.items() if i <= d), r.zero)
        return r.red(val-r.q*self.sources.betaS.get(d-2,r.zero))

    def E2(self, d):
        r = self.r
        val = sum((self.dot(self.Dx(d-i),self.xth(i)) for i in self.V if i <= d), r.zero)
        return r.red(val-self.sources.IS[d])

    def E3(self, d):
        r = self.r
        val = sum((self.dot(self.Dx(d-i),self.xs(i)) for i in range(d+1)), r.zero)
        return r.red(val-self.sources.GS[d])

    def E4(self, d):
        r = self.r
        val = r.zero
        for i,Vi in self.V.items():
            a,b,c = [p.derivative(r.idx["u"]) for p in Vi]
            for j,Vj in self.V.items():
                m = d+2-i-j
                if m < 0:
                    continue
                x,y,z = [p.derivative(r.idx["v"]) for p in Vj]
                normal,binormal,tangent = self.xs(m)
                val += (b*z-c*y)*normal+(c*x-a*z)*binormal+(a*y-b*x)*tangent
        return r.red(val-self.sources.S[d])

    def projected(self, d):
        r = self.r
        quo,rem = divmod(r.red(self.E2(d)-r.angle(self.E1(d))/d),r.q)
        assert rem == 0, f"angular projection at degree {d}"
        return quo

    def first(self):
        assert self.E1(1) == self.E2(1) == self.E3(0) == self.E3(1) == self.E4(0) == self.projected(2) == 0

    def shape(self, m, difference=None):
        """Solve E1_m, E3_m, E4_(m-1); in variation mode use equation differences."""
        r = self.r
        def equation(name, d):
            val = getattr(self,name)(d)
            return r.red(val-getattr(difference,name)(d)) if difference else val

        Z = r.red(-equation("E1",m)/m)
        self.V[m] = (r.zero,r.zero,Z)
        X = r.red(equation("E3",m)*r.ki/2)
        self.V[m] = (X,r.zero,Z)
        Y = r.red(-r.k*equation("E4",m-1).integral(r.idx["v"]))
        self.V[m] = (X,Y,Z)
        assert equation("E1",m) == equation("E3",m) == equation("E4",m-1) == 0
        return X,Y,Z

    def level(self, m, difference=None):
        """Return the remaining C_mj and Q_m after eliminating the free f_m."""
        r = self.r
        X,Y,Z = self.shape(m,difference)
        F,Fp = r.g["F"],r.g["Fp"]
        self.V[m] = (X, Y+F*r.u**m, Z)
        if difference:
            # Off the lower equations only the difference of projections needs to be divisible by q.
            d = m+1
            raw = r.red(self.E2(d)-difference.E2(d)-r.angle(self.E1(d)-difference.E1(d))/d)
            R,rem = divmod(raw,r.q)
            assert rem == 0
        else:
            R = self.projected(m+1)
        co = [r.coeff(R,m-1-j,j) for j in range(m)]
        c1 = co[1]
        expected = -r.nu*r.k*fmpq(m*(m-1),m+1)
        assert r.red(c1.derivative(r.idx["F"])-expected) == 0 and c1.derivative(r.idx["Fp"]) == 0
        f = r.red((c1-expected*F)*r.ki*r.ni*fmpq(m+1,m*(m-1)))
        assert f.degrees()[r.idx["F"]] <= 0
        self.V[m] = (X, r.red(Y+f*r.u**m), Z)
        c0 = co[0]
        gF,gFp = c0.derivative(r.idx["F"]),c0.derivative(r.idx["Fp"])
        c0 = r.red(c0+gF*(f-F)+gFp*(r.D(f)-Fp))
        rows = {f"C{m}{j}": co[j] for j in range(2,m)}
        rows[f"Q{m}"] = r.red((m-1)*r.nu*c0)
        assert all(p.degrees()[r.idx[s]] <= 0 for p in rows.values() for s in ("F","Fp"))
        return rows


def ellipse(multiplier):
    """k'^2=omega^2(2A-k^2-k^-2), nu=multiplier*omega; retain symbolic I2."""
    r = AxisRing(["w","L","omi","k","om","A"])
    w,L,oi,k,om,A = (r.g[s] for s in ("w","L","omi","k","om","A"))
    r.rules = [w*w-om**2*(2*A-k*k-L*L), L*k-1, oi*om-1]
    r.derivatives.update(w=om**2*(-k+L**3), k=w, L=-L**2*w)
    r.k,r.ki,r.nu,r.ni = k,L,multiplier*om,oi/multiplier
    r.sigma = L*w*oi
    r.tau = r.g["I2"]+(1-multiplier)*om*A-om*L**2
    return r


def general_variation():
    """x=-sigma, h=k^-2; x1=Dx/nu, h1=Dh/nu; ordinary untied local jets."""
    r = AxisRing(["L","ni","k","nu","x","x1","h1","x2","h2"])
    L,ni,k,n,x,x1,h1,x2,h2 = (r.g[s] for s in ("L","ni","k","nu","x","x1","h1","x2","h2"))
    r.rules = [L*k-1,ni*n-1]
    r.last_jets += ["x2","h2"]
    r.derivatives.update(k=-n*k**3*h1/2,L=n*k*h1/2,x=n*x1,x1=n*x2,h1=n*h2)
    r.k,r.ki,r.nu,r.ni,r.sigma = k,L,n,ni,-x
    r.tau = r.red(r.g["I2"]+n*k**2*(x1-1-x*x-L**4)/2)
    return r
