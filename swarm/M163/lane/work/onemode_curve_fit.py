"""Reads the output of onemode_curve_c.py (corrected version) and prints how the unknowns behave as s -> 0
(floating point; a numerical observation for result.md, Section 6).
Usage: pyenv/bin/python work/onemode_curve_fit.py [file] [phase]
       default: work/out/onemode_curve_c_v3_phase0.9.txt 0.9
"""
import sys, os, re
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
fn = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "out", "onemode_curve_c_v3_phase0.9.txt")
PH = float(sys.argv[2]) if len(sys.argv) > 2 else 0.9
rows = []
for line in open(fn):
    m = re.match(r"\s+tau = (\S+): residual \S+, lam = \((\S+)\), \(c, d, dl, omG\) = \[(.*)\]", line)
    if m:
        v = [complex(q) for q in re.findall(r"[-+]?\d[\d.e+-]*[-+][\d.e+-]+j", m.group(3).replace(" ", ""))]
        rows.append((float(m.group(1)), complex(m.group(2)), v))
S = np.array([(1 - tau) * np.exp(1j * PH * np.pi * tau) for tau, _, _ in rows])
print("file %s: %d accepted points, last tau = %.5f, |s| = %.5f" % (os.path.basename(fn), len(rows), rows[-1][0], abs(S[-1])))
for (tau, lam, v), s in list(zip(rows, S))[-12:]:
    print("   tau %.5f  |s| %.5f  lam %s  c %s  d %s  dl %s  omG %s  |omG| %.3f  |s omG| %.4f" % (
        tau, abs(s), np.round(lam, 4), np.round(v[0], 4), np.round(v[1], 4), np.round(v[2], 4), np.round(v[3], 3), abs(v[3]), abs(s * v[3])))
W = np.array([v[3] for _, _, v in rows])
sel5 = [i for i in range(len(rows)) if abs(S[i]) <= 0.0500001]
S5, W5, k = S[sel5], W[sel5], len(sel5)
print("omG on the %d points with |s| <= 0.05:" % k)
for lab, M in (("w0 + b s", np.array([np.ones(k), S5]).T),
               ("w0 + b s + b2 s^2", np.array([np.ones(k), S5, S5 ** 2]).T),
               ("w0 + A/s", np.array([np.ones(k), 1 / S5]).T),
               ("w0 + B s^(-1/2)", np.array([np.ones(k), S5 ** -0.5]).T),
               ("w0 + B s^(-1/2) + A/s", np.array([np.ones(k), S5 ** -0.5, 1 / S5]).T)):
    co = np.linalg.lstsq(M, W5, rcond=None)[0]
    print("   fit %-22s: coefficients %s, max |error| = %.4f" % (lab, np.round(co, 4), np.max(np.abs(M @ co - W5))))
i0 = min(range(len(rows)), key=lambda i: abs(abs(S[i]) - 0.015625))
print("   slope of log|omG| against log|s| between |s| = %.5f and |s| = %.5f: %.3f" % (
    abs(S[i0]), abs(S[-1]), np.log(abs(W[-1]) / abs(W[i0])) / np.log(abs(S[-1]) / abs(S[i0]))))
sel = [i for i in range(len(rows)) if abs(S[i]) <= 0.1000001]
Ss = S[sel]; k = len(sel)
print("the other unknowns on the %d points with |s| <= 0.1 (three-term fits):" % k)
for name, vals in (("lam", [r[1] for r in rows]), ("c", [r[2][0] for r in rows]), ("d", [r[2][1] for r in rows]), ("dl", [r[2][2] for r in rows])):
    Y = np.array(vals)[sel]
    for lab, M in (("y0 + b s + b2 s^2", np.array([np.ones(k), Ss, Ss ** 2]).T),
                   ("y0 + b s^(1/2) + b2 s", np.array([np.ones(k), np.sqrt(Ss), Ss]).T)):
        co = np.linalg.lstsq(M, Y, rcond=None)[0]
        print("   %-4s %-22s: y0 = %s, max |error| = %.5f   (total variation %.4f)" % (name, lab, np.round(co[0], 3), np.max(np.abs(M @ co - Y)), np.max(np.abs(Y - Y[-1]))))
