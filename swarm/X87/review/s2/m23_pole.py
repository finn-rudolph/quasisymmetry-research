"""Referee check (X87 session 2): the bounded-tilt, bounded-speed, bounded-spin curvature pole in M23's engine lineage.

Independent of X87's exporter (boozer.py / scaled.py / pole_series.py): the rows come from M23's engine.py and
engine_p.py unchanged, with the level-6 sources of engine_g0.py / engine_g0_5.py (setB of
review/m23_laurent_compare.py, session 1), and the lower equations are solved here, by unit pivots, not with X87's
pivot list.

Chart: T = 1/kappa, k = kappa.  The state is a truncated Taylor germ in T (integer powers; odd powers allowed):
    x = -sigma = J + sum_i x_i T^i,      l = kappa'/(nu kappa) = J r + sum_i l_i T^i,      J^2 = -1,
so D_s T = -nu l T and D_s k = nu l k.  Torsion is fixed by the exact Riccati equation
    tau = I2 - (sigma' + nu (1 + sigma^2 + T^4)) k^2 / 2,
and z = (tau - I2)/nu must be bounded: its pole coefficients are the first equations.
All 17 lower and 8 upper profile constants are symbolic; nu is a fixed rational (rerun at several values).
Products are truncated at T^M (absolute exponent); stability is checked by comparing runs at different M and germ
depths.

Equations: the pole part of z, then every coefficient of Q2, C32, Q3, C42, C43, Q4 at scaled orders 0..S (power
k^(2m-j) of a row of X28 order m), then the level-6 rows at scaled orders 0..5.  Each equation is solved for the first
listed unknown in which it is linear with a coefficient in Q(J)^* (a unit).  Equations with no such unknown are
recorded and printed.

The standalone run below (everything symbolic) exceeds 3 GB at level 6 and was superseded by m23_pole2.py, which uses
PoleEngine and Solver from here in two passes.

Usage: swarm/sw run X87 swarm/X87/review/s2/m23_pole.py --r -1/2 --nu 3/2 --deg 8 --M 14 [--levels 5] [--S 6]
"""
import argparse
import sys
import time

sys.path.insert(0, "swarm/M23")
sys.path.insert(0, "swarm/X87/review")
from flint import fmpq, fmpq_mpoly_ctx, Ordering  # noqa: E402
from m23_laurent_compare import LaurentEngine, LOWER, UPPER  # noqa: E402

ROWS = {2: ["Q2"], 3: ["C32", "Q3"], 4: ["C42", "C43", "Q4"], 5: ["C52", "C53", "C54", "Q5"]}


class PoleEngine(LaurentEngine):
    def __init__(self, r, nu, xdeg, ldeg, M, W, even=False, upper=True, fixed=None, jetvals=None, extra=()):
        """fixed: profile constant -> (a, b) or rational, meaning a + b J; jetvals likewise for germ coefficients."""
        step = 2 if even else 1
        jetvals = jetvals or {}
        self.alljets = ["x%d" % i for i in range(step, xdeg + 1, step)] + ["l%d" % i for i in range(step, ldeg + 1, step)]
        self.xj = [s for s in self.alljets if s[0] == "x" and s not in jetvals]
        self.lj = [s for s in self.alljets if s[0] == "l" and s not in jetvals]
        fixed = fixed or {}
        consts = [c for c in LOWER + (UPPER if upper else []) if c not in fixed]
        names = ["T", "k", "J", "u", "v"] + self.xj + self.lj + consts + list(extra)
        self.names, self.cnames = names, consts
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
        g = self.g = dict(zip(names, self.ctx.gens()))
        if not upper:
            for s in UPPER:
                g[s] = self.ctx.constant(0)
        def elt(c):
            return self.ctx.constant(c[0]) + self.ctx.constant(c[1]) * g["J"] if isinstance(c, tuple) \
                else self.ctx.constant(c)
        for s, c in list(fixed.items()) + list(jetvals.items()):
            g[s] = elt(c)
        self.idx = {n: i for i, n in enumerate(names)}
        self.iT, self.ik = self.idx["T"], self.idx["k"]
        # jet weight: x_i and l_i weigh i.  Every operation of the recurrence (product, D_s, reductions, division by q)
        # keeps or raises the weight, so dropping weight > W is exact for every monomial of weight <= W.
        self.wt = [int(n[1:]) if n in self.xj or n in self.lj else 0 for n in names]
        self.W = W
        self.one, self.zero = self.ctx.constant(1), self.ctx.constant(0)
        T, k, J = g["T"], g["k"], g["J"]
        self.relL, self.relJ, self.M = T * k - 1, J * J + 1, M
        self.eta = fmpq(1)
        self.u, self.v = g["u"], g["v"]
        self.q = self.u ** 2 + self.v ** 2
        self.nui = self.ctx.constant(1 / nu)
        nu = self.nu = self.ctx.constant(nu)
        g["nu"], g["nui"] = self.nu, self.nui
        x = J + sum((g[s] * T ** int(s[1:]) for s in self.alljets if s[0] == "x"), self.zero)
        l = J * r + sum((g[s] * T ** int(s[1:]) for s in self.alljets if s[0] == "l"), self.zero)
        self.x, self.l = x, l
        self.dtab = {"T": self.red(-nu * l * T), "k": self.red(nu * l * k)}
        self.a, self.d, self.kap = T, k, k
        self.sig = -x
        self.b = self.red(-k * x)
        self.tau = self.red(g["I2"] - (self.dphi(self.sig) + nu * (1 + x * x + T ** 4)) * k * k / 2)
        g["P0"] = self.red(nu * (l + x))
        g.update(L=T, k0=k, k1=self.dtab["k"])
        self.iota = {0: nu, 2: g["j2"], 4: g["j4"]}
        self.V, self.f, self.cond = {}, {}, {}

    def red0(self, p):
        """the relations only, no truncation (used for exact algebra on extracted coefficients)."""
        p = divmod(p, self.relL)[1]
        return divmod(p, self.relJ)[1]

    def red(self, p):
        p = self.red0(p)
        if self.W is None and (self.M is None or p.degrees()[self.iT] <= self.M):
            return p
        wt, W, M, iT = self.wt, self.W, self.M, self.iT
        d = {m: c for m, c in p.to_dict().items()
             if (W is None or sum(a * b for a, b in zip(m, wt)) <= W) and (M is None or m[iT] <= M)}
        return self.ctx.from_dict(d) if d else self.zero

    def weight(self, p):
        return max((sum(a * b for a, b in zip(m, self.wt)) for m in p.to_dict()), default=-1)

    def power(self, p, e):
        """coefficient of k^e (T^-e for e < 0)."""
        out = {}
        for m, c in p.to_dict().items():
            if int(m[self.ik]) - int(m[self.iT]) == e:
                mm = list(m)
                mm[self.ik] = mm[self.iT] = 0
                out[tuple(mm)] = c
        return self.ctx.from_dict(out) if out else self.zero


