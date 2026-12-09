"""Referee controls for swarm/M171/check/convention_check.py (careful review of M171).

Question: at the stationary points of the lane's six exact fields, which of the fourteen constants does the check
actually see? For each constant k_i (i = dl, hF, ..., mGGG) the frozen D and rows are evaluated with k_i changed
(scaled by 2, scaled by 1/2, shifted by +1) while everything else (P, the Level 2 checks) is computed as in the
lane's script. A control "fails" (= the change is detected) if some check of some field fails.
Also: Lean's eta replaced by -eta and by 2 eta (expected invisible: eta = 0 at real stationary points), and
L = log(w/w0) replaced by w/w0 - 1 (factorial-free derivatives of the ratio).

Run: swarm/sw run M171 swarm/M171/review/constant_controls.py
"""
import sys
from fractions import Fraction
from pathlib import Path

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "check"))
import convention_check as cc  # noqa: E402

tables = cc.load_tables()
orig_eval = cc.table_eval
F_ = Fraction
cases = [((F_(0), F_(1), 0, 0), [F_(-1), F_(0), F_(0)]),
         ((F_(1, 3), F_(1, 2), 0, 0), [F_(-1), F_(0), F_(0)]),
         ((F_(1, 3), F_(1, 2), F_(1, 5), F_(-1, 7)), [F_(3, 5), F_(0), F_(4, 5)]),
         ((F_(-2), F_(-3, 4), F_(1, 2), F_(1, 9)), [F_(5, 13), F_(0), F_(-12, 13)])]
ex = dict(conv=lambda q: q, is_zero=lambda v: (v.size() if isinstance(v, cc.C) else v) == 0, tables=tables)
tol = mp.mpf(10) ** (-30)
nm = dict(conv=lambda q: mp.mpf(q.numerator) / q.denominator,
          is_zero=lambda v: (v.size() if isinstance(v, cc.C) else abs(v)) < tol, tables=tables)
fields = []
for par, e1 in cases:
    fields.append((f"A{len(fields)}", cc.axisymmetric_chi(*par), e1, ex))
for eps, k in (("0.6", "1"), ("0.35", "1.7")):
    chi, r0, b, Tax = cc.helical_chi(eps, k)
    rad = [mp.mpf(1), mp.mpf(0), mp.mpf(0)]
    oth = [Tax[1] * rad[2] - Tax[2] * rad[1], Tax[2] * rad[0] - Tax[0] * rad[2], Tax[0] * rad[1] - Tax[1] * rad[0]]
    ca, sa = mp.cos(mp.mpf("0.7")), mp.sin(mp.mpf("0.7"))
    fields.append((f"B({eps},{k})", chi, [ca * rad[i] + sa * oth[i] for i in range(3)], nm))


def run_all(label):
    res = []
    for name, chi, e1, kw in fields:
        res.append(cc.analyse(name, chi, e1, verbose=False, **kw))
    detected = [n for (n, *_), ok in zip(fields, res) if not ok]
    print(f"  {label:40s} detected on: {', '.join(detected) if detected else 'NONE (invisible to the check)'}")
    return detected


print("baseline (no change): every field must pass")
base = run_all("baseline")
assert not base, "baseline fails"

print("\nconstants changed only inside D and the rows (index into the 24 symbols):")
names = cc.SYMBOLS
summary = {}
for idx in range(10, 24):
    for how, fn in (("x2", lambda x: x * 2), ("x1/2", lambda x: cc.C(x.re / 2, x.im / 2)),
                    ("+1", lambda x: x + 1)):
        def patched(table, z, conv, idx=idx, fn=fn):
            z = list(z)
            z[idx] = fn(z[idx])
            return orig_eval(table, z, conv)
        cc.table_eval = patched
        summary[(names[idx], how)] = run_all(f"{names[idx]} {how}")
        cc.table_eval = orig_eval

print("\neta of the chart point changed inside D and the rows:")
for how, fn in (("-eta", lambda x: -x), ("2 eta", lambda x: x * 2), ("eta + 1", lambda x: x + 1)):
    def patched(table, z, conv, fn=fn):
        z = list(z)
        z[6] = fn(z[6])
        return orig_eval(table, z, conv)
    cc.table_eval = patched
    run_all(how)
    cc.table_eval = orig_eval
