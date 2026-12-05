"""Fork L: shared setup. Engine: fork F's own_fin.Own (X84 referee eng.py rows, physical E = tD), imported unchanged.

Profile sets (K0 = 2 lFG + omF omG = 0 throughout):
  P1: b = 1, omG = lGG = 0, lFF = eta, mGGG = chi symbolic, the rest fixed rationals (fork F's values);
  P2: b, omG, lGG nonzero and other rationals; lFF and mGGG are set from eta, chi below
      (eta = lFF + hF (omG^2 + lGG), chi = b (omG^3 + 3 omG lGG + mGGG)) by a linear change of the parameter.
"""
import sys
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "F"))
from own_fin import Own, PROF  # noqa: E402,F401

P1 = {"b": 1, "hF": Fr(3, 7), "hFF": Fr(-2, 5), "hFFF": 2, "hFFFF": Fr(1, 3), "omG": 0,
      "lFF": "lFF", "lFG": "K0zero", "lGG": 0, "mFFF": Fr(5, 2), "mFFG": -1, "mFGG": Fr(7, 4), "mGGG": "mGGG"}
P2 = {"b": Fr(2, 3), "hF": Fr(-5, 4), "hFF": Fr(7, 3), "hFFF": Fr(-1, 2), "hFFFF": 3, "omG": Fr(3, 5),
      "lFF": "lFF", "lFG": "K0zero", "lGG": Fr(-4, 7), "mFFF": Fr(1, 9), "mFFG": Fr(11, 4), "mFGG": -2, "mGGG": "mGGG"}


def eta_chi_shift(prof):
    """lFF = eta - hF (omG^2 + lGG), mGGG = chi / b - (omG^3 + 3 omG lGG): returns (a0, b_scale, c0) with
    lFF = eta + a0 and mGGG = chi * b_scale + c0"""
    hF, omG, lGG, b = (Fr(prof[k]) for k in ("hF", "omG", "lGG", "b"))
    return -hF * (omG ** 2 + lGG), 1 / b, -(omG ** 3 + 3 * omG * lGG)
