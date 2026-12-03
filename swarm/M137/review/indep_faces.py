"""Referee's independent face check for M137 (own code), at fixed rational exponents, in X73's section K = 1.

Why a second section: M137 computes every face in the symmetric Frenet section K = Kb = sqrt(k).  Here the jets are
built in the section K = 1 (gauge factor lambda = k^(-1/2), derived by the referee from the Frenet one and checked
against X73's formulas):
    K0 = 1, Kb0 = k, u0 = 1, ub0 = 1/k, g0 = x + 1/k, gb0 = k x - 1,
    Q0 = (2x - l + 1/k + z)/(4k), Qb0 = k (2x - l - 1/k - z)/4,
    Q_{j+1} = (D + A) Q_j, Qb_{j+1} = (D - A) Qb_j, A = l + 1/k - z,
    D x = hF - x^2 + z/k (slope equation), D = l E, E = k d/dk, beta = 1.
Rows: X64's C3 and X73's res_L45.json, read by an own loader (factor I of the W rows stripped).  Each row is gauge
homogeneous of weight w (K, g, ub: 1; Kb, gb, u: -1; Q: 2; Qb: -2; checked term by term), so its Frenet value is
k^(w/2) times its value here; P = W12 + W21 and N = W12 - W21 are formed from the Frenet-normalized rows.

At a fixed rational exponent point everything is a Laurent polynomial in s = k^(1/Nd) with coefficients polynomial in
the leading functions and their Euler-derivative corrections (symbols).  The face of a row is the coefficient of the
largest power of s, read at corrections 0 (leading functions at their limits).  The faces are compared with M137's
(its own engine, imported only for this comparison), and decided independently by Singular (unit ideal with the
guards; profile constants free, or fixed as in M137's stage 2).

    swarm/sw run M137 swarm/M137/review/indep_faces.py [subset] > swarm/M137/review/indep_faces.txt
"""
import json
import sys
import time
from fractions import Fraction as F
from math import lcm
from pathlib import Path

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from qslib import singular  # noqa: E402

CONSTS = "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
WEIGHT = {"K0": 1, "Kb0": -1, "u0": -1, "ub0": 1, "g0": 1, "gb0": -1}
for _j in range(7):
    WEIGHT[f"Q{_j}"] = 2
    WEIGHT[f"Qb{_j}"] = -2
WANT = ["C3", "L4_W11", "L5_W12", "L5_W21", "L4_H03", "L5_H04"]
ROWS = ["C3", "L4_W11", "P", "N", "L4_H03", "L5_H04"]
t00 = time.time()


def load_rows():
    rows = {}
    expr = sp.sympify((ROOT / "swarm/X64/lane/polys/C3.txt").read_text().replace("^", "**"))
    P = sp.Poly(expr)
    rows["C3"] = [(F(int(c.p), int(c.q)), [(str(g), e) for g, e in zip(P.gens, mon) if e]) for mon, c in P.terms()]
    raw = json.loads((ROOT / "swarm/X73/brief/res_L45.json").read_text())
    for name in WANT[1:]:
        out = []
        for n, d, fac in raw[name]:
            dd = dict((v, e) for v, e in fac)
            if "_W" in name:
                assert dd.pop("I") == 1
            else:
                assert "I" not in dd
            out.append((F(n, d), sorted(dd.items())))
        rows[name] = out
    weights = {}
    for name, terms in rows.items():
        ws = {sum(WEIGHT.get(v, 0) * e for v, e in fac) for _, fac in terms}
        assert len(ws) == 1, (name, ws)
        weights[name] = ws.pop()
    return rows, weights


ROWDATA, WEIGHTS = load_rows()


