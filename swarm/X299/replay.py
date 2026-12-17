"""Internal replay of X158 S from the printed Lean inputs.

Run with swarm/sw run X299 swarm/X299/replay.py. As in X264's replay,
read the unforced raw conic rows directly. Use ordinary QQ[n] division
in degree 56, with no grading or integer pseudo-division.
"""
import re
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

from flint import fmpq_poly as Poly

root = Path("lean-pressure/QS")
raw_source, = root.glob("*/QuarticRigidityHalfRaw.lean")
raw = raw_source.read_text()
data = (root / "Data/CubicExample.lean").read_text()


def read(key):
    body = data.split(f"def {key} :", 1)[1].split("]", 1)[0].split(":=", 1)[1]
    nums = list(map(int, re.findall(r"-?\d+", body)))
    if key == "equation":
        d, r, coeff = 1, 0, nums
    else:
        d, r, *coeff = nums
    assert d > 0 and 0 <= r < 4 and coeff
    cs = [0] * (4 * len(coeff))
    cs[r::4] = coeff
    return Poly(cs) / d


lo, hi = Fraction(4462, 10000), Fraction(4463, 10000)


def lower(f, a, b):
    return sum(Fraction(str(c)) * (a if c > 0 else b)**j for j, c in enumerate(f.coeffs()))


H = read('equation')
assert H.degree() == 56 and lower(H, lo, lo) > 0 > lower(H, hi, hi)
assert lower(read('amp'), lo, hi) > 1
assert all(lower(read(k), lo, hi) > 0 for k in ('pp', 'bC'))
print('degree 56, opposite endpoint signs, A>1, pp>0 and bC>0 on [4462,4463]/10000')

slots = {0: "amp", 1: "freq", 2: "current", 4: "invw", 13: "I4", 16: "pp", 17: "pp2",
         22: "b02", 24: "e04", 28: "c12", 32: "b20", 34: "e22", 38: "c30", 44: "e40"}
values = {i: read(key) for i, key in slots.items()}
A, w, B = values[0], values[1], read('bC')
assert w*2 == Poly([0, 1]) and (w*values[4]-1) % H == 0
print('n=2w, w*invw=1 modulo H')
for row, count in zip(['Q2','C32','Q3','C42','C43','Q4'], [22,103,179,659,355,950]):
    body = raw.split('def p'+row, 1)[1].split('theorem lin', 1)[0]
    terms = re.findall(r'Int\.(negSucc|ofNat) \(nat_lit (\d+)\), nat_lit (\d+)', body)
    assert len(terms) == count
    out = defaultdict(Poly)
    for sign, magnitude, code in terms:
        digits = int(code).to_bytes(52, 'little')
        term = Poly([-1-int(magnitude) if sign == 'negSucc' else int(magnitude)])
        for i, j in enumerate(digits):
            if j and i not in (5,6):
                if i == 14 or (i >= 20 and i not in slots):
                    term = Poly([])
                    break
                term *= values[i]**j
        out[digits[5], digits[6]] += term
    if row == 'C42':
        out[11,0] += 432*B
        out[10,0] -= 432*A*B
    if row == 'C43':
        assert (out[10,1] - 432*B) % H != 0
        out[10,1] += 432*B
    if row == 'Q4':
        # The first term uses -2*w*B*η²/K, the other uses 8*w*B*(K-A).
        out[11,0] += 432*w*B*(2+8)
        out[10,0] -= 432*w*B*A*(4+8)
        out[9,0] += 432*w*B*2
    assert not any(p % H for p in out.values())
    print(row, count, 'raw terms,', len(out), 'corrected coefficients all zero modulo H')
print('PASS including rejection of the opposite C43 sign')
