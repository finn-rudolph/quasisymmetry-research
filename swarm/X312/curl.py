"""Direct scalar curl and divergence recursion in the first metric.

The input is the Cartesian system in statement 19 specialized to the
conics, without any precomputed tables. Only python-flint required.
"""
import traceback
from flint import fmpq as Q, fmpq_mpoly_ctx

shapes = {m: [f"{c}{m-i}{i}" for i in range(m+1)]
          for m, c in zip(range(2, 6), "bceg")}
profiles = sum(shapes.values(), []) + "pp pp2 j2 j4 I2 I4 I6 U V a2 b2 a4 b4".split()


class Disk:
    def __init__(self, a):
        assert a in (1, 2)
        self.a = a
        names = "B K Ki A Ai om omi u v".split() + profiles
        self.ctx = c = fmpq_mpoly_ctx.get(names)
        self.names = dict(zip(names, range(len(names))))
        self.g = g = dict(zip(names, c.gens()))
        self.O, self.one = c.constant(0), c.constant(1)
        self.K, self.B, self.A, self.om, self.I, self.u, self.v = (
            g[n] for n in "K B A om I2 u v".split())
        self.S = 2*self.A-self.K
        self.n = a*self.om
        self.ni = g["omi"]/a
        self.alpha = self.I + (1-a)*self.A*self.om
        self.m = self.n-self.om
        self.q = self.u**2+self.v**2
        self.rel = [self.B**2-self.S*self.K+1, self.K*g["Ki"]-1,
                    self.A*g["Ai"]-1, self.om*g["omi"]-1]
        assert all(not self.D(f) for f in self.rel)
        self.V = {1:(self.u, self.v, self.O)}
        self.F = {0:(self.O, self.O, self.one)}
        self.W = {}
        self.source = {k:g[k] for k in profiles}
        self.source["c03"] = self.O
        self.data = {}
        self.subs = {}
        self.moves = []

    def reduce(self, f):
        for r in self.rel:
            f = divmod(f, r)[1]
        return f

    def d(self, f, u):
        return f.derivative(self.names[u])

    def du(self, f):
        return self.d(f, "u")

    def dv(self, f):
        return self.d(f, "v")

    def D(self, f):
        g = self.g
        return self.reduce(2*self.om*((self.A-self.K)*self.d(f, "B")
                                      +self.B*(self.d(f, "K")-g["Ki"]**2*self.d(f, "Ki"))))

    def R(self, f):
        return self.u*self.dv(f)-self.v*self.du(f)

    def cut(self, f, name, i=0):
        k = self.names[name]
        out = {}
        for mon, c in f.to_dict().items():
            if mon[k] == i:
                powers = list(mon)
                powers[k] = 0
                out[tuple(powers)] = c
        return self.ctx.from_dict(out)

    def ku(self, f, k, b=0):
        """[K^k B^b]; input reduced."""
        return self.cut(self.cut(self.cut(f, "B", b), "K", max(k, 0)), "Ki", max(-k, 0))

    def disk(self, f, degree, j):
        if j > degree:
            return self.O
        return self.cut(self.cut(f, "v", j), "u", degree-j)

    def replace(self, f, tab):
        if not tab or not f:
            return f
        m = f.degrees()
        if all(m[self.names[t]] <= 0 for t in tab):
            return f
        return self.reduce(f.compose(*(tab.get(k, z) for k, z in self.g.items())))

    def dot(self, a, b):
        return self.reduce(sum((x*y for x,y in zip(self.flat(a), b)), self.O))

    def flat(self, a):
        x, y, t = a
        return self.reduce(self.S*x+self.B*y), self.reduce(self.B*x+self.K*y), t

    def det(self, a, b, c):
        return self.reduce(sum((c[i]*(a[i-2]*b[i-1]-a[i-1]*b[i-2]) for i in range(3)), self.O))

    def byparts(self, a, b):
        """Disk curl of the covector <a, db>."""
        return self.reduce(sum((self.du(x)*self.dv(y)-self.dv(x)*self.du(y)
                                for x, y in zip(self.flat(a), b)), self.O))

    def prod(self, f, g, j):
        return self.reduce(sum((x*g[j-i] for i,x in f.items() if j-i in g), self.O))

    def rotation(self, V, k):
        j = self.source
        return tuple(self.reduce(sum((j[f"j{2*i}"]*self.q**i*self.R(V[k-2*i][l])
                     for i in (1, 2) if k-2*i in V), self.O)) for l in range(3))

    def prepare(self):
        u, v, q = self.u, self.v, self.q
        A, K, B, h = self.A, self.K, self.B, self.om
        c = self.source
        # Invert the strength by solving [b^2 d]_k=0, k>0.
        b = {0:self.one, 1:u}
        for i in range(2, 6):
            b[i] = sum((c[name]*u**(i-j)*v**j for j,name in enumerate(shapes[i])), self.O)
        sq = {j:self.prod(b, b, j) for j in range(1, 6)}
        inv = {0:self.one}
        for j in range(1, 6):
            inv[j] = -self.prod(sq, inv, j)
        # G_6 is not needed in a curl or pairing through shape degree five.
        H = {0:self.one, 2:-q*c["pp"]/2}
        def mean(z, d):
            m = (1,1) if d == 2 else (3,1,3)
            return self.reduce(q**(d//2)*sum((w*self.disk(z,d,2*i) for i,w in enumerate(m)), self.O)
                               /(2 if d == 2 else 8))
        mu2 = mean(self.prod(H, inv, 2), 2)
        H[4] = ((2*c["j2"]*self.I-c["pp2"])*q-c["pp"]*mu2)*q/4
        S = {i:self.prod(H, inv, i) for i in range(6)}
        mu4 = mean(S[4], 4)
        J = {0:self.I, 2:q*c["I4"], 4:q*q*c["I6"]}
        G = {0:self.one, 2:H[2]-q*self.I*self.n,
             4:H[4]-q*q*(self.n*c["I4"]+c["j2"]*self.I)}
        # Particular solution of the centered angular equations.
        cen = {1:S[1], 2:S[2]-mu2, 3:S[3], 4:S[4]-mu4}
        beta = {}
        for j,z in cen.items():
            f = self.reduce(c["pp"]*z+c["pp2"]*q*cen.get(j-2, self.O)
                            -q*c["j2"]*self.R(beta.get(j-2, self.O)))
            r = self.R(f)
            if j <= 2:
                p = -r/(j*j)
            else:
                p = (-(10 if j == 3 else 20)*r-self.R(self.R(r)))/(9 if j == 3 else 64)
            assert self.R(p) == f
            if j % 2 == 0:
                assert mean(p, j) == 0
            beta[j] = self.reduce(self.ni*p)
        # Z = (K-A)-iB; the m^th oscillator uses Z^(a*m/2).
        for j,k,l,r in ((self.a+1, 3-self.a, "U", "V"),
                        (4, 2, "a2", "b2"), (4, 4, "a4", "b4")):
            x, y = self.one, self.O
            for _ in range(k):
                x, y = x*u-y*v, y*u+x*v
            p, s = c[l], c[r]
            for _ in range(self.a*k//2):
                p, s = self.reduce(p*(K-A)+s*B), self.reduce(s*(K-A)-p*B)
            wave = self.reduce((x*p+y*s)*q**((j-k)//2))
            assert not self.reduce(self.D(wave)+self.n*self.R(wave))
            beta[j] += wave
        self.SG = {j:self.prod(S, G, j) for j in range(1, 6)}
        self.SJ = {j:self.prod(S, J, j) for j in range(5)}
        self.Sb = {j:self.prod(S, beta, j) for j in range(5)}
        self.density = S

    def forward(self, j):
        x, y, t = self.V[j]
        a, b, _ = self.flat(self.V[j])
        self.F[j] = tuple(self.reduce(z) for z in
                    (self.D(x)+self.om*y-self.alpha*b+self.K*t,
                     self.D(y)-self.om*x+self.alpha*a-self.B*t, self.D(t)-x))
        self.W[j] = tuple(self.reduce(p+self.n*self.R(z)+l)
                        for p, z, l in zip(self.F[j], self.V[j], self.rotation(self.V, j)))

    def step(self, m):
        """Solve only t,x,delta and the scalar curl of the metric dual."""
        assert 2 <= m <= 5
        K, B, S, A, u, v = self.K, self.B, self.S, self.A, self.u, self.v
        d = m-1
        self.forward(d)
        V, F, W = self.V, self.F, self.W
        # Euler, longitudinal, divergence.
        t = self.reduce((self.q*self.Sb[m-2]-sum(((m-i)*self.dot(W[i], V[m-i])
                                 for i in range(1,m)), self.O))/m)
        angular = self.rotation(V, m)
        x = self.reduce((2*self.D(t)+self.n*self.R(t)+angular[2]-self.SG[m]
                         +sum((self.dot(W[i], F[m-i]) for i in range(1,m)), self.O))/2)
        dv = lambda f: tuple(map(self.dv, f))
        du = lambda f: tuple(map(self.du, f))
        delta = self.reduce(self.density[d]-sum(
            (self.det(du(V[i]), dv(V[j]), F[m+1-i-j]) for i in range(1,m)
             for j in range(1,m) if m+1-i-j >= 0), self.O))
        # Unsolved curl. Input W_i, V_{m+1-i}, and only the lower term in W_m.
        forcing = (self.R(self.Sb[d])-(m+1)*self.SJ[d]+self.byparts(angular, V[1])
                   +sum((self.byparts(W[i], V[m+1-i]) for i in range(2,m)), self.O))
        r = 2*self.du(x)-delta
        forcing = self.reduce(forcing+2*self.I*delta-2*self.dv(t)
                    -2*self.m*((A-self.g["Ki"])*r-2*A*B*self.g["Ki"]*self.dv(x)))
        ds = self.reduce(K*(self.du(delta)-self.du(self.du(x)))+B*self.dv(r)-S*self.dv(self.dv(x)))
        # s = curl(G z_m). Only its v derivative is needed at the last level.
        s = ds.integral(self.names["v"])
        def cov(f):
            return self.reduce(self.D(f)+self.n*self.R(f)+2*self.m*B*self.g["Ki"]*f)
        rem = self.reduce(cov(s)+forcing)
        self.last = (x, t, delta, s, forcing, rem)
        if m == 5:
            return
        s0 = self.reduce(self.ni*self.disk(rem, d, 1)/d)
        s += s0*u**d
        rows = self.reduce(cov(s)+forcing)
        assert not self.disk(rows,d,1)
        self.data[f"Q{m}"] = self.reduce(d*self.n*self.disk(rows,d,0)/(m+1))
        for j in range(2,m):
            self.data[f"C{m}{j}"] = self.disk(rows,d,j)/(m+1)
        yu = self.reduce((s-B*r+S*self.dv(x))*self.g["Ki"])
        yv = delta-self.du(x)
        y = self.reduce((u*yu+v*yv)/m)
        assert self.du(y) == yu and self.dv(y) == yv
        self.V[m] = x,y,t

    def projections(self):
        """Three scalar tests. No fifth y or s0 and no derivative of s0."""
        rem = self.last[-1]
        A, om = self.A, self.om
        def col(j, k, b=0):
            return self.ku(self.disk(rem,4,j), k,b)/6
        if self.a == 2:
            return {"B":self.reduce(col(2,2)-(5*A*A+1)*col(2,4))}
        def q(i):
            # D(K^j B) = 2 om(-[j+1] K^{j+1}+[2j+1]A K^j-j K^{j-1}).
            return self.reduce(4*om*col(0,i) + 2*om*(
                     (2*i+1)*A*col(1,i,1)-i*col(1,i-1,1)-(i+1)*col(1,i+1,1)))
        return {"H":q(-2), "L":self.reduce(q(0)-2*om*col(2,0)+4*A*om*col(2,1)/3
                             -4*A*om*col(3,0,1)+8*(3*A*A+1)*om*col(2,2)/3)}


def test():
    for a in (1, 2):
        p = Disk(a)
        p.prepare()
        for m in range(2, 6):
            p.step(m)
            print("speed", a, "shape", m, "costs",
                  *(len(z) for z in p.last), "terms", flush=True)
        for k,f in {**p.data, **p.projections()}.items():
            print(k, "terms", len(f), "degrees B,K,Ki", f.degrees()[:3])
    print("PASS. Direct scalar recurrences executed for both speeds.")


if __name__ == "__main__":
    try:
        if not __debug__:
            raise RuntimeError("Run with assertions enabled")
        test()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

