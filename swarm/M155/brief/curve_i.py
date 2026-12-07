"""M155 brief writer, first test: pole type (i) of a D-invariant curve (X75 alternative 1, bounded spin) in the
canonical chart, with the rows evaluated at the true (twisted) jets and cleared by c^m d^n t^g, so that c, d may
vanish at the place (no division by a series with a symbolic leading coefficient).

Chart (place over t = 0 with t a uniformizer, after the first-exponent step): x = a + dl t/2 = x0 + x1 t + ...,
l = -Dt/t = l0 + l1 t + ..., w = c - d = w0 + w1 t + ...;  D = -l t d/dt;  c + d = x - l/2.
Twisted jets: c[0] = c, c[j+1] = D c[j] - sigma c[j]; d[j+1] = D d[j] + sigma d[j]; sigma = dl t + 2 w; then
r_j = c[j]/c = Q^(j)/Q, s_j = d[j]/d (u = r_1, v = s_1). Residuals: Da, C3 (A - (r2+s2)/2), W11 (D eta - D_e with
eta = (r2 - s2)/2), R0..R7, each times the least c^m d^n t^g that makes it a polynomial.

Part 1 (--indicial R): first-exponent step.  A dual part eps = t^rho (rho symbolic, eps^2 = 0) is added to x, l, w with
amplitudes A, U, W; D(t^rho f) = t^rho (D f + rho (Dt/t) f).  For each residual the lowest coefficient of the eps-part
at the leading data is linear in (A, U, W) with entries in Q[rho, constants]; we print the matrix and the gcd of its
3x3 minors.
Part 2 (--finite R N): the coefficient equations through absolute order N (integral exponents), as a Singular input.
"""
import sys
import time
from pathlib import Path
from fractions import Fraction

from flint import fmpq, fmpq_mpoly_ctx, fmpz_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
ROWS = ROOT / "swarm" / "M146" / "attach" / "rows"
sys.path.insert(0, str(ROWS))
import laurent  # noqa: E402  (parser only)

CONST = list(laurent.CONST)


class Ser:
    """Truncated Laurent series in t: coefficients co[k] for lo <= k < P (absolute precision P)."""
    __slots__ = ("lo", "P", "co", "ctx")

    def __init__(self, ctx, lo, P, co=None):
        self.ctx, self.lo, self.P = ctx, lo, P
        self.co = co if co is not None else {}

    def val(self):
        ks = [k for k, c in self.co.items() if c != 0]
        return min(ks) if ks else self.P

    def __add__(self, o):
        if not isinstance(o, Ser):
            o = Ser.const(self.ctx, o, self.P)
        P = min(self.P, o.P)
        co = {}
        for s in (self, o):
            for k, c in s.co.items():
                if k < P:
                    co[k] = co.get(k, 0) + c
        return Ser(self.ctx, min(self.lo, o.lo), P, {k: c for k, c in co.items() if c != 0})

    __radd__ = __add__

    def __neg__(self):
        return Ser(self.ctx, self.lo, self.P, {k: -c for k, c in self.co.items()})

    def __sub__(self, o):
        return self + (-o)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, Ser):
            return Ser(self.ctx, self.lo, self.P, {k: c * o for k, c in self.co.items() if c * o != 0})
        va, vb = self.val(), o.val()
        P = min(self.P + vb, o.P + va)
        co = {}
        for i, a in self.co.items():
            for j, b in o.co.items():
                if i + j < P:
                    co[i + j] = co.get(i + j, 0) + a * b
        return Ser(self.ctx, va + vb, P, {k: c for k, c in co.items() if c != 0})

    __rmul__ = __mul__

    def shift(self, m):
        return Ser(self.ctx, self.lo + m, self.P + m, {k + m: c for k, c in self.co.items()})

    def euler(self):  # t d/dt
        return Ser(self.ctx, self.lo, self.P, {k: c * k for k, c in self.co.items() if k != 0})

    @staticmethod
    def const(ctx, x, P):
        x = ctx.constant(fmpq(x)) if isinstance(x, (int, Fraction, fmpq)) else x
        return Ser(ctx, 0, P, {0: x} if x != 0 else {})


