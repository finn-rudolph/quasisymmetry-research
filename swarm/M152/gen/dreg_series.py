"""Generator side (M152), exploration of the D-regular chart (clause R) for [a5f03b8f]: c, d bounded at a
D-regular prime over t = 0.  Free differential symbols c_j = D^j c, d_j = D^j d, a_j = D^j a (j = 0..J); T = t with
D T = T (2(c0 + d0 - a0) - dl T).  Canonical chart: u = Dc/c - sigma, v = Dd/d + sigma, sigma = dl T + 2(c0 - d0),
eta = Du + u^2 - A, jets r_{j+1} = D r_j + u r_j.  Elements: c0^-al d0^-be * sum_m T^m P_m (P_m polynomials).
Output: for each residual (Da, Dv, De, rows) the multiplier c0^al d0^be T^g and the lowest T-coefficient.
Run: swarm/sw run M152 swarm/M152/gen/dreg_series.py [J]
"""
import pickle
import sys
import time
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
ROWS = ROOT / "swarm" / "M146" / "attach" / "rows"
sys.path.insert(0, str(ROWS))
import laurent  # noqa: E402  (parser only)

J = int(sys.argv[1]) if len(sys.argv) > 1 else 7
CONST = list(laurent.CONST)
SYM = [f"{h}{j}" for h in "cda" for j in range(J + 1)]
ctx = fmpq_mpoly_ctx.get(tuple(SYM + CONST), "degrevlex")
G = dict(zip(SYM + CONST, ctx.gens()))
ZERO = ctx.constant(0)


def dsym(p):
    """D on a polynomial in the symbols: c_j -> c_{j+1} etc. (constants: 0)"""
    out = ZERO
    for h in "cda":
        for j in range(J + 1):
            v = f"{h}{j}"
            dv = p.derivative(v)
            if dv != 0:
                need = j + 1 <= J
                assert need, f"jet order {v} exceeds J={J}"
                out += dv * G[f"{h}{j+1}"]
    return out


class E:
    """c0^-al d0^-be * sum_m T^m P[m]"""
    __slots__ = ("al", "be", "P")

    def __init__(self, P, al=0, be=0):
        self.P = {m: p for m, p in P.items() if p != 0}
        self.al, self.be = al, be

    @staticmethod
    def const(x, m=0):
        return E({m: ctx.constant(fmpq(x)) if not hasattr(x, "context") else x})

    def lift(self, al, be):
        f = G["c0"] ** (al - self.al) * G["d0"] ** (be - self.be)
        return {m: p * f for m, p in self.P.items()}

    def __add__(self, o):
        if not isinstance(o, E):
            o = E.const(o)
        al, be = max(self.al, o.al), max(self.be, o.be)
        A, B = self.lift(al, be), o.lift(al, be)
        for m, p in B.items():
            A[m] = A.get(m, ZERO) + p
        return E(A, al, be)

    __radd__ = __add__

    def __neg__(self):
        return E({m: -p for m, p in self.P.items()}, self.al, self.be)

    def __sub__(self, o):
        return self + (-o)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, E):
            o = E.const(o)
        out = {}
        for m, p in self.P.items():
            for n, q in o.P.items():
                out[m + n] = out.get(m + n, ZERO) + p * q
        return E(out, self.al + o.al, self.be + o.be)

    __rmul__ = __mul__

    def D(self):
        # D(T^m P c^-al d^-be) = T^m c^-al d^-be [ m Lam P + DP - al P c1/c0 - be P d1/d0 ]
        lam0 = 2 * (G["c0"] + G["d0"] - G["a0"])
        out = {}
        c0, d0, c1, d1 = G["c0"], G["d0"], G["c1"], G["d1"]
        for m, p in self.P.items():
            base = (dsym(p) + m * lam0 * p) * c0 * d0 - self.al * p * c1 * d0 - self.be * p * d1 * c0
            out[m] = out.get(m, ZERO) + base
            if m:
                out[m + 1] = out.get(m + 1, ZERO) - m * G["dl"] * p * c0 * d0
        return E(out, self.al + 1, self.be + 1).reduce()

    def reduce(self):
        if not self.P:
            return E({}, 0, 0)
        al, be = self.al, self.be
        jc, jd = SYM.index("c0"), SYM.index("d0")
        mc = min(min(ex[jc] for ex in p.monoms()) for p in self.P.values())
        md = min(min(ex[jd] for ex in p.monoms()) for p in self.P.values())
        kc, kd = min(mc, al), min(md, be)
        if kc == 0 and kd == 0:
            return self
        f = G["c0"] ** kc * G["d0"] ** kd
        return E({m: divmod(p, f)[0] for m, p in self.P.items()}, al - kc, be - kd)

    def low(self):
        m = min(self.P)
        return m, self.P[m]


