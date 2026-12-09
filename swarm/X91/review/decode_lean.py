"""Decode QS/Data/TStar4.lean (blind packet) into sympy polynomials, independently of the generator.

Encoding as read from QS/Defs/TStarTerms.lean:
  factors 0 = [], factors (n+1) = (n % 24) :: factors (n / 24)   (bijective base 24, digits 0..23)
  numerator = sum over chunks, sum over (c, m): c * prod(z[f] for f in factors m)
  eval = scale * numerator
  symbols order: t c d a u v e ti ci di | dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG
"""
import re
import sys
import pickle
from fractions import Fraction

NAMES = ["t", "c", "d", "a", "u", "v", "e", "ti", "ci", "di",
         "dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG",
         "mFFF", "mFFG", "mFGG", "mGGG"]


def factors(m):
    out = []
    while m != 0:
        n = m - 1
        out.append(n % 24)
        m = n // 24
    return out


def parse(path):
    src = open(path, encoding="utf-8").read()
    lists = {}
    for mm in re.finditer(r"def (\w+_terms\d+) : List \(ℤ × ℕ\) :=\s*\[(.*?)\]", src, re.S):
        pairs = re.findall(r"\((-?\d+),\s*(\d+)\)", mm.group(2))
        lists[mm.group(1)] = [(int(c), int(m)) for c, m in pairs]
    tables = {}
    for mm in re.finditer(r"def (\w+) : TermTable where\s*scale := (-?\d+) / (\d+)\s*chunks := \[(.*?)\]", src, re.S):
        name = mm.group(1)
        scale = Fraction(int(mm.group(2)), int(mm.group(3)))
        chunk_names = [s.strip() for s in mm.group(4).split(",")]
        tables[name] = (scale, chunk_names)
    return lists, tables


def to_dict(lists, tables, name):
    """Return {exponent tuple over 24 symbols: Fraction coefficient}, collecting like terms."""
    scale, chunk_names = tables[name]
    poly = {}
    for cn in chunk_names:
        for c, m in lists[cn]:
            e = [0] * 24
            for f in factors(m):
                e[f] += 1
            e = tuple(e)
            poly[e] = poly.get(e, 0) + scale * c
    return {e: v for e, v in poly.items() if v != 0}


if __name__ == "__main__":
    path = sys.argv[1]
    lists, tables = parse(path)
    # sanity: every chunk referenced is a list of this table's own name
    for name, (scale, cns) in tables.items():
        for i, cn in enumerate(cns):
            assert cn == f"{name}_terms{i}", (name, i, cn)
    used = {cn for _, cns in tables.values() for cn in cns}
    assert used == set(lists), (set(lists) - used, used - set(lists))
    out = {}
    for name in tables:
        d = to_dict(lists, tables, name)
        nraw = sum(len(lists[cn]) for cn in tables[name][1])
        print(name, "scale", tables[name][0], "raw terms", nraw, "distinct monomials", len(d))
        out[name] = d
    pickle.dump(out, open(sys.argv[2], "wb"))
