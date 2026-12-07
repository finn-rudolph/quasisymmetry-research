"""First test (M152 brief writer), part B: one curve leaf at t = 0 regenerated in the canonical chart.

X73's pole type (ii) of [58f63063] / X75 alternative 2 of [c398917b] (x bounded, l = Dk/k unbounded) is stated and
excluded in X73's Frenet section with its own engine.  Here the same place is set up in the canonical chart of
statements/N_proof_nodes.md Sec. 4 (rows of swarm/M146/attach/rows/), with a uniformizer p, t = -p^2/4 (ramification
2 over t), Dp = V(p) = 1 + v1 p + ..., x = a + dl t/2 = x0 + x1 p + ..., w = c - d = w0 + w1 p + ...,
c + d = V/p + x (from Dt/t = 2 V/p), u = Dc/c - sigma, v = Dd/d + sigma, eta = Du + u^2 - A.
The residual series of the remaining field equations (Da, Dv, D eta) and of the rows R0, R1 are computed as truncated
Laurent series in p with coefficients polynomial in the unknown jets and the constants (flint, exact).  We print their
lowest coefficients; X75 (alt2.md) found [p^-5] W12 = -60 v1, [p^-3] W11 = 8(3 v1 z0 + z1),
[p^-4] W12 |_{v1=z1=0} = 12 (hF - 2 X^2), [p^-4] C3 |_{...} = 16 (X^2 (29/2 - omF - 4 X omG) - hFF).

Run: SW_CORES=0-7 swarm/sw run M152 swarm/M152/brief/curve_pole_ii.py [N]
"""
import sys
import time
from pathlib import Path
from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
ROWS = ROOT / "swarm" / "M146" / "attach" / "rows"
sys.path.insert(0, str(ROWS))
import laurent  # noqa: E402  (parser only)

N = int(sys.argv[1]) if len(sys.argv) > 1 else 3          # relative orders kept: 0..N
SYM_CONST = ["dl", "hF", "hFF", "omF", "omG"]
UNK = [f"v{i}" for i in range(1, N + 2)] + [f"w{i}" for i in range(0, N + 2)] + [f"x{i}" for i in range(0, N + 2)]
_CTX = fmpq_mpoly_ctx.get(tuple(UNK + SYM_CONST), "degrevlex")


def R(x):
    return x if not isinstance(x, (int, fmpq)) else _CTX.constant(fmpq(x))



G = dict(zip(UNK + SYM_CONST, _CTX.gens()))
# the other constants: fixed random rationals (they enter later orders / rows linearly)
NUM = {"hFFF": fmpq(3, 7), "hFFFF": fmpq(-5, 11), "lFF": fmpq(2, 13), "lFG": fmpq(-7, 17), "lGG": fmpq(11, 19),
       "mFFF": fmpq(5, 23), "mFFG": fmpq(-3, 29), "mFGG": fmpq(13, 31), "mGGG": fmpq(-2, 37)}


class S:
    """Truncated Laurent series sum_{j=0..N} co[j] p^(val+j), coefficients in R."""
    __slots__ = ("val", "co")

    def __init__(self, val, co):
        self.val = val
        self.co = (list(co) + [R(0)] * (N + 1))[: N + 1]

    @staticmethod
    def const(x, val=0):
        return S(val, [R(x)])

    def __add__(self, o):
        if not isinstance(o, S):
            o = S.const(o)
        m = min(self.val, o.val)
        co = [R(0)] * (N + 1)
        for s in (self, o):
            for j, c in enumerate(s.co):
                k = s.val - m + j
                if k <= N:
                    co[k] += c
        return S(m, co)

    __radd__ = __add__

    def __neg__(self):
        return S(self.val, [-c for c in self.co])

    def __sub__(self, o):
        return self + (-o)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, S):
            return S(self.val, [c * o for c in self.co])
        co = [R(0)] * (N + 1)
        for i, a in enumerate(self.co):
            if a == 0:
                continue
            for j in range(N + 1 - i):
                b = o.co[j]
                if b != 0:
                    co[i + j] += a * b
        return S(self.val + o.val, co)

    __rmul__ = __mul__

    def inv(self):
        a0 = self.co[0]
        assert a0.is_constant() and a0 != 0, "leading coefficient must be a nonzero number"
        a0i = fmpq(1) / a0.leading_coefficient()
        out = [R(0)] * (N + 1)
        out[0] = R(a0i)
        for k in range(1, N + 1):
            s = R(0)
            for j in range(1, k + 1):
                s += self.co[j] * out[k - j]
            out[k] = -s * a0i
        return S(-self.val, out)

    def deriv(self):  # d/dp
        return S(self.val - 1, [c * (self.val + j) for j, c in enumerate(self.co)])

    def lowest(self, k=4):
        return [(self.val + j, c) for j, c in enumerate(self.co[:k])]


def series_of(prefix, start, vals):
    return S(start, [G[f"{prefix}{i}"] for i in vals])


t0 = time.time()
V = S(0, [R(1)] + [G[f"v{i}"] for i in range(1, N + 1)])
x = S(0, [G[f"x{i}"] for i in range(0, N + 1)])
w = S(0, [G[f"w{i}"] for i in range(0, N + 1)])
pinv = S(-1, [R(1)])
t = S(2, [R(fmpq(-1, 4))])
ti = S(-2, [R(-4)])
dl = G["dl"]


