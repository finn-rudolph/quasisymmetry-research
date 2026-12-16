"""Cross-check the printed profiles on X151's six full-speed P5 numerators.

Run from repository root with swarm/sw run X264 swarm/X264/replay.py.
This uses ordinary QQ[t] remainder operations instead of the Lean checker.
"""
from collections import defaultdict
from pathlib import Path
import re

import sympy as sp

root = Path("lean-pressure/QS")
raw_source, = root.glob("*/QuarticRigidityFullRaw.lean")
raw = raw_source.read_text()
data = (root / "Data/QuarticExample.lean").read_text()
t = sp.Symbol("t")


def poly(expr):
    return sp.Poly(expr, t, domain=sp.QQ)


def coefficients(name):
    txt = data.split(f"def {name} :", 1)[1].split("]", 1)[0]
    den = 1 if name == "tail" else int(txt.split("⟨")[1].split(",")[0])
    pairs = re.findall(r"\((-?\d+), (\d+)\)", txt)
    assert pairs
    return poly(sum(int(z) * t**int(n) / den for z, n in pairs))


# Raw.point leaves slots 5 and 6 for K and η. Check every coefficient
# of these two variables independently.
H = coefficients("tail") + int(data.split("constant : ℤ := ")[1].splitlines()[0])
slots = {0: "amp", 1: "freq", 2: "current", 4: "invn", 13: "I4", 14: "j2",
         17: "pp2", 22: "b02", 24: "e04", 28: "c12", 32: "b20", 34: "e22",
         38: "c30", 44: "e40"}
values = {i: coefficients(name) for i, name in slots.items()}
assert H.degree() == 28 and values[1] == poly(-t) and (values[1] * values[4] - 1) % H == 0
for name, size in zip(["Q2", "C32", "Q3", "C42", "C43", "Q4"], [11, 60, 87, 431, 216, 651]):
    body = raw.split("def p" + name, 1)[1].split("theorem lin", 1)[0]
    pairs = re.findall(r"Int\.(negSucc|ofNat) \(nat_lit (\d+)\), nat_lit (\d+)", body)
    assert len(pairs) == size
    out = defaultdict(lambda: poly(0))
    for sign, mag, code in pairs:
        digits = int(code).to_bytes(52, "little")
        term = poly(-1-int(mag) if sign == "negSucc" else int(mag))
        for i, k in enumerate(digits):
            if k and i not in (5, 6):
                if i == 16 or (i >= 20 and i not in values):
                    term = poly(0)
                else:
                    term *= values[i]**k
        out[digits[5:7]] += term
    assert not any(g % H for g in out.values())
    print(name, len(pairs), "terms,", len(out), "coefficients, all zero modulo H")
