"""Referee's own Frenet row engine for X84 (no lane code imported).

Raw rows: swarm/X64/lane/polys/C3.txt (level 3) and swarm/X73/brief/res_L45.json (levels 4, 5), as in all
previous referee engines. Everything below (polarization, dictionary, derivation) is written here.

Dictionary, derived by the referee from X64 polys/README (level 2: K' = g - 2 conj(K) Q, g' = hF K - 2 conj(g) Q,
Q_j = d^j Q/ds^j, Q of charge 2) in the Frenet gauge, kappa = |K| = t^(-1/2), i tau = b t - (c - d):
  K0 = Kb0 = kappa, u0 = ub0 = 1/kappa, g0 = kappa (x + b t), gb0 = kappa (x - b t),
  Q0 = c, Qb0 = d, Q_{j+1} = (D + 2 i tau) Q_j, Qb_{j+1} = (D - 2 i tau) Qb_j,
  D t = 2 t (c + d - x),  D x = hF - x^2 + 2 b t (c - d) - b^2 t^2,  D b = 0
(the last two follow from level 2 and its conjugate; checked by hand in REVIEW.md).
A row is multiplied by kappa^(-top), top the largest kappa power, so it is a polynomial in t.
W rows carry one factor i, stripped. Polarized rows: H_{n v} = sum_j [s^v](1+s)^j (1-s)^(n-j) L{n+1}_H{j}{n-j},
W30 = W12 + W21, W31 = W21 - W12, W11 = L4_W11.
Variables: t x b, profiles, c0..c{JM-1}, d0..d{JM-1} (c_k = D^k c).
"""
import json
import pickle
import re
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

REPO = Path(__file__).resolve().parents[3]
PROF = "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
JM = 9
NAMES = ["t", "x", "b"] + PROF + [f"c{k}" for k in range(JM)] + [f"d{k}" for k in range(JM)]
R = fmpq_mpoly_ctx.get(tuple(NAMES))
G = dict(zip(NAMES, R.gens()))
IX = {n: i for i, n in enumerate(NAMES)}
ZERO, ONE = R.constant(0), R.constant(1)
t, x, b = G["t"], G["x"], G["b"]


def raw_rows():
    rows = {}
    txt = (REPO / "swarm/X64/lane/polys/C3.txt").read_text().replace("^", "**")
    poly = sp.Poly(sp.sympify(txt))
    gens = [str(g) for g in poly.gens]
    rows["C3"] = [(Fraction(int(sp.Rational(c).p), int(sp.Rational(c).q)),
                   {gens[i]: e for i, e in enumerate(m) if e}) for m, c in poly.terms()]
    for name, tl in json.loads((REPO / "swarm/X73/brief/res_L45.json").read_text()).items():
        rows[name] = [(Fraction(n, d), dict(f)) for n, d, f in tl]
    return rows


RAW = raw_rows()


def D(f):
    """the jet-ring derivation"""
    c0, d0 = G["c0"], G["d0"]
    field = {"t": 2 * t * (c0 + d0 - x), "x": G["hF"] - x**2 + 2 * b * t * (c0 - d0) - b * b * t * t}
    for k in range(JM - 1):
        field[f"c{k}"] = G[f"c{k+1}"]
        field[f"d{k}"] = G[f"d{k+1}"]
    out = ZERO
    for v, val in field.items():
        df = f.derivative(IX[v])
        if df != 0:
            out += df * val
    top = f.derivative(IX[f"c{JM-1}"]), f.derivative(IX[f"d{JM-1}"])
    assert top[0] == 0 and top[1] == 0, "jet order exceeded"
    return out


@lru_cache(None)
def Qj(j, bar):
    if j == 0:
        return G["d0"] if bar else G["c0"]
    tw = 2 * (b * t - G["c0"] + G["d0"])
    prev = Qj(j - 1, bar)
    return D(prev) + (-tw if bar else tw) * prev


def evaluate(terms, strip_i):
    """sum over raw monomials; returns dict kappa power -> polynomial"""
    parts = {}
    for coeff, mon in terms:
        m = dict(mon)
        ip = m.pop("I", 0)
        if strip_i:
            assert ip == 1
            ip = 0
        assert ip == 0
        kp = m.pop("K0", 0) + m.pop("Kb0", 0) - m.pop("u0", 0) - m.pop("ub0", 0)
        ng, ngb = m.pop("g0", 0), m.pop("gb0", 0)
        kp += ng + ngb
        val = R.constant(fmpq(coeff.numerator, coeff.denominator)) * (x + b * t)**ng * (x - b * t)**ngb
        for v, e in m.items():
            mm = re.fullmatch(r"(Qb|Q)(\d)", v)
            if mm:
                val *= Qj(int(mm.group(2)), mm.group(1) == "Qb")**e
            else:
                val *= G[v]**e
        parts[kp] = parts.get(kp, ZERO) + val
    return parts


def normalize(parts):
    """multiply by kappa^(-top) = t^(top/2)"""
    top = max(k for k, v in parts.items() if v != 0)
    out = ZERO
    for k, v in parts.items():
        assert (top - k) % 2 == 0
        out += v * t**((top - k) // 2)
    return out, top


def polar(n, j, v):
    s = sp.Symbol("s")
    return int(sp.Poly(sp.expand((1 + s)**j * (1 - s)**(n - j)), s).coeff_monomial(s**v))


def combos():
    out = {"C3": [("C3", 1)], "W11": [("L4_W11", 1)], "W30": [("L5_W12", 1), ("L5_W21", 1)],
           "W31": [("L5_W12", -1), ("L5_W21", 1)]}
    for n in (3, 4):
        for v in range(n + 1):
            out[f"H{n}{v}"] = [(f"L{n+1}_H{j}{n-j}", polar(n, j, v)) for j in range(n + 1) if polar(n, j, v)]
    return out


def build(names=None):
    out = {}
    for name, lst in combos().items():
        if names and name not in names:
            continue
        parts = {}
        for raw, fac in lst:
            for k, v in evaluate(RAW[raw], "_W" in raw).items():
                parts[k] = parts.get(k, ZERO) + fac * v
        out[name] = normalize(parts)
    return out


CACHE = REPO / "swarm/X84/review/scratch/rows_cd.pkl"


def rows():
    """name -> (polynomial in NAMES, top kappa power); cached (regenerable)"""
    if CACHE.exists():
        data = pickle.loads(CACHE.read_bytes())
        return {k: (R.from_dict({tuple(e): fmpq(*c) for e, c in v[0]}), v[1]) for k, v in data.items()}
    out = build()
    CACHE.parent.mkdir(exist_ok=True)
    ser = {k: ([(tuple(e), (int(c.p), int(c.q))) for e, c in p.terms()], top) for k, (p, top) in out.items()}
    CACHE.write_bytes(pickle.dumps(ser))
    return out


if __name__ == "__main__":
    import time
    t0 = time.time()
    rr = rows()
    for k, (p, top) in rr.items():
        jets = [v for v in NAMES if v[0] in "cd" and p.derivative(IX[v]) != 0]
        print(k, "terms", len(list(p.terms())), "top", top, "jets", jets)
    # slope check: Dx from level 2 is built in; check D(b t)/ (b t) = D t / t
    print("time", round(time.time() - t0, 1))
