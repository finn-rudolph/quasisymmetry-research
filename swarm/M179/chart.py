"""Fast-pole chart t = 1/kappa with weighted (normalized) truncated series.

A function f of weight w is stored as its normalized series N(f) = t^w f, truncated at degree D.  Weights: kappa 1,
1/kappa -1, x = -sigma 0, z = (tau-I2)/nu 0, l = t kappa'/(nu kappa) 0 (the speed L of the brief).  With
D_s = nu l kappa E, E = -t d/dt (degree preserving), D_s raises the weight by one and
    N(D_s f) = nu l (w N(f) + E N(f)).
Hence [t^j] N(f) depends only on jets of index <= j, for every differential polynomial f, and truncation at degree D
is exact through degree D (no loss under differentiation).

Coefficients are polynomials (flint stand-in or python-flint) in J, Js, nu, ni, the jets X_i, L_i, Z_i and the
profile constants, reduced modulo J^2+1, Js^2+1, nu*ni-1.
"""
from flint import fmpq_mpoly_ctx, Ordering, fmpq

PROF = "b20 b11 b02 c30 c21 c12 c03 e40 e31 e22 e13 e04 g50 g41 g32 g23 g14 g05 j2 j4 I2 I4 I6 pp pp2 pp4".split()


class Chart:
    def __init__(self, D):
        self.D = D
        jets = [f"{s}{j}" for s in "XLZ" for j in range(D + 1)]
        self.names = ["J", "Js", "nu", "ni", "K", "d", "dX", "dL", "dZ", "t"] + jets + PROF
        self.ctx = fmpq_mpoly_ctx.get(self.names, Ordering.lex)
        self.g = dict(zip(self.names, self.ctx.gens()))
        self.idx = {s: i for i, s in enumerate(self.names)}
        self.one, self.zero = self.ctx.constant(1), self.ctx.constant(0)
        sh = self.ctx.shift
        self._J, self._Js = 1 << sh[self.idx["J"]], 1 << sh[self.idx["Js"]]
        self._sJ, self._sJs = sh[self.idx["J"]], sh[self.idx["Js"]]
        self._snu, self._sni = sh[self.idx["nu"]], sh[self.idx["ni"]]
        self._nuni = (1 << self._snu) + (1 << self._sni)

    # ------------------------------------------------------------------ coefficient reduction
    def red(self, p):
        from flint import _clean, modulus
        mod = modulus()
        out = {}
        M = 0xFFFF
        sJ, sJs, snu, sni = self._sJ, self._sJs, self._snu, self._sni
        for k, c in p.d.items():
            eJ = (k >> sJ) & M
            if eJ >= 2:
                h = eJ // 2
                k -= (2 * h) << sJ
                if h & 1:
                    c = -c
            eJ = (k >> sJs) & M
            if eJ >= 2:
                h = eJ // 2
                k -= (2 * h) << sJs
                if h & 1:
                    c = -c
            m = min((k >> snu) & M, (k >> sni) & M)
            if m:
                k -= m * self._nuni
            out[k] = out.get(k, 0) + c
        o = self.ctx._p(_clean(out)) if hasattr(self.ctx, "_p") else None
        return o

    # ------------------------------------------------------------------ series
    def S(self, coeffs):
        out = [self.zero] * (self.D + 1)
        for i, c in enumerate(coeffs[: self.D + 1]):
            out[i] = c if not isinstance(c, (int,)) else self.ctx.constant(c)
        return out

    def add(self, a, b):
        return [x + y for x, y in zip(a, b)]

    def scale(self, a, c):
        return [self.red(x * c) for x in a]

    def mul(self, a, b, D=None):
        D = self.D if D is None else D
        out = []
        for m in range(D + 1):
            acc = self.zero
            for i in range(m + 1):
                if a[i] and b[m - i]:
                    acc = acc + a[i] * b[m - i]
            out.append(self.red(acc))
        return out + [self.zero] * (self.D - D)

    def E(self, a):
        return [x * (-i) for i, x in enumerate(a)]

    def shift(self, a, g):
        return [self.zero] * g + a[: self.D + 1 - g] if g <= self.D else [self.zero] * (self.D + 1)

    def tpow(self, g):
        return self.shift(self.S([1]), g)

    def deriv(self, N, w, ell, nu):
        """N(D_s f) for f of weight w."""
        return self.scale(self.mul(ell, self.add(self.scale(N, w) if w else [self.zero] * (self.D + 1), self.E(N))), nu)