class Point:
    """A family at a fixed exponent point.  funcs: [(name, ncorr)]; ncorr = 0: D given by build's 'D' dict.
    exps: rational exponents used (to fix the denominator)."""

    def __init__(self, exps, funcs, build, fix=None, NC=8):
        den = 2
        for e in exps:
            den = lcm(den, F(e).denominator)
        self.N = den
        names = ["s", "si"]
        self.corr = []
        self.funcs = funcs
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
        self.unit = self.G["s"] * self.G["si"] - 1
        self.fix = dict(fix or {})
        spec = build(self)
        for k_, v_ in spec.get("fix", {}).items():
            self.fix.setdefault(k_, self.c(v_))
        self.x, self.l, self.z = spec["x"], spec["l"], spec["z"]
        G, l = self.G, self.l
        rhs = {"s": l * G["s"] * self.c(F(1, self.N)), "si": -l * G["si"] * self.c(F(1, self.N))}
        for f, nc in funcs:
            if nc == 0:
                rhs[f] = spec["D"][f]
            else:
                rhs[f] = l * G[f"{f}1"]
                for j in range(1, nc):
                    rhs[f"{f}{j}"] = l * G[f"{f}{j + 1}"]
        self.rhs = {n: self.red(v) for n, v in rhs.items()}
        self.top_corr = [f"{f}{nc}" for f, nc in funcs if nc]

    def c(self, v):
        v = F(v)
        return self.R.constant(fmpq(v.numerator, v.denominator))

    def red(self, f):
        return f % self.unit

    def kp(self, e):
        """k^e as s-monomial"""
        n = F(e) * self.N
        assert n.denominator == 1, (e, self.N)
        n = int(n)
        return self.G["s"] ** n if n >= 0 else self.G["si"] ** (-n)

    def D(self, f):
        out = self.R.constant(0)
        if f == 0:   # an identically vanishing component (flint gives degrees -1 for 0)
            return out
        deg = f.degrees()
        for n in self.top_corr:
            assert deg[self.idx[n]] == 0, "more corrections needed"
        for n, v in self.rhs.items():
            if deg[self.idx[n]]:
                out += f.derivative(self.idx[n]) * v
        return self.red(out)

    def const(self, n):
        return self.fix[n] if n in self.fix else self.G[n]

    def rows(self):
        x, l, z = self.x, self.l, self.z
        k, ik = self.kp(1), self.kp(-1)
        A = self.red(l + ik - z)
        q4 = self.c(F(1, 4))
        base = {"K0": self.R.constant(1), "Kb0": k, "u0": self.R.constant(1), "ub0": ik,
                "g0": self.red(x + ik), "gb0": self.red(k * x - 1)}
        Q = self.red((2 * x - l + ik + z) * ik * q4)
        Qb = self.red(k * (2 * x - l - ik - z) * q4)
        for j in range(7):
            base[f"Q{j}"], base[f"Qb{j}"] = Q, Qb
            if j < 6:
                Q = self.red(self.D(Q) + A * Q)
                Qb = self.red(self.D(Qb) - A * Qb)
        cache = {}
        out = {}
        for name in WANT:
            tot = self.R.constant(0)
            for c, fac in ROWDATA[name]:
                t = self.c(c)
                for v, e in fac:
                    if v in CONSTS:
                        t = t * self.const(v) ** e
                        continue
                    if (v, e) not in cache:
                        cache[(v, e)] = self.red(base[v] ** e)
                    t = self.red(t * cache[(v, e)])
                tot += t
            # Frenet normalization: multiply by k^(w/2)
            out[name] = self.red(self.red(tot) * self.kp(F(WEIGHTS[name], 2)))
        out["P"] = out["L5_W12"] + out["L5_W21"]
        out["N"] = out["L5_W12"] - out["L5_W21"]
        return out

    def top(self, f, limits):
        """(k-order, face at corrections 0 as sympy, full top coefficient as sympy (corrections kept))"""
        if f == 0:
            return None, sp.Integer(0), sp.Integer(0)
        i_s, i_si = self.idx["s"], self.idx["si"]
        best = None
        terms = {}
        for e, c in zip(f.monoms(), f.coeffs()):
            n = int(e[i_s]) - int(e[i_si])
            terms.setdefault(n, []).append((e, c))
            best = n if best is None or n > best else best
        ci = {self.idx[c_] for c_ in self.corr}
        face, full = sp.Integer(0), sp.Integer(0)
        for e, c in terms[best]:
            t = sp.Rational(int(c.p), int(c.q))
            hascorr = False
            for i, n in enumerate(self.names):
                if e[i] and i not in (i_s, i_si):
                    if i in ci:
                        hascorr = True
                    t *= limits.get(n, sp.Symbol(n)) ** int(e[i])
            full += t
            if not hascorr:
                face += t
        return F(best, self.N), sp.expand(face), sp.expand(full)