class Dual:
    """f0 + t^rho f1 (eps^2 = 0)."""
    __slots__ = ("a", "b")

    def __init__(self, a, b):
        self.a, self.b = a, b

    def __add__(self, o):
        if not isinstance(o, Dual):
            return Dual(self.a + o, self.b)
        return Dual(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __neg__(self):
        return Dual(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        if not isinstance(o, Dual):
            return Dual(self.a * o, self.b * o)
        return Dual(self.a * o.a, self.a * o.b + self.b * o.a)

    __rmul__ = __mul__


def build(R, N, dual, w0zero, Pdual):
    names = [f"x{i}" for i in range(1, N + 1)] + [f"l{i}" for i in range(1, N + 1)] + \
            [f"w{i}" for i in range(0, N + 1)] + CONST + ["rho", "AA", "UU", "WW", "Rs"]
    ctx = fmpq_mpoly_ctx.get(tuple(names), "degrevlex")
    G = dict(zip(names, ctx.gens()))
    P = N + 1
    one = ctx.constant(1)

    def ser(c0, pref):
        co = {0: c0} if c0 != 0 else {}
        for i in range(1, N + 1):
            co[i] = G[f"{pref}{i}"]
        return Ser(ctx, 0, P, co)

    x = ser(one, "x")                          # x0 = 1 (dilation)
    l = ser(G["Rs"] if R is None else ctx.constant(fmpq(R.numerator, R.denominator)), "l")  # l0 = R x0
    w = ser(0 if w0zero else G["w0"], "w")
    if dual:
        Z = Ser(ctx, 0, Pdual, {})
        xd = Dual(x, Ser(ctx, 0, Pdual, {0: G["AA"]}))
        ld = Dual(l, Ser(ctx, 0, Pdual, {0: G["UU"]}))
        wd = Dual(w, Ser(ctx, 0, Pdual, {0: G["WW"]}))
        tt = Dual(Ser(ctx, 1, P + 1, {1: one}), Z)
        rho = G["rho"]
        l_int = l

        def D(f):  # D = -l t d/dt on f0 + t^rho f1;  Dt/t = -l
            a = -(l_int * f.a.euler())
            b = -(l_int * (f.b.euler() + f.b * rho)) - (ld.b * f.a.euler())
            return Dual(a, b)
        x, l, w = xd, ld, wd
        oneS = Dual(Ser.const(ctx, 1, P), Ser(ctx, 0, Pdual, {}))
    else:
        tt = Ser(ctx, 1, P + 1, {1: one})

        def D(f):
            return -(l * f.euler())
        oneS = Ser.const(ctx, 1, P)
    dl = G["dl"]
    half = fmpq(1, 2)
    c = (x - l * half + w) * half
    d = (x - l * half - w) * half
    a = x - tt * (dl * half)
    sig = tt * dl + w * 2
    cj, dj = [c], [d]
    for j in range(6):
        cj.append(D(cj[-1]) - sig * cj[-1])
        dj.append(D(dj[-1]) + sig * dj[-1])
    return dict(ctx=ctx, G=G, x=x, l=l, w=w, c=c, d=d, a=a, t=tt, cj=cj, dj=dj, D=D, dl=dl, P=P, one=oneS)


def residual_polys():
    """The residuals as dicts over the symbols (t, c, d, a, C0..C6, E0..E6, consts) with C_j = c[j], E_j = d[j],
    cleared: returns name -> (dict exponent->coef, (m, n, g))."""
    F = laurent._read(ROWS / "field.txt", laurent.ALL)
    J = laurent._read(ROWS / "rows_jet.txt", laurent.ALL + laurent.JETS)
    ALL = laurent.ALL
    JN = laurent.JETS
    out = {}

    def convert(terms):
        """terms: list of (exps dict name->e, coef). returns list over (t,c,d,a,C1..C6,E1..E6,consts) exps"""
        res = []
        for ex, co in terms:
            e = dict(ex)
            et, ec, ed, ea = e.pop("t", 0), e.pop("c", 0), e.pop("d", 0), e.pop("a", 0)
            C = [0] * 7
            E = [0] * 7
            for j in range(1, 7):
                C[j] += e.pop(f"r{j}", 0)
                E[j] += e.pop(f"s{j}", 0)
            C[1] += e.pop("u", 0)
            E[1] += e.pop("v", 0)
            ec -= sum(C)
            ed -= sum(E)
            assert "e" not in e, e
            res.append(((et, ec, ed, ea, tuple(C), tuple(E), tuple(sorted(e.items()))), co))
        return res

    def todict(poly, names):
        terms = []
        for ex, co in poly.items():
            terms.append(({n: k for n, k in zip(names, ex) if k}, co))
        return terms

    for name in laurent.ROWS:
        out[name] = convert(todict(J[name], ALL + JN))
    # C3: A - (r2 + s2)/2
    A = todict(F["A"], ALL)
    out["C3"] = convert(A + [({"r2": 1}, Fraction(-1, 2)), ({"s2": 1}, Fraction(-1, 2))])
    # W11: D eta - D_e, eta = (r2 - s2)/2, D eta = (r3 - u r2 - s3 + v s2)/2; D_e affine in e
    De = todict(F["D_e"], ALL)
    terms = [({"r3": 1}, Fraction(1, 2)), ({"u": 1, "r2": 1}, Fraction(-1, 2)), ({"s3": 1}, Fraction(-1, 2)),
             ({"v": 1, "s2": 1}, Fraction(1, 2))]
    for ex, co in De:
        ex = dict(ex)
        k = ex.pop("e", 0)
        assert k <= 1
        if k == 0:
            terms.append((ex, -co))
        else:
            e1 = dict(ex)
            e1["r2"] = e1.get("r2", 0) + 1
            e2 = dict(ex)
            e2["s2"] = e2.get("s2", 0) + 1
            terms.append((e1, -co / 2))
            terms.append((e2, co / 2))
    out["W11"] = convert(terms)
    # Da: D(a) - (hF - a^2 - 2 dl t c), with a = x - dl t/2 handled in evaluate (symbol 'Da')
    out["Da"] = "Da"
    # clear
    cleared = {}
    for name, terms in out.items():
        if terms == "Da":
            cleared[name] = ("Da", (0, 0, 0))
            continue
        m = max(0, -min(k[1] for k, _ in terms))
        n = max(0, -min(k[2] for k, _ in terms))
        g = max(0, -min(k[0] for k, _ in terms))
        cleared[name] = (terms, (m, n, g))
    return cleared


def evaluate(B, terms, mng):
    m, n, g = mng
    ctx, G = B["ctx"], B["G"]
    if terms == "Da":
        a, t, c = B["a"], B["t"], B["c"]
        return B["D"](a) - (B["one"] * G["hF"] - a * a - t * c * (2 * B["dl"]))
    cache = {}

    def pw(key, base, e):
        if e == 0:
            return None
        k = (key, e)
        if k not in cache:
            cache[k] = base if e == 1 else pw(key, base, e - 1) * base
        return cache[k]

    groups = {}
    for (et, ec, ed, ea, C, E, cst), co in terms:
        cf = ctx.constant(fmpq(co.numerator, co.denominator))
        for nm, k in cst:
            cf = cf * G[nm] ** k
        key = (et + g, ec + m, ed + n, ea, C, E)
        groups[key] = groups.get(key, 0) + cf
    tot = None
    for (et, ec, ed, ea, C, E), cf in groups.items():
        if cf == 0:
            continue
        fac = []
        for key, base, e in (("t", B["t"], et), ("c", B["c"], ec), ("d", B["d"], ed), ("a", B["a"], ea)):
            assert e >= 0
            p = pw(key, base, e)
            if p is not None:
                fac.append(p)
        for j in range(1, 7):
            for key, base, e in ((f"C{j}", B["cj"][j], C[j]), (f"E{j}", B["dj"][j], E[j])):
                p = pw(key, base, e)
                if p is not None:
                    fac.append(p)
        term = None
        for f in fac:
            term = f if term is None else term * f
        if term is None:
            term = B["one"]
        term = term * cf
        tot = term if tot is None else tot + term
    return tot


def main():
    mode = sys.argv[1]
    R = None if sys.argv[2] == "sym" else Fraction(sys.argv[2])
    t0 = time.time()
    res = residual_polys()
    print("clearing multipliers (c^m d^n t^g):", {k: v[1] for k, v in res.items()}, flush=True)
    if mode == "--indicial":
        N = int(sys.argv[3]) if len(sys.argv) > 3 else 2
        w0zero = "--w0zero" in sys.argv
        B = build(R, N, True, w0zero, 2)
        ctx, G = B["ctx"], B["G"]
        rows = {}
        LEADS = []
        for name, (terms, mng) in res.items():
            s = evaluate(B, terms, mng)
            lo_a = s.a.val()
            lo_b = s.b.val()
            # lowest eps coefficient (exponent rho + lo_b); show also non-eps low coefficients
            print(f"{name}: mult {mng}; non-eps valuation {lo_a} (prec {s.a.P}); eps-part valuation rho+{lo_b} "
                  f"(prec {s.b.P})", flush=True)
            eqs0 = [s.a.co.get(k, 0) for k in range(lo_a, min(lo_a + 2, s.a.P))]
            for k, e in zip(range(lo_a, lo_a + 2), eqs0):
                print(f"   [t^{k}] = {str(e)[:300]}")
            if lo_a == 0:
                LEADS.append(s.a.co[0])
            if lo_b < s.b.P:
                print(f"   eps[t^{lo_b}] = {str(s.b.co[lo_b])[:400]}")
                rows[name] = (lo_b, s.b.co[lo_b])
        print(f"time {time.time()-t0:.1f} s")
        sing = Path(sys.argv[-1]).with_suffix(".sing") if sys.argv[-1].endswith(".pkl") else None
        if sing:
            lead = []
            for name, (terms, mng) in res.items():
                pass
            with open(sing, "w") as fh:
                vars_ = [n for n in ctx.names() if not (n[0] in "xlw" and n[1:].isdigit() and (n != "w0" or w0zero))]
                fh.write("ring r0 = 0, (" + ",".join(vars_) + "), dp;\n")
                fh.write("ideal LEAD = " + ",".join(str(e) for e in LEADS) + ";\n")
                fh.write("matrix M[%d][3];\n" % len(rows))
                for i, (name, (k, e)) in enumerate(rows.items()):
                    for j, amp in enumerate(("AA", "UU", "WW")):
                        cf = e.coefficient(ctx.term(exp=tuple(1 if nm == amp else 0 for nm in ctx.names()))) \
                            if False else None
                        fh.write(f"M[{i+1},{j+1}] = diff({e},{amp});\n")
                fh.write("// rows: " + " ".join(rows) + "\n")
        import pickle
        out = Path(sys.argv[-1]) if sys.argv[-1].endswith(".pkl") else None
        if out:
            pickle.dump({k: (v[0], str(v[1])) for k, v in rows.items()}, open(out, "wb"))
    elif mode == "--finite":
        N = int(sys.argv[3])
        w0zero = "--w0zero" in sys.argv
        B = build(R, N, False, w0zero, 0)
        lines = []
        for name, (terms, mng) in res.items():
            t1 = time.time()
            s = evaluate(B, terms, mng)
            v = s.val()
            print(f"{name}: mult {mng}; valuation {v}, precision {s.P}; {time.time()-t1:.1f} s", flush=True)
            for k in range(v, s.P):
                cf = s.co.get(k, 0)
                if cf != 0:
                    lines.append((f"{name}[{k}]", cf))
        out = Path(sys.argv[-1])
        names = B["ctx"].names()
        used = [n for n in names if n not in ("rho", "AA", "UU", "WW", "Rs")]
        with open(out, "w") as fh:
            fh.write(f"// {len(lines)} equations, R = {R}, N = {N}, w0zero = {w0zero}\n")
            for nm, cf in lines:
                fh.write(f"{nm} :: {cf}\n")
        print(f"{len(lines)} equations written to {out}; time {time.time()-t0:.1f} s")


if __name__ == "__main__":
    main()
