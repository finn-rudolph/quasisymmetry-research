"""Referee's independent check of the arithmetic behind QS.logPole_normalized_rows (X127).

Own decoder of the frozen tables (lean/QS/Data/TStar4.lean, read line by line, letters per
QS/Defs/TStarTerms.lean `symbols` and `factors`, tables per QS/Defs/TStarSystem.lean), and a
different method from the lane's log_pole.py: x, a0, b0, h0, z0, B0 and the fourteen constants
are random rationals; only T (= t), W (= w) and a weight parameter e stay symbolic, with
a = e a0, b = e b0, h = e^2 h0, z = e^3 z0 (weights 1, 1, 2, 3) and, for the weighted claims,
W = e^4 T^2 B0 (B = w/t^2 of weight 4). Ez is obtained from E(t w^2 eta) = E(N_eta) by
dual-number evaluation (chain rule), not by formal partial derivatives.

Claims checked (log_pole.md), at several random points:
  R1  rows j = 0, 1, 3 clear to polynomials F_j; F_j(t = w = 0) = Q_j (no x, z, constants).
  R2  weighted: F_0 - Q has every term of weight > 4 or weight 4 with a t factor;
      F_1 - Q_1, F_3 - Q_3 the same at bound 2.
  Z1  N = t^2 L^2 Ez is a polynomial in (w, t^2); its residues: U = 5 dl/2, V = 0.
  F1  Ea = h - 2a^2, Eb = -4ab - 3b^2, Ez = 5 dl B/2 - 8a^2h - 14abh - 8az - 3b^2h - 7bz - 2h^2,
      modulo terms of weight > 4 or weight 4 with a t factor (L^-1 expanded).
Sanity checks of decoder and letters against kernel-checked identities: W D_t = t G (Chart.Et),
W D_a = Ex - dl/2 Et (a = x - dl t/2), W D_c = c (b + t h), W D_d = d (b - t h),
D_u - D_v = 2 eta - u^2 + v^2 (velocity_difference).
"""
import hashlib
import random
import sys
from fractions import Fraction
from math import comb
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

SRC = Path("lean/QS/Data/TStar4.lean")
SHA = "6c21b94fee4b9b0a46c368689959f02afdfe53eb196bb5fa90a426ad64882773"


def load():
    raw = SRC.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SHA, "TStar4.lean hash"
    lines = raw.decode().splitlines()
    lists, tables = {}, {}
    i = 0
    while i < len(lines):
        s = lines[i]
        if s.startswith("def ") and s.endswith(": List (ℤ × ℕ) :="):
            name = s.split()[1]
            body = ""
            i += 1
            while True:
                body += lines[i]
                if lines[i].rstrip().endswith("]"):
                    break
                i += 1
            body = body.strip()
            assert body[0] == "[" and body[-1] == "]"
            out = []
            for item in body[1:-1].split("),"):
                item = item.strip().lstrip("(").rstrip(")")
                c, m = item.split(",")
                out.append((int(c), int(m)))
            lists[name] = out
        elif s.startswith("def ") and s.endswith(": TermTable where"):
            name = s.split()[1]
            sc = lines[i + 1].split(":=")[1].strip()
            p, q = sc.split("/")
            body = ""
            j = i + 2
            while True:
                body += lines[j]
                if lines[j].rstrip().endswith("]"):
                    break
                j += 1
            body = body.split(":=")[1].strip()
            chunks = [c.strip() for c in body[1:-1].split(",")]
            tables[name] = (Fraction(int(p), int(q)), chunks)
            i = j
        i += 1
    return lists, tables


def factors(m):
    out = []
    while m:
        m -= 1
        out.append(m % 24)
        m //= 24
    return out


ctx = fmpq_mpoly_ctx.get(["T", "W", "e"])
T, W, e = ctx.gens()


def q(x):
    return fmpq(x.numerator, x.denominator)