def D(f):
    return f.deriv() * V


cpd = V * pinv + x
c = (cpd + w) * fmpq(1, 2)
d = (cpd - w) * fmpq(1, 2)
ci, di = c.inv(), d.inv()
a = x - t * (dl * fmpq(1, 2))
sig = t * dl + w * 2
u = D(c) * ci - sig
vq = D(d) * di + sig

VAL = {"t": t, "c": c, "d": d, "a": a, "u": u, "v": vq}
INVS = {"t": ti, "c": ci, "d": di}


def const_val(name):
    return G[name] if name in SYM_CONST else NUM[name]


_pw = {}


def power(name, e):
    key = (name, e)
    if key not in _pw:
        if e == 0:
            _pw[key] = S.const(1)
        elif e > 0:
            _pw[key] = power(name, e - 1) * VAL[name]
        else:
            _pw[key] = power(name, e + 1) * INVS[name]
    return _pw[key]


def evaluate(poly):
    """poly: laurent dict over laurent.ALL; chart vars -> series, constants -> R / fmpq."""
    tot = S(10**6, [])
    first = True
    for ex, co in poly.items():
        cst = R(fmpq(co.numerator, co.denominator))
        term = None
        for name, e in zip(laurent.ALL, ex):
            if e == 0:
                continue
            if name in VAL:
                s = power(name, e)
                term = s if term is None else term * s
            else:
                cst = cst * (const_val(name) ** e)
        term = S.const(1) * cst if term is None else term * cst
        tot = term if first else tot + term
        first = False
    return tot


field = laurent._read(ROWS / "field.txt", laurent.ALL)
A = evaluate(field["A"])
eta = D(u) + u * u - A
VAL["e"] = eta
print(f"setup {time.time()-t0:.1f}s; vals: c {c.val} u {u.val} v {vq.val} eta {eta.val} A {A.val}", flush=True)

res = {}
res["Da"] = D(a) - (S.const(G["hF"]) - a * a - t * c * (2 * dl))
res["Dv (C3)"] = D(vq) - (A - eta - vq * vq)
res["Deta (W11)"] = D(eta) - evaluate(field["D_e"])
print(f"field residuals {time.time()-t0:.1f}s", flush=True)
for k, s in res.items():
    for e, cf in s.lowest(N + 1):
        print(f"  {k:12s} [p^{e}] = {cf}")

rows = laurent._read(ROWS / "rows_chart.txt", laurent.ALL)
for name in sys.argv[2:] if len(sys.argv) > 2 else ["R0_Xi", "R1_W12"]:
    s = evaluate(rows[name])
    print(f"{name}: {len(rows[name])} terms, evaluated in {time.time()-t0:.1f}s", flush=True)
    for e, cf in s.lowest(N + 1):
        txt = str(cf)
        print(f"  {name:8s} [p^{e}] = {txt if len(txt) < 600 else txt[:600] + ' ...(' + str(len(cf)) + ' terms)'}")
print(f"DONE {time.time()-t0:.1f}s")

# --- comparison with X75 alt2.md (its coordinate t_X is p here; its rows are ours up to monomial factors) ---
if N >= 2 and "R1_W12" in (sys.argv[2:] or ["R0_Xi", "R1_W12"]):
    W12 = evaluate(rows["R1_W12"])
    C3 = res["Dv (C3)"]
    sub = {f"x1": G["hF"] - G["x0"] ** 2, "v1": _CTX.constant(0)}
    gens = list(_CTX.gens())
    names = list(_CTX.names())
    repl = [sub.get(nm, g) for nm, g in zip(names, gens)]
    lead = dict(W12.lowest(N + 1))
    assert lead[-4] == -60 * G["v1"], lead[-4]
    c0 = dict(C3.lowest(N + 1))[0].compose(*repl)
    w3 = lead[-3].compose(*repl)
    # eliminate hFF with the C3 condition (coefficient 2 hFF in C3, 48 hFF in W12)
    diff = w3 - 24 * c0
    assert diff == 12 * (G["hF"] - 2 * G["x0"] ** 2), diff
    print("CHECK [p^-4] R1_W12 = -60 v1 (X75: [t^-5] W12 = -60 v1): OK")
    print("CHECK at v1 = 0, x1 = hF - x0^2 (the a-equation): [p^-3] R1_W12 - 24 [p^0] C3 = 12 (hF - 2 x0^2)"
          " (X75: 12 (hF - 2 X^2)): OK")
    target = (G["x0"] ** 2 * (fmpq(29, 2) - G["omF"] - 4 * G["x0"] * G["omG"]))
    # C3 at hF = 2 x0^2 (simultaneous substitution: x1 = hF - x0^2 = x0^2)
    sub2 = {"hF": 2 * G["x0"] ** 2, "x1": G["x0"] ** 2, "v1": _CTX.constant(0)}
    repl2 = [sub2.get(nm, g) for nm, g in zip(names, gens)]
    c0b = dict(C3.lowest(N + 1))[0].compose(*repl2)
    assert c0b == 2 * (G["hFF"] - target), c0b
    print("CHECK at hF = 2 x0^2: [p^0] C3 = 2 (hFF - x0^2 (29/2 - omF - 4 x0 omG)) (X75: 16 {X^2(29/2 - omF - 4X omG) - hFF}): OK")