# ------------------------------------------------------------------ families (own derivations)
def fam_B_hzero(r, q):
    """M137 (B): hF = 0, x = k^-r xi, l = k^-r la, z = k^q ze (q None: z == 0). D xi = k^r(-x^2 + z/k) + r l xi."""
    def build(P):
        G = P.G
        x = P.kp(-r) * G["xi"]
        l = P.kp(-r) * G["la"]
        z = P.kp(q) * G["ze"] if q is not None else P.R.constant(0)
        Dxi = P.red(P.kp(r) * (-x * x + z * P.kp(-1)) + P.c(r) * l * G["xi"])
        return {"x": P.red(x), "l": P.red(l), "z": P.red(z), "D": {"xi": Dxi}, "fix": {"hF": 0}}
    funcs = [("xi", 0), ("la", 8)] + ([("ze", 8)] if q is not None else [])
    return [r] + ([q] if q is not None else []), funcs, build, {"xi": "X", "la": "L", "ze": "Z"}


def fam_U(m, d):
    """x = k^m xi (corrections kept), l = k^d la, z := k (x^2 + l E x - hF), E x = k^m (m xi + xi1)."""
    def build(P):
        G = P.G
        x = P.kp(m) * G["xi"]
        l = P.kp(d) * G["la"]
        Ex = P.kp(m) * (P.c(m) * G["xi"] + G["xi1"])
        z = P.kp(1) * (x * x + l * Ex - P.const("hF"))
        return {"x": P.red(x), "l": P.red(l), "z": P.red(z), "D": {}}
    return [m, d], [("xi", 8), ("la", 8)], build, {"xi": "X", "la": "L"}


def zsmall(P, x, l, t, barred):
    small = P.kp(t) * P.G["nu"] if t is not None else P.R.constant(0)
    ik = P.kp(-1)
    if barred:   # Qb^F = (b - l/2 + i tau)/2 = small
        return P.red(2 * x - l - ik - 4 * small)
    return P.red(4 * small - 2 * x + l - ik)    # Q^F = (a - l/2 - i tau)/2 = small


def fam_U1(m, q, t=None, barred=None, zero=False):
    """x = k^m xi, l = k^m la (no corrections on xi), z = k^q ze, or (U2) z through a small quadrupole k^t nu.
    D xi = k^-m (hF - x^2 + z/k) - m l xi."""
    def build(P):
        G = P.G
        x = P.kp(m) * G["xi"]
        l = P.kp(m) * G["la"]
        if barred is not None:
            z = zsmall(P, x, l, None if zero else t, barred)
        elif q is None:
            z = P.R.constant(0)
        else:
            z = P.kp(q) * G["ze"]
        Dxi = P.red(P.kp(-m) * (P.const("hF") - x * x + z * P.kp(-1)) - P.c(m) * l * G["xi"])
        return {"x": P.red(x), "l": P.red(l), "z": P.red(z), "D": {"xi": Dxi}}
    funcs = [("xi", 0), ("la", 8)]
    exps = [m]
    if barred is not None:
        if not zero:
            funcs.append(("nu", 8))
            exps.append(t)
    elif q is not None:
        funcs.append(("ze", 8))
        exps.append(q)
    return exps, funcs, build, {"xi": "X", "la": "L", "ze": "Z", "nu": "V"}


