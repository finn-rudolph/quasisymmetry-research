"""M201. Exact check of the variable dictionary `QS.PressureRowModel.vars` against the frozen rows.

The Lean model (lean-pressure/QS/Lib/PressureRowModel*.lean) fixes the rate variables (k, ki, x, P_i, T_i and
the pairs (1,1), (2,2)) through `QS.RowLift.Model`, but not the slots that carry no rate (strengths, a3, c3,
I2, I4, pp, pp2). Those matter for the remaining obligation, the identification
    inputValue d jet_Q2_0 = 3 Q2,  jet_C32_0 = 24 C32,  jet_Q3_0 = 12 Q3,  jet_C43_0 = 360 C43
(Q, C the frozen `QS.Pressure.Q`, `QS.Pressure.C`). This script tests that identification at random exact
rational data, so the dictionary is the right one before anyone tries to prove it.

* The frozen rows: X175's transliteration of the Lean definitions (swarm/X175/review/rows_check.py, imported
  unchanged; coefficient functions are exact rational power series in l, so `D` is the true derivative).
* The jets: decoded from the committed QS/Data/RowLiftJet{Q2,C32,Q3,C43}.lean, evaluated at l = 0 at the
  values of `vars d i` written exactly as the Lean definition (k, k^-1, n, n^-1, x, D^i pD, D^i Yc, pairs,
  strengths b i j, profiles), computed from the same series.
* Regimes: the plateau of the pilot (j2 = j4 = b03 = 0) with all six pairs, and with no pairs.
* Negative controls (must FAIL): variable transform (j2, j4 != 0), and the dictionary with e31 <-> e13
  swapped, with a3 <-> c3 swapped, with b03 != 0.

Run from the repository root:  SW_TIMEOUT=1800 swarm/sw run M201 swarm/M201/dict_check.py
Exit status 0: every expectation met; 1: a mismatch where agreement was expected (or agreement in a
control); 3: not finished.
"""
import math
import random
import re
import sys
import time
import traceback
from pathlib import Path

sys.path.insert(0, "swarm/X175/review")
import rows_check as L  # noqa: E402  (X175's transliteration of the frozen Lean; seeds random with 175)
from flint import fmpq  # noqa: E402

random.seed(201)
DATA = Path("lean-pressure/QS/Data")
TERM = re.compile(r"\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)")
SCALE = {"Q2": 3, "C32": 24, "Q3": 12, "C43": 360}


def var_order():
    text = (DATA / "RowLiftBase.lean").read_text()
    block = text.split("Variable `i` is digit `i` of a code:")[1].split("-/")[0]
    return [line.split(":")[1].strip() for line in block.strip().splitlines()]


def jet(label):
    """Terms (coefficient, exponent tuple) of `jet_<label>_0` in the committed Lean data."""
    text = (DATA / f"RowLiftJet{label}.lean").read_text()
    defs = dict(re.findall(r"def (jet_\w+) : CPoly :=\s*(.*?)\n\n", text, re.S))
    body = defs[f"jet_{label}_0"]
    if body.startswith("List.flatten"):
        body = "".join(defs[n.strip()] for n in body[len("List.flatten ["):-1].split(","))
    out = []
    for sign, c, code in TERM.findall(body):
        c = int(c) if sign == "ofNat" else -int(c) - 1
        code = int(code)
        exps = tuple((code >> (8 * i)) & 255 for i in range(39))
        assert code >> (8 * 39) == 0
        out.append((c, exps))
    assert out, label
    return out


def at0(f, order=0):
    """D^order f at l = 0 for a series f."""
    for _ in range(order):
        f = f.derivative()
    assert f.prec >= 1
    return f[0]