class FastState:
    """x, l, z with symbolic jets; L0 = J ni/2."""

    def __init__(self, ch):
        self.ch = ch
        g, D = ch.g, ch.D
        self.x = ch.S([g[f"X{i}"] for i in range(D + 1)])
        self.ell = ch.S([ch.red(g["J"] * g["ni"] / 2)] + [g[f"L{i}"] for i in range(1, D + 1)])
        self.z = ch.S([g[f"Z{i}"] for i in range(D + 1)])
        self.nu = g["nu"]

    def ric(self):
        ch = self.ch
        x, ell, z = self.x, self.ell, self.z
        inner = self.ch.add(self.ch.add(ch.S([1]), ch.mul(x, x)), ch.add(ch.tpow(4), ch.scale(ch.shift(z, 2), 2)))
        return ch.add(ch.mul(ell, ch.E(x)), ch.scale(ch.shift(inner, 1), -1))


def m23_jets(ch, st, pmax=7):
    """normalized series and weights of M23 EngineP's jet coordinates."""
    nu = st.nu
    out = {"k0": (1, ch.S([1])), "L": (-1, ch.S([1])), "k1": (2, ch.scale(st.ell, nu))}
    P = ch.scale(ch.add(st.ell, ch.shift(st.x, 1)), nu)
    T = ch.scale(ch.add(st.z, ch.tpow(2)), nu)
    for j in range(pmax + 1):
        out[f"P{j}"] = (j + 1, P)
        out[f"T{j}"] = (j, T)
        P = ch.deriv(P, j + 1, st.ell, nu)
        T = ch.deriv(T, j, st.ell, nu)
    return out


def pullback(ch, poly, jets, scalars, D=None, W=None):
    """t^W poly as a truncated series.  jets: name -> (weight, normalized series); scalars: name -> name in chart.
    Returns (W, series, maxweight)."""
    D = ch.D if D is None else D
    names = poly.ctx.names
    sh = poly.ctx.shift
    M = 0xFFFF
    jet_ix = [(i, n) for i, n in enumerate(names) if n in jets]
    sc_ix = [(i, ch.idx[scalars[n]]) for i, n in enumerate(names) if n in scalars]
    omask = 0
    for i, n in enumerate(names):
        if n not in jets and n not in scalars:
            omask |= M << sh[i]
    blocks = {}
    for k, c in poly.d.items():
        assert not k & omask, "unexpected variable in row"
        w = 0
        pat = []
        for i, n in jet_ix:
            e = (k >> sh[i]) & M
            if e:
                w += e * jets[n][0]
                pat.append((n, e))
        sk = 0
        for i, j in sc_ix:
            e = (k >> sh[i]) & M
            if e:
                sk += e << ch.ctx.shift[j]
        key = (w, tuple(pat))
        b = blocks.setdefault(key, {})
        b[sk] = b.get(sk, 0) + c
    top = max(w for w, _ in blocks)
    W = top if W is None else W
    powers = {}

    def power(n, e):
        if (n, e) not in powers:
            powers[n, e] = jets[n][1] if e == 1 else ch.mul(power(n, e - 1), jets[n][1], D)
        return powers[n, e]
    # memory: only single-jet powers are cached; a shared-prefix cache is kept for the current pattern only
    out = [ch.zero] * (ch.D + 1)
    prefix = {}
    for (w, pat), b in sorted(blocks.items(), key=lambda kv: kv[0][1]):
        gap = W - w
        if gap > D:
            continue
        assert gap >= 0, (W, w)
        sc = ch.red(spec(ch.ctx.from_dict(b)))
        if not sc:
            continue
        deg = D - gap
        ser = ch.S([1])
        keep = {}
        for i in range(len(pat)):
            key = (pat[: i + 1], deg)
            if key in prefix:
                ser = prefix[key]
            else:
                ser = ch.mul(ser, power(*pat[i]), deg)
            keep[key] = ser
        prefix = keep
        for m in range(deg + 1):
            if ser[m]:
                out[m + gap] = out[m + gap] + ch.red(ser[m] * sc)
    return W, out, top


SPEC = {}


def spec(p):
    """specialize profile constants (mod-p runs); identity when SPEC is empty."""
    if not SPEC:
        return p
    return p.subs(SPEC)