def fam_B(d, q, t=None, barred=None, zero=False):
    """x = xi bounded (no corrections), D xi = hF - xi^2 + z/k; l = k^d la; z = k^q ze or through k^t nu."""
    def build(P):
        G = P.G
        x = G["xi"]
        l = P.kp(d) * G["la"]
        if barred is not None:
            z = zsmall(P, x, l, None if zero else t, barred)
        elif q is None:
            z = P.R.constant(0)
        else:
            z = P.kp(q) * G["ze"]
        Dxi = P.red(P.const("hF") - x * x + z * P.kp(-1))
        return {"x": P.red(x), "l": P.red(l), "z": P.red(z), "D": {"xi": Dxi}}
    funcs = [("xi", 0), ("la", 8)]
    exps = [d]
    if barred is not None:
        if not zero:
            funcs.append(("nu", 8))
            exps.append(t)
    elif q is not None:
        funcs.append(("ze", 8))
        exps.append(q)
    return exps, funcs, build, {"xi": "X", "la": "L", "ze": "Z", "nu": "V"}


# ------------------------------------------------------------------ decisions (Singular)
PROFILE = set(sp.symbols(CONSTS))


def presolve(eqs):
    """An equation c * p + f = 0 with p a profile constant, c a nonzero rational number and f free of p only fixes
    p: drop it and substitute p = -f/c in the others (emptiness of the system is unchanged)."""
    eqs = [e for e in eqs if e != 0]
    changed = True
    while changed:
        changed = False
        for i, e in enumerate(eqs):
            for p in sorted(e.free_symbols & PROFILE, key=str):
                P = sp.Poly(e, p)
                if P.degree() == 1 and P.coeff_monomial(p).is_number:
                    val = -(e - P.coeff_monomial(p) * p) / P.coeff_monomial(p)
                    eqs = [sp.expand(g.subs(p, val)) for j, g in enumerate(eqs) if j != i]
                    eqs = [g for g in eqs if g != 0]
                    changed = True
                    break
            if changed:
                break
    return eqs


def unit_ideal(eqs, guards, label):
    """True if eqs + (inv * prod(guards) - 1) generate the unit ideal over Q (Singular std); else the basis."""
    inv = sp.Symbol("inv")
    eqs = presolve([sp.expand(e) for e in eqs if sp.expand(e) != 0])
    g = sp.expand(sp.prod(guards)) if guards else sp.Integer(1)
    sysm = eqs + [sp.expand(inv * g - 1)]
    if any(e.is_number for e in eqs):
        return True, "nonzero constant"
    vs = sorted(set().union(*[e.free_symbols for e in sysm]), key=str)
    names = [str(v) for v in vs]
    script = singular.ring(0, names, order="dp") + "\n" + singular.ideal(sysm, variables=names) + "\n" + \
        "ideal S = std(I);\n" + singular.emit("dim", "dim(S)") + singular.emit("size", "size(S)")
    run = singular.run(script, timeout=600, max_rss_gb=2.5, cores="0-3")
    if not run.ok:
        raise RuntimeError(f"Singular failed on {label}: {run}")
    return run.values["dim"].strip() == "-1", f"dim {run.values['dim'].strip()}, size {run.values['size'].strip()}"


def basis(eqs, guards, keep, label):
    """Elimination ideal onto the variables `keep` (Singular eliminate), with the guard."""
    inv = sp.Symbol("inv")
    eqs = [sp.expand(e) for e in eqs if sp.expand(e) != 0]
    g = sp.expand(sp.prod(guards)) if guards else sp.Integer(1)
    sysm = eqs + [sp.expand(inv * g - 1)]
    vs = sorted(set().union(*[e.free_symbols for e in sysm]), key=str)
    names = [str(v) for v in vs]
    elim = "*".join(n for n in names if n not in keep) or "1"
    script = singular.ring(0, names, order="dp") + "\n" + singular.ideal(sysm, variables=names) + "\n" + \
        f"ideal E = eliminate(I, {elim});\n" + singular.emit("E", "E")
    run = singular.run(script, timeout=600, max_rss_gb=2.5, cores="0-3")
    if not run.ok:
        raise RuntimeError(f"Singular failed on {label}")
    return [sp.factor(sp.sympify(p)) for p in run.values["E"].split(",") if p.strip()]