def vars_value(d, swap=None):
    """`QS.PressureRowModel.vars d i` at l = 0, i < 39, transcribed from PressureRowModelVars.lean."""
    n = d.n
    b = d.b
    v = [None] * 39
    v[0] = at0(d.k)
    v[1] = 1 / at0(d.k)
    v[2] = n
    v[3] = 1 / n
    v[4] = at0(d.x())
    for i in range(7):
        v[5 + i] = at0(d.pD(), i)
        v[12 + i] = at0(d.Yc(), i)
    zero = L.const(0)
    mode = lambda j, m: d.modes.get((j, m), (zero, zero))  # noqa: E731
    v[19], v[20] = at0(mode(1, 1)[0]), at0(mode(1, 1)[1])
    v[21], v[22] = at0(mode(2, 2)[0]), at0(mode(2, 2)[1])
    v[23], v[24] = at0(mode(3, 1)[0]), at0(mode(3, 3)[0])
    for slot, ij in zip(range(25, 35), [(2, 0), (1, 1), (0, 2), (3, 0), (2, 1), (1, 2),
                                         (3, 1), (2, 2), (1, 3), (0, 4)]):
        v[slot] = b[ij]
    v[35], v[36], v[37], v[38] = d.I2, d.I4, d.pp, d.pp2
    if swap:
        i, j = swap
        v[i], v[j] = v[j], v[i]
    return v


def evaluate(terms, v):
    total = fmpq(0)
    for c, e in terms:
        t = fmpq(c)
        for i, k in enumerate(e):
            if k:
                t *= v[i] ** k
        total += t
    return total


def frozen(d):
    return {"Q2": at0(L.Q(d, 2)), "C32": at0(L.C(d, 3, 2)), "Q3": at0(L.Q(d, 3)), "C43": at0(L.C(d, 4, 3))}


def make(plateau=True, pairs_on=True, b03=False):
    c = L.constants(plateau=plateau)
    if b03:
        c["b"][(0, 3)] = L.rat()
    n, I2 = c["n"], c["I2"]
    P, T = L.series(terms=13), L.series(terms=13)
    k, x = L.solve_rates(n, P, T, fmpq(random.randint(2, 5), 3), L.rat())
    d = L.Data(k=k, tau=T + L.const(I2) - L.const(n) / (k * k), sigma=-x / L.const(n),
               modes=L.pairs(n, on=pairs_on), **c)
    assert L.vanishes(d.riccati(), 12) and L.vanishes(d.rate(), 12)
    return d


def compare(d, jets, swap=None):
    v = vars_value(d, swap)
    rows = frozen(d)
    return {lab: evaluate(jets[lab], v) == SCALE[lab] * rows[lab] for lab in SCALE}


def main():
    t0 = time.time()
    order = var_order()
    assert order[19:25] == ["a", "b", "c", "d", "a3", "c3"] and order[31] == "e31" and order[33] == "e13", order
    jets = {lab: jet(lab) for lab in SCALE}
    print("jets decoded:", {lab: len(t) for lab, t in jets.items()}, f"({time.time() - t0:.1f} s)", flush=True)
    bad = []
    cases = [(f"plateau, six pairs (draw {i + 1})", dict(), None, True) for i in range(5)]
    cases += [(f"plateau, no pairs (draw {i + 1})", dict(pairs_on=False), None, True) for i in range(2)]
    cases += [
             ("CONTROL variable transform j2, j4 != 0, no pairs", dict(plateau=False, pairs_on=False), None, False),
             ("CONTROL b03 != 0", dict(b03=True), None, False),
             ("CONTROL e31 <-> e13", dict(), (31, 33), False),
             ("CONTROL a3 <-> c3", dict(), (23, 24), False)]
    for name, kw, swap, expect in cases:
        d = make(**kw)
        res = compare(d, jets, swap)
        agree = all(res.values())
        verdict = "as expected" if agree == expect else "UNEXPECTED"
        print(f"{name}: {res} -> {'all agree' if agree else 'disagree'} ({verdict}, {time.time() - t0:.0f} s)",
              flush=True)
        if agree != expect:
            bad.append(name)
    if bad:
        print("FAIL:", bad)
        raise SystemExit(1)
    print("PASS. With the dictionary of QS.PressureRowModel.vars, the committed input jets are 3 Q2, 24 C32,"
          " 12 Q3, 360 C43 of the frozen recursion at random exact plateau data; all controls differ.")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
