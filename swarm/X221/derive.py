"""Reproduce the short higher-order calculation used to find the K identities.

Run swarm/sw run X221 swarm/X221/derive.py at the checkout root. The Lean proof
checks the answers against its own calibrated rows and uses no Python outputs.
The letter D in the printout denotes b02 - b20. The jets printed here are in
X151's variable 1/(A k), so multiply jet j by A^(1-j) for the Lean chart.
"""

from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "X151"))
from infty_series import Infinity
from pole7 import build


def main():
    source, rows = build()
    rows["C43"] = rows.pop("N")
    r = Infinity(2, 2, (source, rows))
    r.norm()
    g = r.g
    r.replace(dict(b11=r.zero, b02=g["b20"] + g["A"],
                   I2=g["W"] * g["ni"], j2=g["R"] * g["nu"]))
    n, w, s, chi, c, cur, gap = sp.symbols("nu W S chi c12 I4 D")

    def ordinary(p):
        terms = []
        for powers, a in p.to_dict().items():
            e = int(powers[r.idx["nu"]] - powers[r.idx["ni"]])
            term = sp.Rational(int(a.p), int(a.q)) * n**e
            for name, power in zip(r.names, powers):
                if power and name not in ("nu", "ni"):
                    term *= (gap if name == "A" else sp.Symbol(name))**int(power)
            terms.append(term)
        return sum(terms)

    def jets(i):
        for name in ("X", "V", "U"):
            print(name, i, ordinary(getattr(r, name)[i]))

    def solve(equations, key, var):
        val = r.pivot(equations[key], var)
        print(var if var != "A" else "D", "=", ordinary(val))
        r.replace({var: val})
        return r.plug(equations, {var: val})

    y = r.step(1, 0)
    y = solve(y, "M", "R")
    y = solve(y, "C43", "b20")
    assert not any(y.values())
    jets(1)
    y = r.step(2, 0)
    jets(2)
    print("M2 coefficient of I4", ordinary(y["M"]).diff(cur))
    print("N2 coefficient of I4", ordinary(y["C43"]).diff(cur))
    y = solve(y, "M", "I4")
    print("N2 coefficient of D after M2", ordinary(y["C43"]).diff(gap))
    y = solve(y, "C43", "A")
    assert not any(y.values())

    def scaled(f):
        ans = sp.expand(f).subs(n**4, w**2 / chi).expand()
        assert not ans.has(n)
        return ans

    y = r.step(3, 0)
    jets(3)
    residual = scaled(ordinary(y["M"]).coeff(s) / n)
    print("M3/(S n)", residual)
    third = ordinary(y["C43"])
    print("N3 real part", third.subs(s, 0))
    ni = scaled(third.coeff(s) / n)
    ratio = sp.cancel(ni.diff(c) / residual.diff(c))
    relation = sp.factor(ni - ratio * residual)
    print("N3 imaginary part divided by n", ratio, "* residual +", relation)
    assert not relation.has(c)
    slope = relation.diff(w)
    intercept = relation.subs(w, 0)
    assert intercept != 0 and not intercept.has(chi)
    quadratics = []
    for i in (4, 5):
        row = ordinary(r.step(i, 0)["M"])
        jets(i)
        eq = scaled(row / n**4 if i == 4 else row.coeff(s) / n**3)
        multiple = sp.factor(w * eq.diff(c) / residual.diff(c))
        reduced = sp.factor(w * eq - multiple * residual)
        assert not reduced.has(c)
        print("W times scaled M", i, "=", multiple, "* residual +", reduced)
        # Clear W with W*slope = -intercept. No division in the Lean argument.
        eliminated = sp.cancel(slope**(i-3) * reduced.subs(w, -intercept / slope))
        q = sp.Poly(eliminated, chi, domain=sp.QQ)
        assert q.degree() == 2
        quadratics.append(q)
        print("quadratic", i, q.primitive()[1].as_expr())
    gcd = sp.gcd(*quadratics)
    print("gcd", gcd.as_expr())
    assert gcd.is_one


if __name__ == "__main__":
    main()
