"""M161 referee: second engine for the level-4 helix test, from the q-form on (statements/N_periodic.md, files
swarm/M149/attach/rows/rows_q.txt; own parser, no chart files, no brief-writer code).

Unknowns t(s) (real), q(s) (complex), qb = conj(q).  Jets q_{j+1} = q_j' - sig q_j, qb_{j+1} = qb_j' + sig qb_j,
sig = dl t + 2(q - qb), a = q + qb - dl t/2 - t'/(2t), dl = -2 i omega (omega = 1).
Level-4 system: E1 = a' - hF + a^2 + 2 dl t q = 0, C3 = 0, W11 = 0; row R0 = R0_Xi.
Formal expansion at a helix (t0, q0): t = t0 + eps (T z + conj(T)/z) + eps^2 tau2, q = q0 + eps (A z + conj(C)/z)
+ eps^2 rho, qb = conj(q), z = e^{i nu s}.  Series in eps (order <= 2) and harmonics.

beta = harmonic-0 part of R0 at order eps^2 along the formal solution (order 1: the centre mode; order 2, harmonic 0:
solved), g2 = <|a_1'|^2>.  Lam(P0) = g2/beta is independent of the normalisation of the mode and of coordinates.

Everything is generic in the real scalar type (mpmath mpf, mpmath iv.mpf, or Dual over either), so the same code
gives the floating-point values and the interval enclosures.
"""
import re
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
QFILE = ROOT / "swarm" / "M149" / "attach" / "rows" / "rows_q.txt"


# ---------------------------------------------------------------- real dual numbers (forward AD)
class Dual:
    __slots__ = ("v", "g")

    def __init__(self, v, g):
        self.v, self.g = v, g

    def __add__(s, o):
        if isinstance(o, Dual):
            return Dual(s.v + o.v, [a + b for a, b in zip(s.g, o.g)])
        return Dual(s.v + o, s.g)
    __radd__ = __add__

    def __neg__(s):
        return Dual(-s.v, [-a for a in s.g])

    def __sub__(s, o):
        return s + (-o)

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if isinstance(o, Dual):
            return Dual(s.v * o.v, [s.v * b + o.v * a for a, b in zip(s.g, o.g)])
        return Dual(s.v * o, [a * o for a in s.g])
    __rmul__ = __mul__

    def inv(s):
        w = 1 / s.v
        w2 = w * w
        return Dual(w, [-a * w2 for a in s.g])

    def __truediv__(s, o):
        if isinstance(o, Dual):
            return s * o.inv()
        return Dual(s.v / o, [a / o for a in s.g])

    def __rtruediv__(s, o):
        return s.inv() * o


# ---------------------------------------------------------------- complex numbers over any real type
class Cx:
    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re, self.im = re, im

    def __add__(s, o):
        if isinstance(o, Cx):
            return Cx(s.re + o.re, s.im + o.im)
        return Cx(s.re + o, s.im)
    __radd__ = __add__

    def __neg__(s):
        return Cx(-s.re, -s.im)

    def __sub__(s, o):
        return s + (-o)

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if isinstance(o, Cx):
            return Cx(s.re * o.re - s.im * o.im, s.re * o.im + s.im * o.re)
        return Cx(s.re * o, s.im * o)
    __rmul__ = __mul__

    def conj(s):
        return Cx(s.re, -s.im)

    def abs2(s):
        return s.re * s.re + s.im * s.im

    def inv(s):
        n = s.abs2()
        return Cx(s.re / n, -s.im / n)

    def __truediv__(s, o):
        if isinstance(o, Cx):
            return s * o.inv()
        return Cx(s.re / o, s.im / o)

    def __rtruediv__(s, o):
        return s.inv() * o


# ---------------------------------------------------------------- series: eps order <= 2, harmonics
SLOTS = [(0, 0), (1, 1), (1, -1), (2, 2), (2, 0), (2, -2)]
SI = {s: i for i, s in enumerate(SLOTS)}
MUL = [(i, j, SI[(SLOTS[i][0] + SLOTS[j][0], SLOTS[i][1] + SLOTS[j][1])])
       for i in range(6) for j in range(6) if SLOTS[i][0] + SLOTS[j][0] <= 2]


class Ser:
    __slots__ = ("c",)

    def __init__(self, c):
        self.c = c

    def __add__(s, o):
        if isinstance(o, Ser):
            return Ser([a + b for a, b in zip(s.c, o.c)])
        c = list(s.c); c[0] = c[0] + o
        return Ser(c)
    __radd__ = __add__

    def __neg__(s):
        return Ser([-a for a in s.c])

    def __sub__(s, o):
        return s + (-o)

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if isinstance(o, Ser):
            out = [None] * 6
            for i, j, k in MUL:
                p = s.c[i] * o.c[j]
                out[k] = p if out[k] is None else out[k] + p
            return Ser(out)
        return Ser([a * o for a in s.c])
    __rmul__ = __mul__

    def d(s, inu):
        """d/ds: slot (e, k) times i nu k (inu = i nu, a Cx)."""
        return Ser([s.c[i] * (inu * SLOTS[i][1]) for i in range(6)])

    def inv(s):
        """1/s for s = s0 + O(eps)."""
        s0 = s.c[0]
        w = 1 / s0
        x = Ser([s.c[0] * 0] + [a * w for a in s.c[1:]])          # (s - s0)/s0
        one = Ser([s.c[0] * 0 + 1] + [s.c[0] * 0] * 5)
        return (one - x + x * x) * w


