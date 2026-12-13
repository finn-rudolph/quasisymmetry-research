"""First two weights at a logarithmic curvature pole, arbitrary bounded spin.
See fourier.md. Run SW_THREADS=1 swarm/sw run X152 swarm/X152/infinity.py.
"""
from flint import fmpq, fmpq_mpoly_ctx, Ordering
from check import free_jets

HALF = fmpq(1, 2)
THREE_QUARTERS = fmpq(3, 4)
MODES = [(1, 1, "a", "b"), (1, 2, "c", "d"),
         (2, 1, "a3", "b3"), (2, 3, "c3", "d3")]


class Leading:
    def __init__(self):
        r, rows = free_jets(4)
        names = "H J R ell Z W X Y F E".split()+r.names
        self.ring = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = g = dict(zip(names, self.ring.gens()))
        self.idx = {s: i for i, s in enumerate(names)}
        self.zero, self.one = self.ring.constant(0), self.ring.constant(1)
        H, J, n, h, P, S = (g[s] for s in ("H", "J", "n", "h", "P", "S"))
        self.H, self.J, self.n, self.h, self.P = H, J, n, h, P
        self.rels = [H**2, J*J+1, n*h-1, g["E"]**2]
        self.d = dict(S=-n*(1+S*S)-2*H*g["T"], H=-2*P*H)
        for i in range(1, 10):
            self.d["T"+str(i-1) if i > 1 else "T"] = g["T"+str(i)]
        weight = {"k": 1, "L": -1}
        for deg, j, a, b in MODES:
            self.d[a] = -2*deg*P*g[a]-j*n*g[b]
            self.d[b] = -2*deg*P*g[b]+j*n*g[a]
            weight[a] = weight[b] = 2*deg

        # Prefix bounds for beta2 and beta3 use only these two equations.
        assert rows["C32"]-r.sub(rows["C32"], c=r.z, d=r.z) == -r.g["d"]/2
        empty = {v: r.z for v in ("a3", "b3", "c3", "d3")}
        assert (rows["C42"]-r.sub(rows["C42"], **empty)
                == (r.g["b3"]-9*r.g["d3"])/5)

        # Keep the coefficients of 1,H in H^(m-1) times each row.
        self.raw = {}
        for name, p in rows.items():
            blocks = [{}, {}]
            for m, c in p.to_dict().items():
                wt = sum(weight.get(k, 0)*int(v) for k, v in zip(r.names, m))
                assert wt % 2 == 0
                power = int(name[1])-1-wt//2
                assert power >= 0
                if power <= 1:
                    blocks[power][m] = c
            self.raw[name] = [
                r.R.from_dict(b).compose(*(g[v] if v not in ("k", "L") else self.one
                                           for v in r.names)) for b in blocks]
        a, b = self.raw["Q2"]
        assert a.derivative(self.idx["P1"]) == 2*self.one/3
        self.first = self.red(g["P1"] - 3*a/2)
        assert self.high(self.first) == 0 and self.high(b) <= 2
        self.d["P"] = self.first
        second = -3*self.sub(b, P1=self.first, P2=self.D0(self.first))/2
        self.d["P"] = self.first + H*second
        self.dp0, self.dp1 = {"P1": self.first}, {"P1": second}
        self.base = {k: self.reduce(k) for k in self.raw}
        assert not self.base["Q2"]

    def red(self, f):
        for p in self.rels:
            f %= p
        return f

    def sub(self, f, **env):
        return self.red(f.compose(*(env.get(k, v) for k, v in self.g.items())))

    def coeff(self, f, var, power):
        i = self.idx[var]
        return self.ring.from_dict({
            m[:i]+(0,)+m[i+1:]: c for m, c in f.to_dict().items() if m[i] == power})

    def D(self, f):
        d = f.degrees()
        assert d[self.idx["T9"]] <= 0
        return self.red(sum((f.derivative(self.idx[s])*v for s, v in self.d.items()
                             if d[self.idx[s]] > 0), self.zero))

    def D0(self, f):
        return self.coeff(self.D(f), "H", 0)

    def high(self, p):
        d = p.degrees()
        return max([0]+[j for j in range(1, 10) if d[self.idx["P"+str(j)]] > 0])

    def reduce(self, name):
        """Evaluate each row modulo H^2 after the Q2 differential substitution."""
        a, b = self.raw[name]
        m = max(self.high(a), self.high(b))
        for j in range(len(self.dp0)+1, m+1):
            t = self.dp0["P"+str(j-1)]
            v = self.dp1["P"+str(j-1)]
            d = self.D(t+self.H*v)
            self.dp0["P"+str(j)] = self.coeff(d, "H", 0)
            self.dp1["P"+str(j)] = self.coeff(d, "H", 1)
        env = {k: v for k, v in list(self.dp0.items())[:m]}
        assert not self.sub(a, **env)
        ans = self.sub(b, **env)
        for key in env:
            pref = self.sub(a.derivative(self.idx[key]), **env)
            ans = self.red(ans+pref*self.dp1[key])
        return ans

    def frozen(self):
        g = self.g
        v = dict(P=self.J*self.n*g["R"], S=self.J,
                 b20=g["b02"]+g["R"]-self.one/2, b11=self.zero)
        for _, _, a, b in MODES:
            v[a], v[b] = self.zero, self.zero
        v.update({"T"+str(j): self.zero for j in range(1, 10)})
        return v

    def limit(self, j=None, sign=1):
        """Return the residue of Q4,C42 modulo the two lower identities."""
        g = self.g
        v = self.frozen()
        J, n, h, R, F = self.J, self.n, self.h, g["R"], g["F"]
        ratio = None
        if j:
            a, b, ratio = {"first": ("a", "b", HALF), "second": ("c", "d", 1),
                           "third": ("c3", "d3", THREE_QUARTERS),
                           "low": ("a3", "b3", fmpq(1, 4))}[j]
            ratio *= sign
            v[a], v[b] = J*F*n**(1 if j == "first" else 3), sign*F*n**(1 if j == "first" else 3)
            if j == "first":
                v["b20"] += J*g["b11"]+(R-sign-1)*F/3
                v["b11"] = g["b11"]
        else:
            w = self.sub(self.first, P=J*n*R, S=J, a=self.zero, b=self.zero)
            assert w == -3*n**2*(g["b20"]-g["b02"]-R+self.one/2-J*g["b11"])
        assert not self.sub(self.first, **v)
        rows = {k: self.sub(q, **v) for k, q in self.base.items()}
        if ratio is not None:
            rows = {k: self.sub(q, R=self.one*ratio) for k, q in rows.items()}
        U = self.red((rows["Q3"]+6*n*rows["C32"])*h**2/12)
        V = self.red((rows["Q3"]-2*n*rows["C32"])*h**2/4)
        assert U.derivative(self.idx["c30"]) == 1
        assert not V.derivative(self.idx["c30"])
        rem = []
        for k in ("Q4", "C42"):
            f = self.sub(rows[k], c30=g["c30"]-U)
            rem.append(self.red((f % V)*h**(4 if k == "Q4" else 3)))
        return tuple(rem)

    def stationary(self):
        R, F = self.g["R"], self.g["F"]
        L = 4*(2*R-1)*(R-1)**2/5
        assert self.limit() == (-(2*R+3)*L, L)
        print("Generic Q4,C42 give -(2R+3)L,L with L=4(2R-1)(R-1)^2/5.")
        table = {
            ("first", 1): (6*F/5, -3*F/10),
            ("first", -1): (-2*(19*F-18)/5, -(7*F+36)/10),
            ("second", 1): (self.zero, self.zero),
            ("second", -1): (48*self.one/5, -48*self.one/5),
            ("third", 1): (9*(72*F-1)/80, -(72*F-1)/40),
            ("third", -1): (-3*(24*F-245)/80, (72*F-245)/40),
            ("low", 1): ((88*F+63)/80, (8*F-9)/40),
            ("low", -1): (-3*(8*F-125)/80, -(8*F+75)/40),
        }
        for key, expected in table.items():
            vals = self.limit(*key)
            assert vals == expected, (key, vals)
            print(" ", key, vals)

    def indicial(self, R):
        """Terms at the first exponent 0<ell<2R, with E^2=0."""
        g = self.g
        J, n, h = self.J, self.n, self.h
        L, E, Z, W, X, Y, F = (g[k] for k in "ell E Z W X Y F".split())
        v = self.frozen()
        v.update(P=J*n*(R-L*E*Z/2), T=g["T"]+E*W,
                 b20=g["b02"]+R-self.one/2, a=J*n*X*E, b=n*X*E)
        for j in range(1, 10):
            v["T"+str(j)] = W*E*(-J*n*L)**j
        if R == 1:
            v.update(c=J*n**3*F*(1-E*Z), d=n**3*F*(1-E*Z),
                     c3=J*n**3*Y*E, d3=n**3*Y*E)
        elif R == THREE_QUARTERS:
            v.update(c3=J*n**3*(self.one-2*E*Z)/72,
                     d3=n**3*(self.one-2*E*Z)/72)
        else:
            assert R == HALF
        rows = {k: self.sub(q, **v) for k, q in self.base.items()}
        rows["speed"] = self.red(self.sub(self.first, **v)+n*n*L**2*Z*E/2)
        const = {k: self.coeff(q, "E", 0) for k, q in rows.items()}
        lin = {k: self.coeff(q, "E", 1) for k, q in rows.items()}
        assert not const["speed"]
        assert lin["speed"] == n**2*(L*(L-3)*Z/2+(R-2)*X)
        pure = self.sub(lin["C32"], Z=self.zero, X=self.zero, Y=self.zero)
        pol = {1: L*(L+1)/4, THREE_QUARTERS: (2*L**2+L+1)/8, HALF: L**2/4}[R]
        assert pure == n*n*W*pol
        print("R", R, "spin factor", pol)
        if R == HALF:
            return
        U = self.red((const["Q3"]+6*n*const["C32"])*h**2/12)
        V = self.red((const["Q3"]-2*n*const["C32"])*h**2/4)
        assert U.derivative(self.idx["c30"]) == 1
        sub = {"c30": g["c30"]-U}
        B = g["b02"]+g["pp"]/2
        if R == 1:
            assert V == F*n**2-B
            sub.update(ell=self.one, F=h**2*B, T=self.zero, Z=-X)
        else:
            assert V == (self.one/4-B-n*g["T"]-n*g["I2"])/4
            sub.update(ell=self.one/2, T=h*(self.one/4-B)-g["I2"], Z=-2*X)
        f = {k: self.sub(t, **sub) for k, t in lin.items()}
        assert not f["speed"]
        if R == 1:
            assert self.red(f["Q3"]+4*n*f["C32"]) == -3*n*n*X/2
            assert f["C42"] == -9*n**3*Y/5
            print("  ell=1 forces X=Y=0.")
        else:
            assert f["C42"] == -3*n**3*X/20
            print("  ell=1/2 forces X=0.")


def main():
    check = Leading()
    print("Raw leading coefficients vanish after Q2. Sizes one weight down",
          {k: len(q) for k, q in check.base.items()})
    check.stationary()
    for R in (1, THREE_QUARTERS, HALF):
        check.indicial(R)
    print("PASS. Only R=1,3/4,1/2, no first oscillator, no intermediate frequency.")


if __name__ == "__main__":
    main()