class Solver:
    def __init__(self, E, order):
        self.E, self.order = E, order
        self.val = {s: E.g[s] for s in E.names}
        self.pivots, self.left = [], []

    def image(self, p):
        E = self.E
        return E.red0(p.compose(*[self.val[s] for s in E.names]))

    def unit_inverse(self, a):
        E = self.E
        iJ = E.idx["J"]
        dg = a.degrees()
        if a.is_zero() or any(d > 0 for i, d in enumerate(dg) if i != iJ):
            return None
        c0 = c1 = fmpq(0)
        for m, c in a.to_dict().items():
            if m[iJ] == 0:
                c0 = c
            else:
                c1 = c
        n = c0 * c0 + c1 * c1
        return E.ctx.constant(c0 / n) - E.g["J"] * (c1 / n)

    def impose(self, label, p):
        E = self.E
        p = self.image(p)
        if p.is_zero():
            return "0"
        for s in self.order:
            i = E.idx[s]
            if self.val[s] != E.g[s] or p.degrees()[i] != 1:
                continue
            a = p.derivative(i)
            inv = self.unit_inverse(a)
            if inv is None:
                continue
            v = E.red0(-(p - E.g[s] * a) * inv)
            sub = [v if n == s else E.g[n] for n in E.names]
            self.val = {n: (E.red0(w.compose(*sub)) if w.degrees()[i] > 0 else w) for n, w in self.val.items()}
            self.pivots.append((label, s))
            return s
        self.left.append((label, p))
        return "LEFT(%d terms)" % len(p)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--r", default="-1/2")
    ap.add_argument("--nu", default="3/2")
    ap.add_argument("--xdeg", type=int, default=8)
    ap.add_argument("--ldeg", type=int, default=6)
    ap.add_argument("--M", type=int, default=None, help="absolute T cut (not exact; default none)")
    ap.add_argument("--W", type=int, default=8, help="jet-weight cut (exact)")
    ap.add_argument("--even", action="store_true")
    ap.add_argument("--noupper", action="store_true")
    ap.add_argument("--sym", default=None,
                    help="comma list of profile constants kept symbolic besides the pivots; the others random")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--levels", type=int, default=5, help="highest X28 order m (level m+1)")
    ap.add_argument("--S", type=int, default=6, help="highest scaled order of the lower equations")
    ap.add_argument("--S6", type=int, default=6, help="highest scaled order printed for the level-6 rows")
    o = ap.parse_args()
    t0 = time.time()
    rr = fmpq(*map(int, o.r.split("/"))) if "/" in o.r else fmpq(int(o.r))
    nn = fmpq(*map(int, o.nu.split("/"))) if "/" in o.nu else fmpq(int(o.nu))
    fixed = {}
    if o.sym is not None:
        import random
        rnd = random.Random(o.seed)
        keep = set(o.sym.split(",")) | {"b02", "c30", "j2", "I4", "e40", "e31", "e22"}
        fixed = {c: fmpq(rnd.randint(-40, 40), rnd.randint(1, 13)) for c in LOWER if c not in keep}
        print("random constants:", {c: str(v) for c, v in fixed.items()}, flush=True)
    E = PoleEngine(rr, nn, o.xdeg, o.ldeg, o.M, o.W, even=o.even, upper=not o.noupper, fixed=fixed)
    print("chart: r = %s, nu = %s, x to T^%d, l to T^%d, T cut %s, jet-weight cut %s, even=%s, upper=%s"
          % (rr, nn, o.xdeg, o.ldeg, o.M, o.W, o.even, not o.noupper), flush=True)
    E.setB()
    E.first_order()
    rows = {}
    for m in range(2, o.levels + 1):
        c, ode = E.level(m)
        for j in range(2, m):
            rows["C%d%d" % (m, j)] = c[j]
        rows["Q%d" % m] = ode
        print("level %d built, %.0fs, terms %s" % (m + 1, time.time() - t0,
              [len(rows[s]) for s in ROWS[m]]), flush=True)
    odd = [s for s in E.xj + E.lj if int(s[1:]) % 2]
    order = odd + ["b02", "l2", "c30", "j2", "l4", "I4", "e40", "e31", "e22", "l6", "x6", "x8", "x10",
                   "l8", "x2", "x4"]
    order = [s for s in order if s in E.idx] + [s for s in E.xj + E.lj if s not in order]
    sol = Solver(E, order)
    z = E.red((E.tau - E.g["I2"]) * E.nui)
    for e in (2, 1):
        print("z pole k^%d:" % e, sol.impose("z_k%d" % e, E.power(z, e)), flush=True)
    lower = [s for m in range(2, min(o.levels, 4) + 1) for s in ROWS[m]]
    regular = True
    for s, p in rows.items():
        m = int(s[1])
        top = max((int(mm[E.ik]) - int(mm[E.iT]) for mm in p.to_dict()), default=None)
        print("%s: highest power of k %s (scaled form regular iff <= %d)" % (s, top, 2 * m), flush=True)
        regular &= top is None or top <= 2 * m
    for j in range(o.S + 1):
        for s in lower:
            m = int(s[1])
            raw = E.power(rows[s], 2 * m - j)
            w = E.weight(raw)
            regular &= w <= j
            res = sol.impose("%s_s%d" % (s, j), raw)
            print("scaled %d %s: jet weight %d, %s" % (j, s, w, res), flush=True)
    print("pivots:", sol.pivots, flush=True)
    for lab, v in sol.pivots:
        if v in E.xj + E.lj and int(v[1:]) % 2:
            print("  odd jet %s = %s" % (v, sol.val[v]), flush=True)
    print("unsolved lower equations:", [(lab, len(p)) for lab, p in sol.left], flush=True)
    for lab, p in sol.left:
        print("  ", lab, p if len(p) < 40 else "(%d terms)" % len(p), flush=True)
    Z = sol.image(E.power(z, 0))
    print("Z = z(0) =", Z)
    out = {}
    if o.levels >= 5:
        for s in ROWS[5]:
            for j in range(o.S6 + 1):
                raw = E.power(rows[s], 10 - j)
                regular &= E.weight(raw) <= j
                p = sol.image(raw)
                if j == 6:
                    out[s] = p
                print("level 6 %s scaled %d (k^%d): %s" % (s, j, 10 - j, p if len(p) < 30 else "(%d terms)" % len(p)),
                      flush=True)
        g, J, nu = E.g, E.g["J"], E.nu
        if o.S6 >= 6:
            unit = E.red(12 * out["C52"] + 18 * J * out["C53"])
            print("12 [k^4]C52 + 18 J [k^4]C53 =", unit, " nu^3 =", nu ** 3, flush=True)
            D = E.red(J * g["b11"] + 6 * nu * g["I2"] + 2 * g["b20"] + 12 * nu ** 2 * Z + g["pp"])
            expect = {"C52": nu ** 3 * D / 12, "C53": J * nu ** 3 * (D - 1) / 18,
                      "C54": -nu ** 3 * (D - 2) / 72, "Q5": -nu ** 4 * (4 * D + 5) / 18}
            for s in ROWS[5]:
                print("lane formula for [k^4]%s:" % s, "MATCH" if E.red(out[s] - expect[s]).is_zero() else "DIFFER",
                      flush=True)
    print("coefficients at scaled order j have jet weight <= j (regularity, exactness of the cut):", regular)
    print("done %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
