"""M137 face engine: raw rows on the symmetric Frenet section, with every exponent a ring symbol.

Section (X75 referee, swarm/X75/review/alt1_frenet.py docstring; beta = 1 by a constant dilation):
    K = Kb = kap = k^(1/2), u = ub = 1/kap, a = x + 1/k, b = x - 1/k, g = a kap, gb = b kap,
    i tau = sp = (1/k - z)/2, Q^F = (a - l/2 - sp)/2, Qb^F = (b - l/2 + sp)/2,
    Q_{j+1} = (D + 2 sp) Q_j, Qb_{j+1} = (D - 2 sp) Qb_j,
    D x = hF - x^2 + z/k   (the level-2 slope equation; it *defines* z), D k = l k, D = l E, E = k d/dk.
Rows: X64's C3 and the twelve level-4/5 rows of X73's res_L45.json (loader of the X75 referee, bishop_series.py).
They are gauge homogeneous, so their values here are units times their Bishop values.

A *spec* chooses how x, l, z (and possibly other unknowns) are written as  monomial * leading function, where a
monomial is a product of symbols m with E m = e_m m (e_m a ring symbol or a rational), each with an inverse symbol.
Leading functions phi tend to nonzero (or zero, where allowed) limits; their Euler derivatives E^j phi, j >= 1, are
the *corrections*, symbols that tend to 0 at a Puiseux place.  D phi_j = l phi_{j+1}.  A leading function whose
derivative is fixed by an equation (x through the slope equation) gets an explicit D rule and no corrections.

The k-order of a monomial kap^a prod m^(b_m) is a/2 + sum b_m e_m.  groups(f) returns {(a, b_m...): terms}.
"""
import sys
import time
from fractions import Fraction
from pathlib import Path

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "swarm/X75/review"))
from bishop_series import CONSTS, load_rows  # noqa: E402

ROWS = None


def rows():
    global ROWS
    if ROWS is None:
        ROWS = load_rows()
    return ROWS


