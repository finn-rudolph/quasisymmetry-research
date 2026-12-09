"""X97 light review: decode X95's frozen coefficient tables (QS/Data/TStarUpperCoefficients.lean), which the
statements QS.CertA2..A4 use through upperRowExpansion, and compare them exactly with M163's displayed Theorem A
(swarm/M163/lane/result.md section 1, the same as work/syzygy_coeffs.txt). Own decoder (bijective base 24).
Run from the worktree root:  swarm/sw run X97 swarm/X97/review/coefficients_decode.py"""
import re
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NAMES = "t c d a u v e ti ci di dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()


def word(n):
    out = []
    while n > 0:
        n -= 1
        out.append(n % 24)
        n //= 24
    return out


def key(letters):
    """Monomial as a sorted tuple of (name, signed exponent); ti, ci, di count as t^-1, c^-1, d^-1."""
    ex = {}
    for l in letters:
        n = NAMES[l]
        if n in ("ti", "ci", "di"):
            ex[n[0]] = ex.get(n[0], 0) - 1
        else:
            ex[n] = ex.get(n, 0) + 1
    return tuple(sorted((k, v) for k, v in ex.items() if v))


src = (ROOT / "lean/QS/Data/TStarUpperCoefficients.lean").read_text()
lean = {}
for name, body, num, den in re.findall(
        r"def (coef\d_\d)_terms0 : List \(ℤ × ℕ\) :=\s*\[(.*?)\].*?scale := (\d+) / (\d+)", src, re.S):
    poly = {}
    for c, n in re.findall(r"\((-?\d+), (\d+)\)", body):
        k = key(word(int(n)))
        poly[k] = poly.get(k, 0) + F(int(c)) * F(int(num), int(den))
    lean[name] = {k: v for k, v in poly.items() if v}
grid = re.search(r"def coefficients.*?:=\s*(.*?)\n\nend", src, re.S)[1]
print("coefficients grid as written in Lean:\n" + grid)


def m(**e):
    return tuple(sorted(e.items()))


# M163 Theorem A, column order R0 (= -tau_j), R1, R2, R3, DR1, DR2; zeros omitted.
theoremA = {
    "coef1_0": {m(c=1, d=1): F(2), m(c=1, u=1): F(-1), m(dl=1, omG=1): F(1, 6)},
    "coef1_1": {m(t=1, c=1): F(1)},
    "coef1_3": {m(t=-1): F(4)},
    "coef2_0": {m(t=-1, c=1, d=1): F(4), m(t=-1, c=1, u=1): F(-5, 2), m(t=-1, d=1, v=1): F(1, 2),
                m(t=-1, dl=1, omG=1): F(1, 2)},
    "coef2_1": {m(c=1): F(1), m(a=1): F(1, 4)},
    "coef2_2": {m(t=1, c=1): F(1)},
    "coef2_3": {m(t=-2): F(6)},
    "coef2_4": {(): F(1, 4)},
    "coef3_0": {m(t=-2, c=1, d=1): F(2), m(t=-2, c=1, u=1): F(-2), m(t=-2, d=1, v=1): F(1),
                m(t=-2, dl=1, omG=1): F(1, 2)},
    "coef3_1": {m(t=-1, c=1): F(2, 3), m(t=-1, d=1): F(2, 3), m(t=-1, a=1): F(1, 6)},
    "coef3_2": {m(c=1): F(1), m(a=1): F(-1, 6)},
    "coef3_3": {m(t=-3): F(4)},
    "coef3_4": {m(t=-1): F(1, 6)},
    "coef3_5": {(): F(1, 6)},
    "coef4_0": {m(t=-3, c=1, u=1): F(-1, 2), m(t=-3, d=1, v=1): F(1, 2), m(t=-3, dl=1, omG=1): F(1, 6)},
    "coef4_1": {m(t=-2, c=1): F(1, 6), m(t=-2, d=1): F(1, 6), m(t=-2, a=1): F(1, 24)},
    "coef4_2": {m(t=-1, c=1): F(1, 4), m(t=-1, d=1): F(1, 4), m(t=-1, a=1): F(-1, 24)},
    "coef4_3": {m(t=-4): F(1)},
    "coef4_4": {m(t=-2): F(1, 24)},
    "coef4_5": {m(t=-1): F(1, 24)},
}
ok = True
for name in sorted(theoremA):
    same = lean.get(name) == theoremA[name]
    ok &= same
    print(name, "equal to Theorem A:", same, " Lean:", {" ".join(f"{a}^{b}" for a, b in k) or "1": str(v)
                                                       for k, v in lean.get(name, {}).items()})
ok &= set(lean) == set(theoremA)
print("tables present:", len(lean), "expected:", len(theoremA))
print("ALL OK" if ok else "FAILURE")
