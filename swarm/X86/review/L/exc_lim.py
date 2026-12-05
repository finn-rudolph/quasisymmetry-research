"""Fork L (X86 verdict 12): own limit equations on the exceptional fibre g = p(r) = 0 of the first factor, K0 = 0,
with the fibre coordinate wf, o (engine w = 4 - o), eta, chi symbolic over K = Q[x]/(p), p = 2x^2 + 11x - 3.

Engine: fork F's own_fin.Own (X84 referee rows, E = tD), top homogeneous part as fork F's own_exc.py.
Chart: g = dg A (dg a symbol), Z = z/A = Z0(wf) constant, Z0 = (4(x-1)p'(x) wf - x^2 + 16x - 7) / (32(3x-1)),
unknowns N = n/A and the full rate r (series in A, r0 = x), h = (1 + r + g)/(3r - 1); W30/A, W31/A solved by Newton
with constant (K-valued) pivots, asserted nonzero.  Limit equations: A^2 coefficient of H30, A^3 coefficients of
DH30, H41, H42, DW30, DW31, DH41, DH42 (lower coefficients asserted zero identically in dg, wf, o, eta, chi).
Usage: exc_lim.py P1|P2 c1 d1 c2 d2 ...   Output: equations (dg = 0) in x, wf, o, eta, chi, one per line.
No lane code.
"""
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path
from flint import fmpq_poly, fmpq
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import Own, P1, P2, eta_chi_shift  # noqa: E402

PX = fmpq_poly([-3, 11, 2])


def q(v):
    v = Fr(v)
    return fmpq(v.numerator, v.denominator)


class NF:
    __slots__ = ("a",)

    def __init__(self, a, red=True):
        if not isinstance(a, fmpq_poly):
            a = fmpq_poly([q(a) if not isinstance(a, fmpq) else a])
        self.a = a % PX if red else a

    def __bool__(self):
        return self.a != 0

    def __add__(self, o):
        return NF(self.a + (o.a if isinstance(o, NF) else NF(o).a), False)
    __radd__ = __add__

    def __neg__(self):
        return NF(-self.a, False)

    def __sub__(self, o):
        return NF(self.a - (o.a if isinstance(o, NF) else NF(o).a), False)

    def __mul__(self, o):
        return NF(self.a * (o.a if isinstance(o, NF) else NF(o).a))
    __rmul__ = __mul__

    def __eq__(self, o):
        return self.a == (o.a if isinstance(o, NF) else NF(o).a)

    def inv(self):
        g, u, _ = self.a.xgcd(PX)
        assert g.degree() == 0 and self.a != 0, "not invertible mod p"
        return NF(u / g[0])

    def sym(self, x=sp.Symbol("x")):
        return sum(sp.Rational(int(c.p), int(c.q)) * x ** i for i, c in enumerate(self.a.coeffs()))


SYM = ("wf", "dg", "w", "iw", "eta", "chi")
UNITS = [(2, 3)]
NS = len(SYM)


class KP:
    __slots__ = ("t",)

    def __init__(self, t=None):
        self.t = t or {}

    @staticmethod
    def const(c):
        c = c if isinstance(c, NF) else NF(c)
        return KP({(0,) * NS: c} if c else {})

    @staticmethod
    def gen(name):
        e = [0] * NS
        e[SYM.index(name)] = 1
        return KP({tuple(e): NF(1)})

    def __bool__(self):
        return bool(self.t)

    def __add__(self, o):
        if not isinstance(o, KP):
            o = KP.const(o)
        out = dict(self.t)
        for e, c in o.t.items():
            v = out.get(e)
            v = c if v is None else v + c
            if v:
                out[e] = v
            else:
                out.pop(e, None)
        return KP(out)
    __radd__ = __add__

    def __neg__(self):
        return KP({e: -c for e, c in self.t.items()})

    def __sub__(self, o):
        return self + (-(o if isinstance(o, KP) else KP.const(o)))

    @staticmethod
    def _red(e):
        e = list(e)
        for i, j in UNITS:
            k = min(e[i], e[j])
            e[i] -= k
            e[j] -= k
        return tuple(e)

    def __mul__(self, o):
        if not isinstance(o, KP):
            o = o if isinstance(o, NF) else NF(o)
            if not o:
                return KP()
            return KP({e: c * o for e, c in self.t.items()})
        out = {}
        for e1, c1 in self.t.items():
            for e2, c2 in o.t.items():
                e = KP._red(tuple(a + b for a, b in zip(e1, e2)))
                v = out.get(e)
                v = c1 * c2 if v is None else v + c1 * c2
                if v:
                    out[e] = v
                else:
                    out.pop(e, None)
        return KP(out)
    __rmul__ = __mul__

    def is_const(self):
        return all(not any(e) for e in self.t)

    def constval(self):
        assert self.is_const(), "not a constant"
        return self.t.get((0,) * NS, NF(0))

    def inv(self):
        return KP.const(self.constval().inv())

    def deg(self, name):
        i = SYM.index(name)
        return max((e[i] for e in self.t), default=-1)

    def at(self, name, k):
        """coefficient of name^k"""
        i = SYM.index(name)
        return KP({e[:i] + (0,) + e[i + 1:]: c for e, c in self.t.items() if e[i] == k})


