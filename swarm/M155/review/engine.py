#!/usr/bin/env python3
"""Referee of M155: an independent evaluation engine for the twisted rows at a curve place.

Not shared with check.py or the lane's generators.  Design (different from check.py's Lemma-C1 series):
  * every quantity is a SCALED series  p^(-s) * F,  F a dense list of length M of polynomials (F mod p^M);
  * t = p^e; the chart series X, L, W (bounded) enter as x = p^(-sx) X, l = p^(-sl) L, w = p^(-sw) W;
  * D(p) = p^(1+kappa) Phi with Phi = -L/e, kappa = -sl  (from D t = -l t);
    D(p^-s F) = p^-(s-kappa) * Phi * [ sum_i p^i (i F_i + dJ F_i) - s F ]   (dJ: the jet shift J_j -> J_(j+1));
    this operator maps F mod p^M to D(F) mod p^M, so every coefficient below M (scaled) is exact;
  * twisted jets (clause T): sigma = dl t + 2 w, c_[j+1] = D c_[j] - sigma c_[j], d_[j+1] = D d_[j] + sigma d_[j];
  * the cleared residuals come from twist_rows.py (Singular), as polynomials in t,c,d,a,T1,A1,C_j,E_j.
Formal charts (clause P): X = J_{X,0} etc. (exact), the jets J_{k,j} = theta^j S_k, dJ J_{k,j} = J_{k,j+1}.
Finite charts (clause C): X = sum_{i<M} x_i p^i with symbols (zero at the gaps of a semigroup), dJ = 0.
"""
import json
import re
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
CONSTS = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
TW = ["t", "c", "d", "a", "T1", "A1"] + [f"C{j}" for j in range(1, 8)] + [f"E{j}" for j in range(1, 8)]
NAMES = ["R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40", "Du", "Dv", "De", "Da"]

_TERM = re.compile(r"([+-]?)([^+-]+)")


def parse_terms(s):
    """Singular polynomial string -> list of (Fraction, {var: exp})"""
    s = s.replace(" ", "")
    out = []
    for sign, body in _TERM.findall(s):
        co = Fraction(-1 if sign == "-" else 1)
        mono = {}
        for f in body.split("*"):
            if re.fullmatch(r"\d+(/\d+)?", f):
                co *= Fraction(f)
            else:
                m = re.fullmatch(r"([A-Za-z][A-Za-z0-9_]*)(\^(\d+))?", f)
                assert m, f
                mono[m.group(1)] = mono.get(m.group(1), 0) + int(m.group(3) or 1)
        out.append((co, mono))
    return out