T = E({1: ctx.constant(1)})
TI = E({-1: ctx.constant(1)})
c = E({0: G["c0"]})
d = E({0: G["d0"]})
ci = E({0: ctx.constant(1)}, 1, 0)
di = E({0: ctx.constant(1)}, 0, 1)
a = E({0: G["a0"]})
dl = G["dl"]
sigma = T * dl + (c - d) * 2
u = (c.D() * ci - sigma).reduce()
v = (d.D() * di + sigma).reduce()
VAL = {"t": T, "c": c, "d": d, "a": a, "u": u, "v": v}
INV = {"t": TI, "c": ci, "d": di}
names = laurent.ALL


def evaluate(poly, vals):
    cache = {}

    def pw(n, e):
        k = (n, e)
        if k not in cache:
            if e == 0:
                cache[k] = E.const(1)
            elif e > 0:
                cache[k] = (pw(n, e - 1) * vals[n]).reduce()
            else:
                cache[k] = (pw(n, e + 1) * INV[n]).reduce()
        return cache[k]
    tot = E({})
    for ex, co in poly.items():
        term = E.const(fmpq(co.numerator, co.denominator))
        for n, e in zip(vals["_names"], ex):
            if e == 0:
                continue
            if n in G:
                term = term * E({0: G[n] ** e}) if e > 0 else None
            else:
                term = term * pw(n, e)
        tot = tot + term
    return tot.reduce()


def main():
    t0 = time.time()
    field = laurent._read(ROWS / "field.txt", names)
    vals = dict(VAL)
    vals["_names"] = names
    A = evaluate(field["A"], vals)
    eta = (u.D() + u * u - A).reduce()
    vals["e"] = eta
    print(f"A, eta: {time.time()-t0:.1f} s; eta denominators c^{eta.al} d^{eta.be}, T-range {min(eta.P)}..{max(eta.P)}",
          flush=True)
    res = {"Da": (a.D() - evaluate(field["D_a"], vals)).reduce(),
           "Dv": (v.D() - evaluate(field["D_v"], vals)).reduce(),
           "De": (eta.D() - evaluate(field["D_e"], vals)).reduce()}
    jn = names + laurent.JETS
    rows = laurent._read(ROWS / "rows_jet.txt", jn)
    jv = dict(vals)
    jv["_names"] = jn
    r, s = {1: u}, {1: v}
    r[2] = (A + eta).reduce()
    s[2] = (A - eta).reduce()
    for j in range(2, 6):
        r[j + 1] = (r[j].D() + u * r[j]).reduce()
        s[j + 1] = (s[j].D() + v * s[j]).reduce()
        print(f"  r{j+1}: c^{r[j+1].al} d^{r[j+1].be}, T {min(r[j+1].P)}..{max(r[j+1].P)}, "
              f"{sum(len(p) for p in r[j+1].P.values())} terms ({time.time()-t0:.1f} s)", flush=True)
    for j in range(2, 7):
        jv[f"r{j}"], jv[f"s{j}"] = r[j], s[j]
    for name in laurent.ROWS:
        t1 = time.time()
        res[name] = evaluate(rows[name], jv)
        print(f"  {name}: {time.time()-t1:.1f} s", flush=True)
    out = {}
    for name, x in res.items():
        m, p = x.low()
        out[name] = (x.al, x.be, m, str(p))
        print(f"{name}: multiplier c0^{x.al} d0^{x.be} T^{-m}; lowest coefficient {len(p)} terms: {str(p)[:400]}",
              flush=True)
    pickle.dump(out, open(ROOT / "scratch/M152/dreg_low.pkl", "wb"))
    print(f"done {time.time()-t0:.1f} s")


if __name__ == "__main__":
    main()