def sconst(a, N):
    return [a] + [KP()] * N


def smul(a, b, N):
    out = []
    for j in range(N + 1):
        acc = KP()
        for i in range(j + 1):
            if a[i] and b[j - i]:
                acc = acc + a[i] * b[j - i]
        out.append(acc)
    return out


def sadd(a, b):
    return [u + v for u, v in zip(a, b)]


def sinv(a, N):
    i0 = a[0].inv()
    out = [i0]
    for j in range(1, N + 1):
        acc = KP()
        for i in range(1, j + 1):
            if a[i] and out[j - i]:
                acc = acc + a[i] * out[j - i]
        out.append(-(i0 * acc))
    return out


KEYS = ("W30", "W31", "H30", "DH30", "H41", "H42", "DW30", "DW31", "DH41", "DH42")
SMALL = ("U", "V", "n", "z", "A", "T")


def build(prof, order=5):
    ch = Own(order, prof)
    r = ch.r
    names = r.names
    deg = {"c": 1, "d": 1, "ic": -1, "id": -1, "z": -1, "A": -1, "T": -2}
    dvec = [deg.get(nm, 0) for nm in names]
    top = {}
    for k in KEYS:
        terms = list(ch.row(k).terms())
        ds = [sum(a * b for a, b in zip(e, dvec)) for e, _ in terms]
        m = max(ds)
        top[k] = [(e, c) for (e, c), dd in zip(terms, ds) if dd == m]
    return names, top


def tables(names, top, prof, c, d):
    a0, bs, c0 = eta_chi_shift(prof)
    eta, chi = KP.gen("eta"), KP.gen("chi")
    val = {"c": KP.const(c), "ic": KP.const(1 / Fr(c)), "d": KP.const(d), "id": KP.const(1 / Fr(d)),
           "w": KP.gen("w"), "iw": KP.gen("iw"), "lFF": eta + KP.const(a0), "mGGG": chi * NF(bs) + KP.const(c0)}
    idx = [names.index(k) for k in SMALL]
    out = {}
    for k, terms in top.items():
        tab = {}
        for e, co in terms:
            mon = tuple(e[i] for i in idx)
            m = KP.const(NF(fmpq_poly([co])))
            for nm, kk in zip(names, e):
                if kk and nm not in SMALL:
                    assert nm in val, ("unexpected symbol", nm)
                    for _ in range(kk):
                        m = m * val[nm]
            tab[mon] = tab[mon] + m if mon in tab else m
        out[k] = {kk: v for kk, v in tab.items() if v}
    return out


