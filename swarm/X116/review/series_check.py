"""Second engine for X116's faces: genuine truncated Laurent series in tau, the seven-coordinate field, no jets.

For a sample point (b, q) of each lane leaf, choose integers n = ord t, m = ord l = -b n/2 and the order of the
chart primary (z in Z, c in C, d in D), random rational leading and higher coefficients, random constants (dl != 0),
and set V = -l t/t' (so that l = -V t'/t), D = V d/dtau.  Then c, d, a from the chart, u, v from D_c, D_d, eta from
D_u - D_v (affine in e), and the residuals
   S = D a - D_a,  F = t c d ((D u - D_u) + (D v - D_v))/2,  G = (t c d)^2 (D eta - D_e)
as series (these are NOT solutions, so the residuals are nonzero).  The face lemma predicts: every coefficient below
index -(n/2) max_k(i b + j' q - 2h) vanishes, and the coefficient there equals the face (sum over the top keys of
the coefficient polynomials of review/indep_groups.json at X = [x]_0, L, P, b, q and the constants).  The script
checks both, with the field read from the frozen Lean tables by review/indep_rows.py's decoder.
"""
from fractions import Fraction as Fr
import json
import random
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from indep_rows import field_from_lean, ALPHA, CONST  # referee's own decoder

HERE = Path(__file__).resolve().parent
b_, q_, X_, L_, P_ = sp.symbols("b q X L P")
CS = sp.symbols(CONST)
LOC = {str(s): s for s in (b_, q_, X_, L_, P_) + tuple(CS)}


class Ser:
    """Laurent series with absolute precision: coefficients below `prec` are exact."""

    def __init__(self, coeffs, prec):
        self.prec = prec
        self.c = {i: Fr(v) for i, v in coeffs.items() if i < prec and v != 0}

    def val(self):
        return min(self.c) if self.c else self.prec

    def __add__(self, o):
        o = o if isinstance(o, Ser) else const(o)
        p = min(self.prec, o.prec)
        out = dict()
        for d in (self.c, o.c):
            for i, v in d.items():
                if i < p:
                    out[i] = out.get(i, 0) + v
        return Ser(out, p)

    __radd__ = __add__

    def __neg__(self):
        return Ser({i: -v for i, v in self.c.items()}, self.prec)

    def __sub__(self, o):
        return self + (-(o if isinstance(o, Ser) else const(o)))

    def __rsub__(self, o):
        return const(o) - self

    def __mul__(self, o):
        if not isinstance(o, Ser):
            o = Fr(o)
            return Ser({i: v * o for i, v in self.c.items()}, self.prec)
        p = min(self.val() + o.prec, o.val() + self.prec)
        out = {}
        for i, v in self.c.items():
            for j, x in o.c.items():
                if i + j < p:
                    out[i + j] = out.get(i + j, 0) + v * x
        return Ser(out, p)

    __rmul__ = __mul__

    def __pow__(self, k):
        r = const(1)
        for _ in range(k):
            r = r * self
        return r

    def inv(self):
        v = self.val()
        assert v < self.prec, "inverse of a series with no known nonzero coefficient"
        rel = self.prec - v
        a0 = self.c[v]
        g = {0: 1 / a0}
        for k in range(1, rel):
            s = sum(self.c.get(v + i, 0) * g[k - i] for i in range(1, k + 1))
            g[k] = -s / a0
        return Ser({k - v: x for k, x in g.items()}, rel - v)

    def deriv(self):
        return Ser({i - 1: i * v for i, v in self.c.items()}, self.prec - 1)


def const(x):
    return Ser({0: Fr(x)}, 10 ** 9)


def rnd():
    return Fr(random.randint(-9, 9) or 1, random.randint(1, 5))


def series(lead_index, lead, extra, prec_rel, zero_from=None):
    co = {lead_index: lead}
    for i in range(1, prec_rel):
        co[lead_index + i] = rnd() if extra else 0
    return Ser(co, lead_index + prec_rel)


def eval_table(poly, vals):
    """poly: sympy ring element over the 24-symbol alphabet; vals: dict name -> Ser or Fraction."""
    out = const(0)
    pw = {}
    for exps, coef in poly.items():
        term = Fr(int(coef.numerator), int(coef.denominator))
        ser = None
        for name, k in zip(ALPHA, exps):
            if not k:
                continue
            v = vals[name]
            if isinstance(v, Ser):
                key = (name, k)
                if key not in pw:
                    pw[key] = v ** k
                ser = pw[key] if ser is None else ser * pw[key]
            else:
                term *= Fr(v) ** k
        out = out + (ser * term if ser is not None else const(term))
    return out