class Eng:
    def __init__(self, names, M, e, shifts, kappa, jets=None):
        """names: evaluation-ring variables (must include CONSTS); M: scaled truncation; e: t = p^e;
        shifts: dict series -> s; kappa: D(p) = p^(1+kappa) Phi; jets: dict J_{k,j} -> J_{k,j+1} (formal charts)"""
        self.ctx = fmpq_mpoly_ctx.get(tuple(names), "degrevlex")
        self.g = dict(zip(names, self.ctx.gens()))
        self.names = names
        self.M, self.e, self.kappa = M, e, kappa
        self.shifts = shifts
        self.jets = jets or {}
        self.zero = self.ctx.constant(0)
        self.one = self.ctx.constant(1)

    # ---- scaled series: (F list of length M, s)
    def const(self, poly, s=0):
        F = [self.zero] * self.M
        F[0] = poly
        return (F, s)

    def mono(self, k, poly=None):
        """poly * p^k (k >= 0), shift 0"""
        F = [self.zero] * self.M
        if k < self.M:
            F[k] = self.one if poly is None else poly
        return (F, 0)

    def series(self, coeffs, s):
        F = [self.zero] * self.M
        for i, c in enumerate(coeffs[: self.M]):
            F[i] = c
        return (F, s)

    def _up(self, F, k):
        return ([self.zero] * k + F)[: self.M] if k else F

    def add(self, a, b, sb=1):
        S = max(a[1], b[1])
        Fa, Fb = self._up(a[0], S - a[1]), self._up(b[0], S - b[1])
        return ([x + sb * y for x, y in zip(Fa, Fb)], S)

    def sub(self, a, b):
        return self.add(a, b, -1)

    def scale(self, a, c):
        return ([x * c for x in a[0]], a[1])

    def mul(self, a, b):
        Fa, Fb = a[0], b[0]
        M = self.M
        out = [self.zero] * M
        ia = [i for i in range(M) if Fa[i] != 0]
        ib = [j for j in range(M) if Fb[j] != 0]
        for i in ia:
            x = Fa[i]
            for j in ib:
                if i + j >= M:
                    break
                out[i + j] = out[i + j] + x * Fb[j]
        return (out, a[1] + b[1])

    def dJ(self, f):
        if not self.jets or f == 0:
            return self.zero
        out = self.zero
        for v, w in self.jets.items():
            if f.degrees()[self.names.index(v)] > 0:
                assert w is not None, f"jet order exceeded at {v}"
                out = out + f.derivative(v) * self.g[w]
        return out

    def D(self, a):
        F, s = a
        G = [fmpq(i - s) * F[i] + self.dJ(F[i]) for i in range(self.M)]
        return self.mul(self.Phi, (G, s - self.kappa))

    # ---- the chart
    def setup(self, X, L, W, wform="w"):
        """X, L, W: scaled series of x, l, w (w = c - d)"""
        e = self.e
        self.Phi = self.scale(L, fmpq(-1, e))
        self.Phi = (self.Phi[0], 0)          # Phi = -L/e (the bounded series), shift 0
        assert L[1] == -self.kappa
        t = self.mono(e)
        dl = self.g["dl"]
        x, l, w = X, L, W
        half = fmpq(1, 2)
        xl = self.sub(x, self.scale(l, half))
        c = self.scale(self.add(xl, w), half)
        d = self.scale(self.sub(xl, w), half)
        a = self.sub(x, self.scale(t, dl * half))
        sigma = self.add(self.scale(t, dl), self.scale(w, fmpq(2)))
        self.base = {"t": t, "c": c, "d": d, "a": a}
        self.sigma = sigma
        self._C, self._E = [c], [d]
        self.vals = dict(self.base)

    def get(self, v):
        if v in self.vals:
            return self.vals[v]
        if v == "T1":
            self.vals[v] = self.D(self.base["t"])
        elif v == "A1":
            self.vals[v] = self.D(self.base["a"])
        else:
            j = int(v[1:])
            lst, sg = (self._C, -1) if v[0] == "C" else (self._E, 1)
            while len(lst) <= j:
                nxt = self.D(lst[-1])
                prod = self.mul(self.sigma, lst[-1])
                lst.append(self.add(nxt, prod, sg))
            self.vals[v] = lst[j]
        return self.vals[v]

    def evaluate(self, poly_str):
        """the cleared residual (Singular string in TW + CONSTS) at the chart: a scaled series"""
        terms = parse_terms(poly_str)
        groups = {}
        for co, mono in terms:
            key = tuple(sorted((v, e) for v, e in mono.items() if v in TW))
            cm = self.ctx.constant(fmpq(co.numerator, co.denominator))
            for v, e in mono.items():
                if v not in TW:
                    assert v in CONSTS, v
                    cm = cm * self.g[v] ** e
            groups[key] = groups.get(key, self.zero) + cm
        pw = {}

        def power(v, k):
            if (v, k) not in pw:
                pw[(v, k)] = self.get(v) if k == 1 else self.mul(power(v, k - 1), self.get(v))
            return pw[(v, k)]
        pref = {(): None}

        def prod(key):
            if key in pref:
                return pref[key]
            h = prod(key[:-1])
            r = power(*key[-1]) if h is None else self.mul(h, power(*key[-1]))
            pref[key] = r
            return r
        total = None
        for key in sorted(groups):
            cm = groups[key]
            if cm == 0:
                continue
            b = prod(key)
            term = self.const(cm) if b is None else self.scale(b, cm)
            total = term if total is None else self.add(total, term)
        return total

    @staticmethod
    def coeff_at(ser, m):
        """coefficient of p^m of the scaled series (exact iff m + s < M)"""
        F, s = ser
        i = m + s
        assert i < len(F), (m, s, len(F))
        return F[i] if i >= 0 else F[0] * 0


def load_twisted():
    return json.loads((HERE / "twisted_rows.json").read_text())


class EngP(Eng):
    """The same engine with per-object precision (Lemma C1 in scaled coordinates): a scaled series (F, s) is known
    mod p^len(F) (F[i] exact for i < len(F)); the chart series are given with N known coefficients (unknown tail).
    Products are known mod p^min(La + mu_b, Lb + mu_a) (mu = first nonzero index), sums mod the smaller length
    after the shift, D keeps the length (D maps p^L into p^L) and then multiplies by Phi."""

    @staticmethod
    def _mu(F):
        for i, x in enumerate(F):
            if x != 0:
                return i
        return len(F)

    def const(self, poly, s=0):
        return ([poly], s) if False else ([poly] + [self.zero] * (self.M - 1), s)

    def mono(self, k, poly=None):
        F = [self.zero] * (k + 1)
        F[k] = self.one if poly is None else poly
        return (F + [self.zero] * max(0, self.M - k - 1), 0)    # t = p^e is exact: long zero tail

    def series(self, coeffs, s):
        return (list(coeffs), s)

    def _up(self, F, k):
        return [self.zero] * k + F if k else F

    def add(self, a, b, sb=1):
        S = max(a[1], b[1])
        Fa, Fb = self._up(a[0], S - a[1]), self._up(b[0], S - b[1])
        L = min(len(Fa), len(Fb))
        return ([x + sb * y for x, y in zip(Fa[:L], Fb[:L])], S)

    def mul(self, a, b):
        Fa, Fb = a[0], b[0]
        L = min(len(Fa) + self._mu(Fb), len(Fb) + self._mu(Fa), self.M)
        out = [self.zero] * L
        ia = [i for i in range(min(len(Fa), L)) if Fa[i] != 0]
        ib = [j for j in range(min(len(Fb), L)) if Fb[j] != 0]
        for i in ia:
            x = Fa[i]
            for j in ib:
                if i + j >= L:
                    break
                out[i + j] = out[i + j] + x * Fb[j]
        return (out, a[1] + b[1])

    def D(self, a):
        F, s = a
        G = [fmpq(i - s) * F[i] + self.dJ(F[i]) for i in range(len(F))]
        return self.mul(self.Phi, (G, s - self.kappa))
