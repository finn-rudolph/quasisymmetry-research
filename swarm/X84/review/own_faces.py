"""Referee's own leading faces at the generic position prime for the threefold nodes of X84 fast.md and tie.md.

Rows from eng.py. Weights: v(t) = 1, x = X t^(-m), D^j c = C_j t^(-j p), D^j d = D_j t^(-j p) (residue jets of
d = t^p D; valid for m < p, where t^p D t / t -> 0). The face is the lowest t-power of each row.
Checks the identities quoted in fast.md (p = 1, 0 < m < 1) and tie.md (p > 1, m = p - 1/2).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sympy as sp
import eng

rows = eng.rows()
X = sp.Symbol("X")
NJ = 10
Cs = sp.symbols(f"C0:{NJ}")
Ds = sp.symbols(f"D0:{NJ}")
prof = {p: sp.Symbol(p) for p in eng.PROF}
beta = sp.Symbol("beta")


def face(name, m, p):
    p_ = rows[name][0]
    best = None
    acc = {}
    for ex, c in p_.terms():
        d = dict(zip(eng.NAMES, ex))
        J = sum(k * (d[f"c{k}"] + d[f"d{k}"]) for k in range(eng.JM))
        wt = d["t"] - d["x"] * m - J * p
        term = sp.Rational(int(c.p), int(c.q)) * X**d["x"] * beta**d["b"]
        for q in eng.PROF:
            term *= prof[q]**d[q]
        for k in range(eng.JM):
            term *= Cs[k]**d[f"c{k}"] * Ds[k]**d[f"d{k}"]
        acc[wt] = acc.get(wt, 0) + term
    acc = {k: sp.expand(v) for k, v in acc.items() if sp.expand(v) != 0}
    w0 = min(acc)
    return w0, acc[w0]


def deriv(expr, n=1):
    """the residue derivation on C_j, D_j (X constant)"""
    for _ in range(n):
        expr = sp.expand(sum(sp.diff(expr, Cs[k]) * Cs[k + 1] + sp.diff(expr, Ds[k]) * Ds[k + 1] for k in range(NJ - 1)))
    return expr


c, d = Cs[0], Ds[0]
q = c * d
s = c + d
y = c - d
Jv = d * Cs[1] - c * Ds[1]
Mv = Cs[1] * Ds[1]


def show(label, expr, target):
    rat = sp.cancel(expr / target) if target != 0 else None
    print("  ", label, "| face / target =", rat)


def main():
    F = (4 - prof["omF"]) * X**2
    print("Intermediate node p = 1 (fast.md): 8q'' = s' - F, 8J'' = y'', 8q^(5) - 32M''' - s^(4) = 0")
    for m in (sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(2, 3)):
        Fm = F if m == sp.Rational(1, 2) else 0
        print(" m =", m)
        w, f = face("C3", m, 1)
        show("C3 weight %s" % w, f, 8 * deriv(q, 2) - deriv(s) + Fm)
        w, f = face("W11", m, 1)
        show("W11 weight %s" % w, f, 8 * deriv(Jv, 2) - deriv(y, 2))
        w, f = face("W31", m, 1)
        show("W31 weight %s" % w, f, 8 * deriv(q, 5) - 32 * deriv(Mv, 3) - deriv(s, 4))
    print("Forced tie p > 1, m = p - 1/2 (tie.md): q'' = -F0/8, J'' = 0, q'''' - 2M'' = 0, (d c'''' - c d'''')' = 0")
    for p in (sp.Rational(5, 4), sp.Rational(3, 2), sp.Rational(2), sp.Rational(7, 2)):
        m = p - sp.Rational(1, 2)
        print(" p =", p)
        w, f = face("C3", m, p)
        show("C3 weight %s" % w, f, 8 * deriv(q, 2) + F)
        w, f = face("W11", m, p)
        show("W11 weight %s" % w, f, deriv(Jv, 2))
        w, f = face("H30", m, p)
        show("H30 weight %s" % w, f, deriv(q, 4) - 2 * deriv(Mv, 2))
        w, f = face("W30", m, p)
        show("W30 weight %s" % w, f, deriv(d * Cs[4] - c * Ds[4]))
    print("complete")


if __name__ == "__main__":
    main()