def run_case(fd, chart, b, q, Xzero=False, Pzero=False, prec_rel=40, seed=0):
    random.seed(seed)
    den = 2 * sp.ilcm(sp.Rational(b).q, sp.Rational(q).q)
    n = int(den)
    m = int(-sp.Rational(b) * n / 2)
    mp = int(-sp.Rational(q) * n / 2)
    consts = {c: rnd() for c in CONST}
    if consts["dl"] == 0:
        consts["dl"] = Fr(1)
    Lc, Pc, Xc = rnd(), (Fr(0) if Pzero else rnd()), (Fr(0) if Xzero else rnd())
    t = series(n, Fr(1), True, prec_rel)
    ell = series(m, Lc, True, prec_rel)
    x = series(0, Xc, True, prec_rel)
    p = series(mp, Pc, True, prec_rel)
    dt = t.deriv()
    V = -1 * ell * t * dt.inv()
    D = lambda f: V * f.deriv()
    dl = consts["dl"]
    s = x - ell * Fr(1, 2)
    if chart == "Z":
        c = x * Fr(1, 2) - ell * Fr(1, 4) + p * Fr(1, 4) - t * (dl / 8)
    elif chart == "C":
        c = p
    else:
        c = s - p
    d = s - c
    a = x - t * (dl / 2)
    sigma = t * dl + 2 * (c - d)
    ci, di, ti = c.inv(), d.inv(), t.inv()
    u = D(c) * ci - sigma
    v = D(d) * di + sigma
    base = dict(consts, t=t, c=c, d=d, a=a, u=u, v=v, ti=ti, ci=ci, di=di)
    # eta from D_u - D_v = Du - Dv, affine in e with coefficient 2 (checked in indep_rows.py)
    Du, Dv = D(u), D(v)
    diff0 = eval_table(fd["D_u"] - fd["D_v"], dict(base, e=Fr(0)))
    eta = (Du - Dv - diff0) * Fr(1, 2)
    vals = dict(base, e=eta)
    tcd = t * c * d
    S = D(a) - eval_table(fd["D_a"], vals)
    F = tcd * ((Du - eval_table(fd["D_u"], vals)) + (Dv - eval_table(fd["D_v"], vals))) * Fr(1, 2)
    G = tcd * tcd * (D(eta) - eval_table(fd["D_e"], vals))
    return dict(S=S, F=F, G=G), dict(n=n, m=m, mp=mp, L=Lc, P=Pc, X=Xc, consts=consts)


def predict(groups, b, q, info):
    keys = {tuple(k): sp.sympify(v, locals=LOC) for k, v in groups}
    vals = {k: k[0] * sp.Rational(b) + k[1] * sp.Rational(q) + k[2] for k in keys}
    mx = max(vals.values())
    top = [k for k in keys if vals[k] == mx]
    subs = {b_: sp.Rational(b), q_: sp.Rational(q), X_: sp.Rational(info["X"].numerator, info["X"].denominator),
            L_: sp.Rational(info["L"].numerator, info["L"].denominator),
            P_: sp.Rational(info["P"].numerator, info["P"].denominator)}
    subs.update({s: sp.Rational(info["consts"][str(s)].numerator, info["consts"][str(s)].denominator) for s in CS})
    face = sum(keys[k] for k in top).subs(subs)
    index = -mx * info["n"] / 2
    assert index == int(index)
    return int(index), face, top


CASES = [  # (chart, b, q, Xzero, Pzero, label)
    ("Z", "1/2", "1/4", False, False, "small q<b"), ("Z", "1", "0", False, False, "cell ii"),
    ("Z", "1", "0", True, True, "cell ii, x->0, z->0"), ("Z", "1/2", "0", False, True, "small, z->0"),
    ("Z", "1", "1/2", False, False, "polar spin below tie"), ("Z", "2", "1", False, False, "large ell"),
    ("Z", "2", "0", True, False, "large ell, z bounded"), ("Z", "1/2", "1/2", False, False, "small q=b"),
    ("Z", "1", "1", False, False, "double tie"), ("Z", "2", "2", False, False, "transfer"),
    ("Z", "1/4", "1/2", False, False, "small q>b"), ("Z", "1/2", "1", False, False, "unit spin exponent"),
    ("Z", "1", "2", False, False, "large spin"), ("Z", "1", "3", False, False, "slope tie"),
    ("Z", "1", "4", False, False, "slope strict"), ("Z", "3/2", "3/2", True, False, "transfer, x->0"),
    ("C", "1", "-1", False, False, "small"), ("C", "3", "-1", False, False, "quadrupole tie"),
    ("C", "2", "1", False, False, "large quadrupole"), ("C", "1/2", "-3", False, False, "small, c->0"),
    ("D", "1", "-1", False, False, "small"), ("D", "3", "-1", False, False, "quadrupole tie"),
    ("D", "2", "1", False, False, "large quadrupole"), ("D", "5/2", "2", True, False, "large quadrupole, x->0"),
]


def main():
    fd = field_from_lean()
    groups = json.loads((HERE / "indep_groups.json").read_text())
    bad = 0
    for chart, b, q, xz, pz, label in CASES:
        for seed in (1, 2):
            res, info = run_case(fd, chart, b, q, xz, pz, seed=seed)
            line = []
            for r in ("S", "F", "G"):
                idx, face, top = predict(groups[chart][r], b, q, info)
                ser = res[r]
                assert ser.prec > idx + 1, (chart, b, q, r, ser.prec, idx)
                below = [i for i in ser.c if i < idx]
                got = ser.c.get(idx, 0)
                ok = not below and sp.Rational(got.numerator, got.denominator) == face
                bad += not ok
                line.append(f"{r}: index {idx} face {'0' if face == 0 else 'nonzero'} {'ok' if ok else 'MISMATCH'}")
            print(f"{chart} (b,q)=({b},{q}) n={info['n']} {label:28} seed {seed}: " + "; ".join(line))
    print("ALL FACES AGREE" if bad == 0 else f"{bad} MISMATCHES")
    sys.exit(0 if bad == 0 else 1)


if __name__ == "__main__":
    main()