class Lau:
    """poly * T^i * W^j * L^l, L = 1 - (T a)^2."""

    def __init__(self, p, i=0, j=0, l=0):
        self.p, self.i, self.j, self.l = p, i, j, l

    def __mul__(self, o):
        if not isinstance(o, Lau):
            o = Lau(ctx.constant(o) if not hasattr(o, "context") else o)
        return Lau(self.p * o.p, self.i + o.i, self.j + o.j, self.l + o.l)

    __rmul__ = __mul__

    def __add__(self, o):
        if not isinstance(o, Lau):
            o = Lau(ctx.constant(o) if not hasattr(o, "context") else o)
        i, j, l = min(self.i, o.i), min(self.j, o.j), min(self.l, o.l)
        p = (self.p * T ** (self.i - i) * W ** (self.j - j) * LP ** (self.l - l)
             + o.p * T ** (o.i - i) * W ** (o.j - j) * LP ** (o.l - l))
        return Lau(p, i, j, l)

    __radd__ = __add__

    def __neg__(self):
        return Lau(-self.p, self.i, self.j, self.l)

    def __sub__(self, o):
        return self + (-o if isinstance(o, Lau) else Lau(ctx.constant(-o) if not hasattr(o, "context") else -o))

    def __rsub__(self, o):
        return (-self) + o

    def __pow__(self, n):
        return Lau(self.p ** n, self.i * n, self.j * n, self.l * n)

    def norm(self):
        p, i, j, l = self.p, self.i, self.j, self.l
        if p.is_zero():
            return Lau(p)
        while True:
            qq, r = divmod(p, T)
            if not r.is_zero():
                break
            p, i = qq, i + 1
        while True:
            qq, r = divmod(p, W)
            if not r.is_zero():
                break
            p, j = qq, j + 1
        while True:
            qq, r = divmod(p, LP)
            if not r.is_zero():
                break
            p, l = qq, l + 1
        return Lau(p, i, j, l)

    def is_zero(self):
        return self.p.is_zero()


def coeff_e(poly2, m):
    """Coefficient of e^m of a polynomial in (T, W, e), as a polynomial in T, W."""
    d = {}
    for mon, c in poly2.terms():
        if mon[2] == m:
            d[(mon[0], mon[1], 0)] = c
    return ctx.from_dict(d) if d else ctx.constant(0)