class Engine:
    """monos: list of (name, elog) with elog a string naming a ring symbol or a Fraction.
    funcs: list of (name, ncorr): leading functions with ncorr Euler-derivative symbols name1..name<ncorr>.
    params: extra ring symbols (exponent symbols etc.).
    build(G) -> dict with ring elements 'x', 'l', 'z', 'hF', and 'Drules' {name: element} for functions without
    corrections (their D), constants fixed in 'fix' {const: element}."""

    def __init__(self, monos, funcs, params, build, NJ=7):
        self.monos = monos
        self.funcs = funcs
        names = ["kap", "kapi"]
        for m, _ in monos:
            names += [m, m + "i"]
        names += list(params)
        self.corr = []
        for f, nc in funcs:
            names.append(f)
            for j in range(1, nc + 1):
                names.append(f"{f}{j}")
                self.corr.append(f"{f}{j}")
        names += CONSTS
        self.names = names
        self.R = fmpq_mpoly_ctx.get(tuple(names))
        self.G = dict(zip(names, self.R.gens()))
        self.idx = {n: i for i, n in enumerate(names)}
        G = self.G
        self.units = [G["kap"] * G["kapi"] - 1] + [G[m] * G[m + "i"] - 1 for m, _ in monos]
        spec = build(G, self)
        self.spec = spec
        l = spec["l"]
        half = self.C(Fraction(1, 2))
        rhs = {"kap": l * G["kap"] * half, "kapi": -l * G["kapi"] * half}
        for m, e in monos:
            ee = (-G[e[1:]] if e.startswith("-") else G[e]) if isinstance(e, str) else self.C(e)
            rhs[m] = ee * l * G[m]
            rhs[m + "i"] = -ee * l * G[m + "i"]
        for f, nc in funcs:
            if nc == 0:
                rhs[f] = spec["Drules"][f]
            else:
                rhs[f] = l * G[f"{f}1"]
                for j in range(1, nc):
                    rhs[f"{f}{j}"] = l * G[f"{f}{j + 1}"]
        self.rhs = {n: self.red(v) for n, v in rhs.items()}
        self.top_corr = [f"{f}{nc}" for f, nc in funcs if nc > 0]
        self.NJ = NJ
        self.fix = spec.get("fix", {})

    def C(self, v):
        v = Fraction(v)
        return self.R.constant(fmpq(v.numerator, v.denominator))

    def red(self, f):
        for u in self.units:
            f = f % u
        return f

    def D(self, f):
        out = self.R.constant(0)
        if f == 0:
            return out
        deg = f.degrees()
        for n in self.top_corr:
            assert deg[self.idx[n]] == 0, f"raise the number of corrections of {n}"
        for n, v in self.rhs.items():
            if deg[self.idx[n]] == 0:
                continue
            out += f.derivative(self.idx[n]) * v
        return self.red(out)

    def jets(self):
        G, s = self.G, self.spec
        half = self.C(Fraction(1, 2))
        x, l, z = s["x"], s["l"], s["z"]
        kap, kapi = G["kap"], G["kapi"]
        spn = self.red((kapi ** 2 - z) * half)
        A, B = self.red(x + kapi ** 2), self.red(x - kapi ** 2)
        base = {"K0": kap, "Kb0": kap, "u0": kapi, "ub0": kapi, "g0": self.red(A * kap), "gb0": self.red(B * kap)}
        q = self.red((A - l * half - spn) * half)
        qb = self.red((B - l * half + spn) * half)
        for j in range(self.NJ):
            base[f"Q{j}"], base[f"Qb{j}"] = q, qb
            if j + 1 < self.NJ:
                q = self.red(self.D(q) + 2 * spn * q)
                qb = self.red(self.D(qb) - 2 * spn * qb)
        self.base = base
        self.spn = spn
        return base

    def evalrow(self, terms):
        cache = self._cache
        tot = self.R.constant(0)
        for c, fac in terms:
            t = self.C(c)
            for v, e in fac:
                if v in CONSTS:
                    t = t * (self.fix[v] if v in self.fix else self.G[v]) ** e
                    continue
                if (v, e) not in cache:
                    cache[(v, e)] = self.red(self.base[v] ** e)
                t = self.red(t * cache[(v, e)])
            tot += t
        return self.red(tot)

    def all_rows(self, want=None, contractions=True):
        self._cache = {}
        self.jets()
        rr = rows()
        names = want or (["C3"] + [n for n in rr if n != "C3"])
        S = {n: self.evalrow(rr[n]) for n in names}
        if "L5_W12" in S and "L5_W21" in S:
            S["P"] = S["L5_W12"] + S["L5_W21"]
            S["N"] = S["L5_W12"] - S["L5_W21"]
        if contractions:
            from math import comb
            for n in (3, 4):
                hs = [S.get(f"L{n + 1}_H{j}{n - j}") for j in range(n + 1)]
                if any(h is None for h in hs):
                    continue
                for p in range(n + 1):
                    acc = self.R.constant(0)
                    for j in range(n + 1):
                        m = sum(comb(j, b) * comb(n - j, p - b) * (-1) ** (p - b)
                                for b in range(max(0, p - (n - j)), min(p, j) + 1))
                        if m:
                            acc += hs[j] * m
                    S[f"H{n}_{p}"] = acc
        return S

    # ---------------------------------------------------------------- grouping
    def key(self, e):
        k = [int(e[self.idx["kap"]]) - int(e[self.idx["kapi"]])]
        for m, _ in self.monos:
            k.append(int(e[self.idx[m]]) - int(e[self.idx[m + "i"]]))
        return tuple(k)

    def groups(self, f):
        out = {}
        mon_idx = [self.idx[n] for n in ["kap", "kapi"] + [v for m, _ in self.monos for v in (m, m + "i")]]
        for e, c in zip(f.monoms(), f.coeffs()):
            k = self.key(e)
            e2 = list(e)
            for i in mon_idx:
                e2[i] = 0
            out.setdefault(k, []).append((tuple(e2), c))
        return out

    def has_corr(self, terms):
        ci = [self.idx[c] for c in self.corr]
        return any(any(e[i] for i in ci) for e, _ in terms)

    def to_sympy(self, terms, drop_corr=False, syms=None):
        syms = syms or {n: sp.Symbol(n) for n in self.names}
        ci = set(self.idx[c] for c in self.corr)
        tot = 0
        for e, c in terms:
            if drop_corr and any(e[i] for i in ci):
                continue
            t = sp.Rational(int(c.p), int(c.q))
            for i, n in enumerate(self.names):
                if e[i]:
                    t *= syms[n] ** int(e[i])
            tot += t
        return sp.expand(tot)


def order(key, ev):
    """k-order of a group key at exponent values ev (list matching monos)."""
    o = Fraction(key[0], 2)
    for b, e in zip(key[1:], ev):
        o += b * Fraction(e)
    return o
