"""Order-six inputs for ClockMixedPoleProjection. Run from repository root."""
import re
import sys
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path

sys.path.insert(0, "swarm/X152")
from elimh import det, eliminate
from logharm import Harm
from matfast import calc, columns
from transfer import group, raw, reduced


@lru_cache(None)
def source():
    """Compare the exact packed Lean inputs against the source formulas."""
    r, src = raw(3)
    polynomials = reduced(r, src)
    data = Path("lean-pressure/QS/Data")
    base = (data / "RowLiftBase.lean").read_text()
    names = re.findall(r"^  [0-9]+: (\w+)", base, re.M)[:39]
    rename = dict(ki="L", nu="n", ni="h", x="X")
    assert len(names) == 39
    for key, label, factor in [("Q", "Q2", 3), ("C", "C", 24), ("M", "M", 12)]:
        lean = (data / f"RowLiftJet{label}.lean").read_text()
        text = lean.split(f"def jet_{label}_1", 1)[0].split(f"def jet_{label}_0", 1)[1]
        terms = re.findall(r"\(Int\.(negSucc|ofNat) \(nat_lit (\d+)\), nat_lit (\d+)\)", text)
        assert len(terms) == text.count("(Int.") > 0
        out = r.z
        for sign, mag, packed in terms:
            coeff = int(mag) if sign == "ofNat" else -int(mag)-1
            mon = r.one
            code = int(packed)
            for s in names:
                code, e = divmod(code, 256)
                if e:
                    mon *= r.g[rename.get(s, s)]**e
            assert code == 0
            out += coeff * mon
        assert out == factor * polynomials[key], (key, len(out - factor * polynomials[key]))
        print("checked", label, len(terms), "terms, factor", factor, flush=True)
    return r, polynomials


class FreeHarm(Harm):
    def solve(self, v, s):
        # The fast chart ordinarily constrains c12 by an ordinary lift.
        # Leave it free. The companion Z row is not used.
        if s == "C":
            return self.g["C"]
        return super().solve(v, s)


def make(case):
    a = FreeHarm(case, source(), 6, True)
    eq = {}
    for j in range(7):
        for k, v in a.step(j).items():
            if v and k != "Z" and (k != "H" or j >= 3):
                eq[k + str(j)] = v
    iv = a.solve(eq.pop("M2"), "I")
    eq = {k: a.sub(v, I=iv) for k, v in eq.items()}
    assert list(eq) == ["Q3", "M3", "M4", "H4", "M5", "H5", "M6", "H6"]
    assert all(not d or s in "gDWRCFE" for p in eq.values() for s, d in zip(a.names, p.degrees()))
    return a, eq


def absent(case):
    a, eq = make(case)
    for k, s in [(None, "D"), ("Q3", "R"), ("M3", "F")]:
        v = a.solve(eq.pop(k) if k else a.A, s)
        eq = {key: a.sub(p, **{s: v}) for key, p in eq.items()}
    assert all(v.degrees()[a.idx["E"]] <= 2 for v in eq.values())
    mat = [[a.coeff(v, E=i) for i in range(3)] for v in eq.values()]
    n = 11
    rows = []
    for triple in combinations(mat, 3):
        v = det(a, *triple)
        assert v
        # columns takes its univariate as D and its vector powers as W.
        rows.extend(columns(a, a.sub(v, W=a.g["D"], C=a.g["W"]), n))
    f = calc(rows, n, 0)
    h = calc(rows, n, 1)
    assert f and h and f.gcd(h).degree() == 0
    print(case, "absent, determinant gcd constant", flush=True)


def present(case):
    a, eq = make(case)
    eq, den = eliminate(a, eq, "Q3", "E")
    assert not a.red(den - 2*a.A/3)
    d = a.diff(a.diff(eq["M3"], "R"), "C")
    assert not a.red(d - den*a.diff(d, "D")*a.inv(a.diff(den, "D")))
    assert a.diff(d, "D")
    for k, p in eq.items():
        if k != "M3":
            for _ in range(2 if k in ["M6", "H6"] else 1):
                q, _ = divmod(p, a.g["R"]*a.g["C"])
                p = a.red(p*d - eq["M3"]*q)
        eq[k] = p
    weights = dict(R=1, C=1, F=1)
    assert [max(group(a, p, weights)) for p in eq.values()] == [2]*5+[3]*2
    roots = {3: (98-70610*a.g0)/3597, 1: (668749130-2433226290*a.g0)/2188184501}
    exceptions = (a.solve(den, "D"), roots[case])
    assert exceptions[0] != exceptions[1]
    return a, eq, exceptions


def matrix(a, eq):
    rows = []
    for p in eq.values():
        degree = max(group(a, p, dict(R=1, C=1, F=1)))
        for i, j, k in product(range(4-degree), repeat=3):
            if i+j+k <= 3-degree:
                rows.append(p * a.g["R"]**i * a.g["C"]**j * a.g["F"]**k)
    assert len(rows) == 22
    return rows


if __name__ == "__main__":
    for case in (3, 1):
        present(case)
        absent(case)