# ---------------------------------------------------------------- the q-form rows (own parser)
CONSTS = ("dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG")


def parse(s):
    terms = []
    for tok in re.findall(r"[+-]?[^+-]+", s.replace(" ", "")):
        sign = -1 if tok[0] == "-" else 1
        co = Fraction(sign)
        ex = {}
        for f in tok.lstrip("+-").split("*"):
            if f[0].isdigit():
                co *= Fraction(f)
                continue
            name, _, e = f.partition("^")
            e = int(e) if e else 1
            if name == "ti":
                name, e = "t", -e
            ex[name] = ex.get(name, 0) + e
        terms.append((co, ex))
    return terms


def load(names=("C3", "W11", "R0_Xi")):
    out = {}
    for line in QFILE.read_text().splitlines():
        if not line.startswith("poly "):
            continue
        lhs, rhs = line.split(" = ", 1)
        nm = lhs[5:].strip()
        if nm in names:
            out[nm] = parse(rhs.strip().rstrip(";"))
    return out


ROWS = load()


class Num:
    """Scalar factory: real constants of the working type."""

    def __init__(self, kind="mp"):
        self.kind = kind
        if kind == "mp":
            from mpmath import mp
            self.R = mp.mpf
        else:
            from mpmath import iv
            self.R = iv.mpf

    def fr(self, x):
        x = Fraction(x)
        return self.R(x.numerator) / self.R(x.denominator)


def eval_row(terms, env, consts, zero):
    """terms of a row; env: name -> Ser (t, ti, a, q0.., qb0..); consts: name -> Cx scalar (with dl)."""
    groups = {}
    for co, ex in terms:
        cex = tuple(sorted((k, e) for k, e in ex.items() if k in CONSTS))
        jex = tuple(sorted((k, e) for k, e in ex.items() if k not in CONSTS))
        groups.setdefault(jex, []).append((co, cex))
    pw = {}

    def power(name, e):
        key = (name, e)
        if key not in pw:
            if name == "t" and e < 0:
                base, e2 = env["ti"], -e
            else:
                base, e2 = env[name], e
            r = base
            for _ in range(e2 - 1):
                r = r * base
            pw[key] = r
        return pw[key]

    tot = None
    for jex, lst in groups.items():
        c = None
        for co, cex in lst:
            v = consts["_num"].fr(co)
            term = Cx(v, v * 0)
            for k, e in cex:
                for _ in range(e):
                    term = term * consts[k]
            c = term if c is None else c + term
        m = None
        for k, e in jex:
            p = power(k, e)
            m = p if m is None else m * p
        val = (m * c) if m is not None else Ser([c] + [zero] * 5)
        tot = val if tot is None else tot + val
    return tot


def build(t0, qR, qI, amps, second, inu, num, zero):
    """Series for t, q, qb, jets, a, given order-1 z^1 amplitudes amps = (T, A, C) (Cx) and the order-2 harmonic-0
    values second = (tau2 (real), rho (Cx))."""
    T, A, C = amps
    tau2, rho = second
    q0 = Cx(qR, qI)
    t = Ser([Cx(t0, zero.re), T, T.conj(), zero, Cx(tau2, zero.re), zero])
    q = Ser([q0, A, C.conj(), zero, rho, zero])
    qb = Ser([q0.conj(), C, A.conj(), zero, rho.conj(), zero])
    dl = Cx(zero.re, num.fr(-2))
    ti = t.inv()
    sig = t * dl + (q - qb) * 2
    env = {"t": t, "ti": ti}
    qj, qbj = q, qb
    for j in range(7):
        env[f"q{j}"], env[f"qb{j}"] = qj, qbj
        qj, qbj = qj.d(inu) - sig * qj, qbj.d(inu) + sig * qbj
    a = q + qb - t * (dl * num.fr(Fraction(1, 2))) - t.d(inu) * ti * num.fr(Fraction(1, 2))
    env["a"] = a
    return env, dl


