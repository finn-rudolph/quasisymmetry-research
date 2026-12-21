"""M328 referee. Compare a univariate eliminant of the independent chart (wchk.py log line '<var>-poly: ...') with the
lane-curve eliminant (laneelim.py pickle).  usage: cmpelim.py wchk_log var step lane_pickle p
step = 4 for n (lane variable mu = n^4), 1 for b02."""
import sys, pickle, re
from flint import nmod_poly
log, var, step, lp, P = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5])
line = [l for l in open(log) if f"{var}-poly:" in l][0].split(":", 1)[1].strip()
co = {}
for t in line.split("+"):
    c, _, e = t.partition("*")
    e = int(e.split("^")[1]) if "^" in e else (1 if e else 0)
    assert e % step == 0
    co[e // step] = int(c)
A = nmod_poly([co.get(i, 0) for i in range(max(co) + 1)], P)
B = nmod_poly(pickle.load(open(lp, "rb")), P)
mon = lambda f: f * pow(int(f.coeffs()[-1]), -1, P)
print(f"{var}: independent degree {A.degree()}, lane degree {B.degree()}, equal (monic): {mon(A) == mon(B)}")