def run(tabs, N=5, newton=4):
    x = NF(fmpq_poly([0, 1]))
    one = KP.const(1)
    wf, dg, W = KP.gen("wf"), KP.gen("dg"), KP.gen("w")
    Z0 = (wf * (NF(4) * (x - 1) * (NF(4) * x + 11)) + KP.const(-x * x + x * 16 - 7)) * (NF(32) * (x * 3 - 1)).inv()
    Aser = [KP(), one] + [KP()] * (N - 1)

    def evaluate(Nser, rser):
        g = [KP(), dg] + [KP()] * (N - 1)
        z = smul(Aser, sconst(Z0, N), N)
        n = smul(Aser, Nser, N)
        h = smul(sadd(sadd(sconst(one, N), rser), g), sinv(sadd([u * NF(3) for u in rser], sconst(-one, N)), N), N)
        U = [u * NF(Fr(1, 16)) for u in sadd(sconst(one, N), rser)]
        V = [u * NF(Fr(1, 16)) for u in sadd(sconst(one, N), h)]
        Fb = sadd(sadd(U, V), [u * NF(-16) for u in smul(U, V, N)])
        assert Fb[0] and Fb[0].is_const(), "F_b"
        T = smul(smul(smul(Aser, Aser, N), sconst(W, N), N), sinv(sadd(Fb, n), N), N)
        vals = dict(zip(SMALL, (U, V, n, z, Aser, T)))
        pw = {}

        def power(nm, k):
            if (nm, k) not in pw:
                pw[(nm, k)] = sconst(one, N) if k == 0 else smul(power(nm, k - 1), vals[nm], N)
            return pw[(nm, k)]
        out = {}
        for key, tab in tabs.items():
            acc = [KP()] * (N + 1)
            for mon, cf in tab.items():
                if sum(mon[2:5]) + 2 * mon[5] > N:
                    continue
                ser = sconst(one, N)
                for nm, kk in zip(SMALL, mon):
                    if kk:
                        ser = smul(ser, power(nm, kk), N)
                acc = sadd(acc, [s * cf for s in ser])
            out[key] = acc
        return out

    Nser = [KP()] * (N + 1)
    rser = sconst(KP.const(x), N)
    base = evaluate(Nser, rser)
    assert not base["W30"][0] and not base["W31"][0]
    test = evaluate(sconst(one, N), rser)
    lN = test["W30"][1] - base["W30"][1]
    print("  N-pivot of W30/A constant:", lN.is_const(), "value", lN.constval().a if lN.is_const() else "-", flush=True)
    Nser = sconst(-(base["W30"][1] * lN.inv()), N)
    base = evaluate(Nser, rser)
    assert not base["W30"][1], "W30 order 1"
    assert not base["W31"][1], "first-displacement equation not identically zero at r = x, g = 0"
    e1 = [KP(), one] + [KP()] * (N - 1)
    qN = evaluate(sadd(Nser, e1), rser)
    qr = evaluate(Nser, sadd(rser, e1))
    m = {k: (qN[k][2] - base[k][2], qr[k][2] - base[k][2]) for k in ("W30", "W31")}
    det = m["W30"][0] * m["W31"][1] - m["W30"][1] * m["W31"][0]
    print("  Jacobian det constant:", det.is_const(), "value", det.constval().a if det.is_const() else
          {SYM[i]: det.deg(SYM[i]) for i in range(NS)}, flush=True)
    idet = det.inv()
    for j in range(1, newton + 1):
        b = evaluate(Nser, rser)
        u, v = b["W30"][j + 1], b["W31"][j + 1]
        dn = idet * (m["W31"][1] * u - m["W30"][1] * v)
        dr = idet * (m["W30"][0] * v - m["W31"][0] * u)
        Nser = Nser[:j] + [Nser[j] - dn] + Nser[j + 1:]
        rser = rser[:j] + [rser[j] - dr] + rser[j + 1:]
    vals = evaluate(Nser, rser)
    assert all(not vals[k][j] for k in ("W30", "W31") for j in range(newton + 2)), "graph not solved"
    r1 = rser[1]
    print("  r1 =", {e: c.a for e, c in r1.t.items()}, flush=True)
    return vals, rser, Nser


def to_sym(f):
    """KP (dg-free) -> sympy polynomial in x, wf, o, eta, chi (w = 4 - o, iw cleared by (4 - o)^k)"""
    xs, wfs, o, eta, chi = sp.symbols("x wf o eta chi")
    k = max((e[3] for e in f.t), default=0)
    out = 0
    for e, c in f.t.items():
        assert e[1] == 0
        out += c.sym(xs) * wfs ** e[0] * (4 - o) ** (e[2] + k - e[3]) * eta ** e[4] * chi ** e[5]
    return sp.expand(out)


def main():
    t0 = time.time()
    pname = sys.argv[1]
    prof = P1 if pname == "P1" else P2
    pos = [(Fr(sys.argv[i]), Fr(sys.argv[i + 1])) for i in range(2, len(sys.argv), 2)]
    names, top = build(prof)
    print("profile", pname, "rows built", round(time.time() - t0, 1), "s", flush=True)
    eqs = []
    for c, d in pos:
        tabs = tables(names, top, prof, c, d)
        print("position", (str(c), str(d)), flush=True)
        vals, rser, Nser = run(tabs)
        for k, y in vals.items():
            if k in ("W30", "W31"):
                continue
            lo = 2 if k == "H30" else 3
            assert all(not y[j] for j in range(lo)), (k, "lower coefficient nonzero")
            lim = y[lo]
            ddeg = lim.deg("dg")
            l0 = lim.at("dg", 0)
            nxt = y[lo + 1]
            print(f"  {k}: A^{lo} coefficient terms {len(lim.t)}, dg-degree {ddeg}, deg wf {l0.deg('wf')}, "
                  f"deg eta {l0.deg('eta')}, deg chi {l0.deg('chi')}, deg w {l0.deg('w')}, deg iw {l0.deg('iw')}; "
                  f"A^{lo + 1} coefficient dg-degree {nxt.deg('dg')}", flush=True)
            if k == "H30":
                for j in range(lo + 2, len(y)):
                    print(f"  H30 A^{j} dg-degree {y[j].deg('dg')} (A-analytic needs <= {j - 2})", flush=True)
            eqs.append((f"{k}@{c},{d}", l0))
    print("equations", len(eqs), "time", round(time.time() - t0, 1), "s", flush=True)
    for nm, f in eqs:
        if f:
            print("EQ", nm, str(to_sym(f)).replace("**", "^"))
        else:
            print("EQ", nm, "0")
    print("complete")


if __name__ == "__main__":
    main()