def constants(par, num):
    """hF, hFF, lFF, hFFF from the order-0 equations at the helix (t0, q0) with omF, omG, lFG, lGG given."""
    t0, qR, qI, omF, omG, lFG, lGG = par
    zero = Cx(num.fr(0), num.fr(0))
    z0 = zero
    env, dl = build(t0, qR, qI, (z0, z0, z0), (num.fr(0), z0), Cx(num.fr(0), num.fr(1)), num, zero)
    a, t, q = env["a"], env["t"], env["q0"]
    hF = (a * a + t * q * dl * 2).c[0]
    cs = {k: zero for k in CONSTS}
    cs.update(_num=num, dl=dl, hF=hF, omF=Cx(omF, num.fr(0)), omG=Cx(omG, num.fr(0)), lFG=Cx(lFG, num.fr(0)),
              lGG=Cx(lGG, num.fr(0)))
    c3 = eval_row(ROWS["C3"], env, cs, zero).c[0]
    cs["hFF"] = c3 * t0 * t0                     # C3 = C3|_{hFF=0} - hFF ti^2
    w11 = eval_row(ROWS["W11"], env, cs, zero).c[0]
    cs["lFF"] = w11 * t0 / (dl * 2)              # W11 = W11|_{lFF=0} - 2 dl lFF ti
    r0 = eval_row(ROWS["R0_Xi"], env, cs, zero).c[0]
    cs["hFFF"] = r0                              # R0 = Xi4 - hFFF
    return cs


def realify(cs, num):
    """Replace the solved constants by their real parts; return the size of the imaginary parts dropped."""
    im = []
    for k in ("hF", "hFF", "lFF", "hFFF"):
        im.append(cs[k].im)
        cs[k] = Cx(cs[k].re, cs[k].re * 0)
    return im


def rows_at(par, cs, amps, second, inu, num, names=("E1", "C3", "W11", "R0_Xi")):
    zero = Cx(num.fr(0), num.fr(0))
    t0, qR, qI = par[:3]
    env, dl = build(t0, qR, qI, amps, second, inu, num, zero)
    out = {}
    a, t, q = env["a"], env["t"], env["q0"]
    if "E1" in names:
        out["E1"] = a.d(inu) - cs["hF"] + a * a + t * q * dl * 2
    for nm in names:
        if nm != "E1":
            out[nm] = eval_row(ROWS[nm], env, cs, zero)
    out["a"] = a
    return out


def linmat(par, cs, inu, num, slot=1):
    """3x3 matrix of the linearised E1, C3, W11 at frequency inu (z^1 coefficients), and the R0 row (3 entries);
    columns: perturbations of t, q, qb."""
    zero = Cx(num.fr(0), num.fr(0))
    one = Cx(num.fr(1), num.fr(0))
    sec = (num.fr(0), zero)
    cols, rcol = [], []
    for k in range(3):
        amps = [zero, zero, zero]; amps[k] = one
        r = rows_at(par, cs, amps, sec, inu, num)
        cols.append([r["E1"].c[slot], r["C3"].c[slot], r["W11"].c[slot]])
        rcol.append(r["R0_Xi"].c[slot])
    M = [[cols[j][i] for j in range(3)] for i in range(3)]
    return M, rcol


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def cross(r1, r2):
    return [r1[1] * r2[2] - r1[2] * r2[1], r1[2] * r2[0] - r1[0] * r2[2], r1[0] * r2[1] - r1[1] * r2[0]]


def solve3(M, b):
    d = det3(M)
    out = []
    for k in range(3):
        Mk = [[(b[i] if j == k else M[i][j]) for j in range(3)] for i in range(3)]
        out.append(det3(Mk) / d)
    return out


def dot(r, v):
    return r[0] * v[0] + r[1] * v[1] + r[2] * v[2]


def analyse(par, nu, num, rows_for_kernel=(0, 1)):
    """At the helix par = (t0, qR, qI, omF, omG, lFG, lGG) and frequency nu: det M(i nu), the kernel (cross product of
    two rows), R0 on the kernel, the second-order harmonic-0 solve, beta, g2."""
    zero = Cx(num.fr(0), num.fr(0))
    cs = constants(par, num)
    imag = realify(cs, num)
    inu = Cx(num.fr(0) * nu, nu)
    M, rlin = linmat(par, cs, inu, num)
    dM = det3(M)
    i1, i2 = rows_for_kernel
    v = cross(M[i1], M[i2])                      # kernel vector when det = 0 (T, A, C)
    r0v = dot(rlin, v)
    # order 2, harmonic 0: M(0) y + b = 0, y = (tau2, rho, conj rho)
    r2 = rows_at(par, cs, v, (num.fr(0), zero), inu, num)
    b = [r2["E1"].c[4], r2["C3"].c[4], r2["W11"].c[4]]
    M0, r0lin0 = linmat(par, cs, Cx(num.fr(0), num.fr(0)), num)
    y = solve3(M0, [-x for x in b])
    beta = r2["R0_Xi"].c[4] + dot(r0lin0, y)
    ad = r2["a"].d(inu)
    g2 = ad.c[1].abs2() + ad.c[2].abs2()
    vn = v[0].abs2() + v[1].abs2() + v[2].abs2()
    rn = rlin[0].abs2() + rlin[1].abs2() + rlin[2].abs2()
    return dict(cs=cs, imag=imag, M=M, det=dM, v=v, r0v=r0v, rlin=rlin, b=b, y=y, beta=beta, g2=g2, vn=vn, rn=rn,
                M0=M0, res=[r2["E1"].c[1], r2["C3"].c[1], r2["W11"].c[1]])
