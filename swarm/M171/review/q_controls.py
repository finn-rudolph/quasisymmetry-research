"""Referee controls for swarm/M171/check/convention_check.py: further changes of the convention of Q and g that the
lane's six controls do not cover. Each is injected into a copy of the lane's analyse() (source text patched in
memory; the lane's file is not changed). A control is 'detected' if some check of some field fails.

Run: swarm/sw run M171 swarm/M171/review/q_controls.py
"""
import sys
import types
from pathlib import Path

src_path = Path(__file__).resolve().parents[1] / "check" / "convention_check.py"
src = src_path.read_text()
anchor = '    if control == "Q conjugate":\n        q_im = -q_im\n'
assert anchor in src
extra = anchor + (
    '    if control == "Q -> -Q":\n        q_re, q_im = -q_re, -q_im\n'
    '    if control == "Q -> 2Q":\n        q_re, q_im = q_re * 2, q_im * 2\n'
    '    if control == "Q -> Q/2":\n        q_re, q_im = q_re * conv(Fraction(1, 2)), q_im * conv(Fraction(1, 2))\n'
    '    if control == "Q -> iQ":\n        q_re, q_im = -q_im, q_re\n'
    '    if control == "Q -> -conj(Q)":\n        q_re = -q_re\n'
    '    if control == "Q from M12 only (no symmetrization, /2)":\n'
    '        q_im = Mq(e1, e2) * conv(Fraction(1, 2))\n')
src = src.replace(anchor, extra)
anchor2 = "    g = K.der() + (K.conj() * Q) * 2                            # QS.axisG, through s^(n-2)\n"
assert anchor2 in src
src = src.replace(anchor2, anchor2 + '    if control == "g = K\' - 2 conj(K) Q":\n        g = K.der() - (K.conj() * Q) * 2\n'
                  '    if control == "g = K\' + 2 K Q":\n        g = K.der() + (K * Q) * 2\n')
mod = types.ModuleType("cc_patched")
mod.__file__ = str(src_path)
sys.modules["cc_patched"] = mod
exec(compile(src, str(src_path), "exec"), mod.__dict__)
cc = mod

import mpmath as mp  # noqa: E402
from fractions import Fraction as F_  # noqa: E402

tables = cc.load_tables()
ex = dict(conv=lambda q: q, is_zero=lambda v: (v.size() if isinstance(v, cc.C) else v) == 0, tables=tables)
tol = mp.mpf(10) ** (-30)
nm = dict(conv=lambda q: mp.mpf(q.numerator) / q.denominator,
          is_zero=lambda v: (v.size() if isinstance(v, cc.C) else abs(v)) < tol, tables=tables)
cases = [((F_(0), F_(1), 0, 0), [F_(-1), F_(0), F_(0)]),
         ((F_(1, 3), F_(1, 2), 0, 0), [F_(-1), F_(0), F_(0)]),
         ((F_(1, 3), F_(1, 2), F_(1, 5), F_(-1, 7)), [F_(3, 5), F_(0), F_(4, 5)]),
         ((F_(-2), F_(-3, 4), F_(1, 2), F_(1, 9)), [F_(5, 13), F_(0), F_(-12, 13)])]
fields = [(f"A{i}", cc.axisymmetric_chi(*p), e1, ex) for i, (p, e1) in enumerate(cases)]
for eps, k in (("0.6", "1"), ("0.35", "1.7")):
    chi, r0, b, Tax = cc.helical_chi(eps, k)
    rad = [mp.mpf(1), mp.mpf(0), mp.mpf(0)]
    oth = [Tax[1] * rad[2] - Tax[2] * rad[1], Tax[2] * rad[0] - Tax[0] * rad[2], Tax[0] * rad[1] - Tax[1] * rad[0]]
    ca, sa = mp.cos(mp.mpf("0.7")), mp.sin(mp.mpf("0.7"))
    fields.append((f"B({eps},{k})", chi, [ca * rad[i] + sa * oth[i] for i in range(3)], nm))

for control in (None, "Q -> -Q", "Q -> 2Q", "Q -> Q/2", "Q -> iQ", "Q -> -conj(Q)",
                "Q from M12 only (no symmetrization, /2)", "g = K' - 2 conj(K) Q", "g = K' + 2 K Q",
                "frame orientation", "Q conjugate"):
    det = [n for n, chi, e1, kw in fields if not cc.analyse(n, chi, e1, control=control, verbose=False, **kw)]
    print(f"  {str(control):45s} detected on: {', '.join(det) if det else 'NONE'}")