def run(seed):
    global LP
    rng = random.Random(seed)
    rnd = lambda: Fraction(rng.randint(-97, 97) or 1, rng.randint(1, 13))
    x0, a0, b0, h0, z0, B0 = (rnd() for _ in range(6))
    consts = [rnd() for _ in range(14)]
    dl, hF = consts[0], consts[1]
    x0, a0, b0, h0, z0, B0, dl, hF = map(q, (x0, a0, b0, h0, z0, B0, dl, hF))
    a, b, h, z = e * a0, e * b0, e ** 2 * h0, e ** 3 * z0
    LP = 1 - (T * a) ** 2
    t, w, x = Lau(T), Lau(W), Lau(ctx.constant(x0))
    A, Bc, Hc, Z = Lau(a), Lau(b), Lau(h), Lau(z)
    G = 2 * (A - w * x)
    P = Bc + t ** 2 * A * Hc
    H = -G - P
    Neta = t ** 2 * Z + t ** 2 * Hc * (G - H + 2 * Bc) - 2 * (P + 2 * Bc) - dl * t ** 2 * w * (G + 2 * Bc)
    J = t * Hc - 2 * Lau(ctx.constant(1), -1) - dl * t * w
    winv = Lau(ctx.constant(1), 0, -1)
    tinv = Lau(ctx.constant(1), -1)
    half = fmpq(1, 2)
    c = (t * A + 1) * tinv * winv * half
    d = (t * A - 1) * tinv * winv * half
    letters = [
        t, c, d, x - dl * half * t,
        (Bc + J) * winv, (Bc - J) * winv, Neta * tinv * winv ** 2,
        tinv,
        Lau(2 * T * W * (1 - T * a), 0, 0, -1),
        Lau(-2 * T * W * (1 + T * a), 0, 0, -1),
    ] + [Lau(ctx.constant(q(k))) for k in consts]
    # inverse letters really are inverses
    for u, v in ((letters[0], letters[7]), (letters[1], letters[8]), (letters[2], letters[9])):
        r = (u * v - 1).norm()
        assert r.is_zero()

    cache = {}

    def lpow(k, n):
        if (k, n) not in cache:
            cache[(k, n)] = letters[k] ** n
        return cache[(k, n)]

    def table(name):
        scale, chunks = tables[name]
        acc = []
        for ch in chunks:
            for cf, m in lists[ch]:
                f = factors(m)
                term = Lau(ctx.constant(cf))
                for k in set(f):
                    term = term * lpow(k, f.count(k))
                acc.append(term)
        i = min(u.i for u in acc)
        j = min(u.j for u in acc)
        l = min(u.l for u in acc)
        lpows = {}
        tot = ctx.constant(0)
        for u in acc:
            key = u.l - l
            if key not in lpows:
                lpows[key] = LP ** key
            tot += u.p * T ** (u.i - i) * W ** (u.j - j) * lpows[key]
        return (Lau(tot, i, j, l) * q(scale)).norm()

    out = []
    # sanity checks against kernel-checked identities
    Dt, Dc, Dd, Da = table("D_t"), table("D_c"), table("D_d"), table("D_a")
    Du, Dv, De = table("D_u"), table("D_v"), table("D_e")
    Et = t * G
    Ew = w * H
    Ex = -dl + w * (hF - x0 ** 2 - (dl * half) ** 2 * t ** 2)
    Ea = A * (Bc + H) + Hc
    assert (w * Dt - Et).norm().is_zero(), "D_t"
    assert (w * Da - (Ex - dl * half * Et)).norm().is_zero(), "D_a"
    assert (w * Dc - c * (Bc + t * Hc)).norm().is_zero(), "D_c"
    assert (w * Dd - d * (Bc - t * Hc)).norm().is_zero(), "D_d"
    u_, v_, eta_ = letters[4], letters[5], letters[6]
    assert (Du - Dv - (2 * eta_ - u_ ** 2 + v_ ** 2)).norm().is_zero(), "velocity difference"
    out.append("sanity: D_t, D_a, D_c, D_d, D_u - D_v agree with the kernel-checked chart identities")

    # rows
    faces = {
        "R0_Xi": (32 * a0 ** 2 + 56 * a0 * b0 + 64 * b0 ** 2 + 8 * h0, 4),
        "R1_W12": (-64 * a0 ** 2 - 112 * a0 * b0 - 24 * b0 ** 2 - 16 * h0, 2),
        "R3_H04": (-14 * a0 ** 2 - fmpq(113, 3) * a0 * b0 - 44 * b0 ** 2 - fmpq(11, 3) * h0, 2),
    }
    for name, (Q, bound) in faces.items():
        R = table(name)
        F = R.p
        assert R.i <= 0 and R.j <= 0 and R.l <= 0
        F00 = F.subs({"T": 0, "W": 0})
        assert F00 == e ** 2 * Q, (name, F00)
        G2 = F.compose(T, e ** 4 * T ** 2 * B0, e) - e ** 2 * Q
        for m in range(bound):
            assert coeff_e(G2, m).is_zero(), (name, m)
        assert coeff_e(G2, bound).subs({"T": 0}).is_zero(), (name, bound)
        out.append(f"{name}: clearing t^{R.i} w^{R.j} L^{R.l}; face at t=w=0 equals Q; weighted bound {bound} holds;"
                   f" {len(F)} terms (T,W,e)")
        if seed == SEEDS[0]:
            # size of the boundary-weight coefficient (informational)
            out.append(f"  [e^{bound}] at T=0 is zero; [e^{bound}] total terms {len(coeff_e(G2, bound))}")

    # Eb and Ez
    Eb = Bc * H + w ** 2 * (Du + Dv) * half
    Eh = Z

    class Dual:
        def __init__(s, v, dv):
            s.v, s.dv = v, dv

        def __add__(s, o):
            o = o if isinstance(o, Dual) else Dual(o, Lau(ctx.constant(0)))
            return Dual(s.v + o.v, s.dv + o.dv)

        __radd__ = __add__

        def __mul__(s, o):
            o = o if isinstance(o, Dual) else Dual(o, Lau(ctx.constant(0)))
            return Dual(s.v * o.v, s.v * o.dv + o.v * s.dv)

        __rmul__ = __mul__

        def __neg__(s):
            return Dual(-s.v, -s.dv)

        def __sub__(s, o):
            return s + (-o if isinstance(o, Dual) else -1 * o)

    zero = Lau(ctx.constant(0))
    dt, dw, dx = Dual(t, Et), Dual(w, Ew), Dual(x, Ex)
    da, db, dh, dz = Dual(A, Ea), Dual(Bc, Eb), Dual(Hc, Eh), Dual(Z, zero)  # Ez unknown: 0 here
    dG = 2 * (da - dw * dx)
    dP = db + dt * dt * da * dh
    dH = -dG - dP
    dN = dt * dt * dz + dt * dt * dh * (dG - dH + 2 * db) - 2 * (dP + 2 * db) - dl * dt * dt * dw * (dG + 2 * db)
    # E(t w^2 eta) with E eta = w D_eta
    lhs = Dual(t, Et) * Dual(w, Ew) * Dual(w, Ew) * Dual(eta_, w * De)
    assert (lhs.v - dN.v).norm().is_zero()  # eta_eq
    t2Ez = (lhs.dv - dN.dv).norm()
    N = (t2Ez * Lau(LP ** 2)).norm()
    assert N.i >= 0 and N.j >= 0 and N.l >= 0, (N.i, N.j, N.l)
    Np = N.p * T ** N.i * W ** N.j * LP ** N.l
    d = Np.to_dict()
    for mon, cf in d.items():
        if mon[1] == 0:
            assert mon[0] >= 2, ("N not in (w, t^2)", mon)
    U0 = d.get((0, 1, 0), fmpq(0))
    V0 = d.get((2, 0, 0), fmpq(0))
    assert U0 == 5 * dl / 2 and V0 == 0, (U0, V0)
    Ez = (t2Ez * Lau(ctx.constant(1), -2)).norm()
    out.append(f"t^2 L^2 Ez in (w, t^2); residue U = 5 dl/2, residue V = 0; Ez = poly t^{Ez.i} w^{Ez.j} L^{Ez.l}")

    expect = {
        "Ea": (Ea, e ** 2 * (h0 - 2 * a0 ** 2)),
        "Eb": (Eb, e ** 2 * (-4 * a0 * b0 - 3 * b0 ** 2)),
        "Ez": (Ez, e ** 4 * (5 * dl * B0 / 2 - 8 * a0 ** 2 * h0 - 14 * a0 * b0 * h0 - 8 * a0 * z0
                            - 3 * b0 ** 2 * h0 - 7 * b0 * z0 - 2 * h0 ** 2)),
    }
    for name, (val, target) in expect.items():
        val = val.norm()
        p = val.p.compose(T, e ** 4 * T ** 2 * B0, e)
        ti = val.i + 2 * val.j
        ei = 4 * val.j
        p = p * B0 ** val.j if val.j >= 0 else p * (1 / B0) ** (-val.j)
        if ti < 0:
            p, r = divmod(p, T ** (-ti))
            assert r.is_zero(), (name, "negative t power")
        else:
            p = p * T ** ti
        if ei < 0:
            p, r = divmod(p, e ** (-ei))
            assert r.is_zero(), (name, "negative weight")
        else:
            p = p * e ** ei
        n = -val.l
        assert n >= 0
        series = sum(((comb(n + k - 1, k) if n else int(k == 0)) * (T * a) ** (2 * k) for k in range(4)), ctx.constant(0))
        p = p * series
        diff = p - target
        for m in range(4):
            assert coeff_e(diff, m).is_zero(), (name, m, coeff_e(diff, m))
        assert coeff_e(diff, 4).subs({"T": 0}).is_zero(), (name, 4)
        out.append(f"{name} = expected modulo weight > 4 or weight 4 with t factor (L power {val.l})")
    return out


if __name__ == "__main__":
    lists, tables = load()
    SEEDS = [int(s) for s in sys.argv[1:]] or [1, 2, 3]
    print("source", SRC, SHA)
    for s in SEEDS:
        print("seed", s)
        for line in run(s):
            print("  " + line)
    print("PASS")
