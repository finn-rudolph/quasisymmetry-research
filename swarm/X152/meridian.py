"""No-shear pressure expansion, dehomogenized at disk coordinate x=1.

Independent implementation of the embedding recurrence. A degree d homogeneous
polynomial in (x,y) is stored as its value at (1,t), t=y/x. Degree arguments
are physical disk degrees, including explicit factors of 1+t^2. See axis.md.
"""
from math import comb
from flint import fmpq, fmpq_mpoly_ctx, Ordering

STRENGTH = {m: [prefix + str(m-i) + str(i) for i in range(m+1)]
            for m, prefix in zip(range(2, 6), "bceg")}
PROFILES = sum(STRENGTH.values(), []) + ["I2", "I4", "I6", "j2", "j4", "pp", "pp2", "pp4"]


class Meridian:
    def __init__(self, extra, *, norm=False):
        self.names = extra.split() + "L h k n x y".split() + PROFILES
        self.R = fmpq_mpoly_ctx.get(self.names, Ordering.lex)
        self.g = dict(zip(self.names, self.R.gens()))
        self.idx = {a: i for i, a in enumerate(self.names)}
        self.one = self.R.constant(1)
        self.z = self.R.constant(0)
        self.L, self.h, self.k, self.n, self.y = self.get("L h k n y")
        self.x = self.one
        self.q = 1 + self.y**2
        self.rules = [self.k*self.L-1, self.n*self.h-1]
        self.d, self.block = {}, []
        self.p = {s: self.g[s] for s in PROFILES}
        self.p.update(j2=0, j4=0)
        self.osc = {}
        self.norm = norm

    def get(self, names):
        return tuple(self.g[t] for t in names.split())

    def red(self, f):
        for p in self.rules:
            f %= p
        return f

    def diff(self, f, s):
        return f.derivative(self.idx[s])

    def sub(self, f, **kw):
        return self.red(f.compose(*(kw.get(k, self.g[k]) for k in self.names)))

    def coeff(self, f, **powers):
        ids = [(self.idx[k], v) for k, v in powers.items()]
        out = {}
        for m, c in f.to_dict().items():
            if all(m[i] == j for i, j in ids):
                z = list(m)
                for i, _ in ids:
                    z[i] = 0
                out[tuple(z)] = c
        return self.R.from_dict(out)

    def D(self, f):
        d = f.degrees()
        assert all(d[self.idx[s]] <= 0 for s in self.block)
        return self.red(sum((v*self.diff(f, s) for s, v in self.d.items()
                             if d[self.idx[s]] > 0), self.z))

    def rot(self, f, m):
        return self.q*self.diff(f, "y") - m*self.y*f

    def avg(self, f, m):
        if m % 2:
            return self.z
        # <cos^(m-j) sin^j> = C(j,j/2) C(m-j,(m-j)/2)/(2^m C(m/2,j/2)).
        return sum((self.coeff(f, y=j) *
                    fmpq(comb(j, j//2)*comb(m-j, (m-j)//2), 2**m*comb(m//2, j//2))
                    for j in range(0, m+1, 2)), self.z)

    def primitive(self, f, m):
        # R^(-1) on nonzero frequencies by the annihilating polynomial of R^2.
        # prod_j (1+R^2/j^2) f = 0. Accumulate (1-prod_j)/R applied to f.
        out, u = self.z, f
        for j in range(m, 0, -2):
            z = self.rot(u, m)/(j*j)
            out -= z
            u += self.rot(z, m)
        assert not self.red(u)
        assert not self.red(self.rot(out, m)-f)
        assert not self.red(self.avg(out, m))
        return self.red(out)

    def profiles(self, top, inverse_square=None):
        p = {s: self.R.constant(t) if isinstance(t, (int, fmpq)) else t
             for s, t in self.p.items()}
        assert not p["j2"] and not p["j4"]
        assert all(not self.D(a) for a in p.values())
        assert not any(self.D(v) for v in self.rules)
        z = self.L**2 if inverse_square is None else inverse_square
        assert not self.red(self.D(self.sigma) + self.n*(1+self.sigma**2+z**2)
                            + 2*z*(self.tau-p["I2"]))
        t, q = self.y, self.q
        strength = {0: self.one, 1: self.one}
        for j in range(2, top+1):
            strength[j] = sum((p[v]*t**i for i, v in enumerate(STRENGTH[j])), self.z)

        def prod(a, b, j):
            return self.red(sum((x*b[j-i] for i, x in a.items() if j-i in b), self.z))

        F = {j: prod(strength, strength, j) for j in range(top+1)}
        I = {j: p["I"+str(j)]*q**(j//2) for j in (2, 4, 6)}
        dp = {0: p["pp"], 2: p["pp2"]*q, 4: p["pp4"]*q*q}
        H, S, be = {0: self.one}, {}, {}
        for j in range(top+1):
            S[j] = self.red(H.get(j, self.z) - prod(S, F, j))
            if j == top:
                break
            source = prod(S, dp, j)
            if not j % 2:
                mean = self.avg(source, j)*q**(j//2)
                H[j+2] = -q*mean/(j+2)
                source -= mean
            osc = self.osc.get(j, self.z)
            assert not self.red(self.D(osc) + self.n*self.rot(osc, j))
            assert not self.red(self.avg(osc, j))
            be[j] = self.red(self.h*self.primitive(source, j) + osc)
            assert not self.red(self.D(be[j]) + self.n*self.rot(be[j], j) - source)
        self.S = S
        self.rad = [q*prod(S, be, j-2) for j in range(top+2)]
        self.ang = [prod(S, I, j) for j in range(top+2)]
        self.axial = [self.red(prod(S, H, j) - (0 if self.norm else self.n*self.ang[j]))
                      for j in range(top+1)]

    def put(self, m, N, B, T):
        self.X[m] = (N, B, T)
        dl = (self.D(N)-self.tau*B+self.k*T,
              self.D(B)+self.tau*N, self.D(T)-self.k*N)
        self.V[m] = tuple(self.red(v) for v in dl)
        self.A[m] = tuple(self.rot(a, m) for a in self.X[m])
        self.W[m] = tuple(self.red(u+self.n*v) for u, v in zip(dl, self.A[m]))
        self.Y[m] = tuple(self.diff(a, "y") for a in self.X[m])

    @staticmethod
    def dot(v, w):
        return v[0]*w[0]+v[1]*w[1]+v[2]*w[2]

    @staticmethod
    def cross(v, w):
        return (v[1]*w[2]-v[2]*w[1], v[2]*w[0]-v[0]*w[2], v[0]*w[1]-v[1]*w[0])

    def jac(self, m):
        # d_x X_i = i X_i - t d_y X_i. The terms with t cancel.
        f = -self.S[m]
        for i, x in self.X.items():
            for j, y in self.Y.items():
                d = m+2-i-j
                if d in self.V:
                    f += i*self.dot(self.cross(x, y), self.V[d])
        return self.red(f)

    def radius(self, m):
        return self.red(sum((i*self.dot(self.W[m-i], x) for i, x in self.X.items()
                             if m-i in self.W), self.z)-self.rad[m])

    def axis(self, m):
        vs = self.W if self.norm else self.V
        return self.red(sum((self.dot(v, self.W[m-i]) for i, v in vs.items()
                             if m-i in self.W), self.z)-self.axial[m])

    def end(self, m):
        theta = sum((self.dot(self.W[m+1-i], x) for i, x in self.A.items()
                     if m+1-i in self.W), self.z) - self.ang[m+1]
        numer = self.red(theta - self.rot(self.radius(m+1), m+1)/(m+1))
        v, rem = divmod(numer, self.q)
        assert not rem
        return v

    def compute(self, top):
        self.profiles(top)
        self.X, self.A, self.Y = {}, {}, {}
        self.V = {0: (self.z, self.z, self.one)}
        self.W = dict(self.V)
        self.put(1, self.L, self.k*(self.sigma+self.y), self.z)
        assert not self.jac(0) and not self.axis(1) and not self.end(1)
        rows = {}
        for m in range(2, top+1):
            T = -self.radius(m)/m
            self.put(m, self.z, self.z, T)
            N = self.red(self.axis(m)*self.L/2)
            self.put(m, N, self.z, T)
            B = -self.red(self.k*self.jac(m-1)).integral(self.idx["y"])
            self.put(m, N, B, T)
            f = self.red(self.coeff(self.end(m), y=1)*self.L*self.h*(m+1)/(m*(m-1)))
            self.put(m, N, B+f, T)
            assert not self.radius(m) and not self.axis(m) and not self.jac(m-1)
            obstruction = self.end(m)
            assert obstruction.degrees()[self.idx["y"]] <= m-1
            assert not self.coeff(obstruction, y=1)
            rows["Q"+str(m)] = self.red(self.n*(m-1)*self.coeff(obstruction, y=0))
            for j in range(2, m):
                rows[f"C{m}{j}"] = self.coeff(obstruction, y=j)
        return rows
