"""M40 t11c: full comparison of the float odd matrix with the mod-p model at a small integer point (all 28 x 32
entries, all stages), by CRT over three 26-bit primes and rational reconstruction."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from fractions import Fraction
from m40_float import FloatModel, PLIFT
from m40_engine import Model
from m40_crt import primes_below, rat_rec
F = FloatModel(9, verbose=False)
h, g, s = 1, 6, 1
ps = [PLIFT] + [q for q in primes_below(PLIFT, 2)]
rng = np.random.default_rng(11)
e = rng.integers(-2, 3, len(F.enames)).astype(float)
X, c = F.jet(h, g, s, e)
Je, Mo, _ = F.linearise(X)
vals = []
for p in ps:
    Mp = F.Mp if p == PLIFT else Model(p, 9, verbose=False)
    B = Mp.build(h, g, s, verbose=False)
    point = {n: int(v) % p for n, v in zip(F.enames, e)}
    d = {}
    for st, mon, row in B['odd']:
        for n, f in row.items():
            v = f.subs(point); d[(st, mon, n)] = 0 if v.is_zero() else int(v.leading_coefficient())
    dc = {}
    for st, mon, f in B['inv']:
        v = f.subs(point); dc[(st, mon)] = 0 if v.is_zero() else int(v.leading_coefficient())
    vals.append((d, dc))
N = ps[0] * ps[1] * ps[2]
def crt(rs):
    x, m = 0, 1
    for p, a in zip(ps, rs):
        t = ((a - x) * pow(m, -1, p)) % p
        x += m * t; m *= p
    return rat_rec(x, N)
oi = {n: j for j, n in enumerate(F.onames_all)}
bad = 0; tot = 0; worst = 0
for k, (st, mon) in enumerate(F.odd_lab):
    for n, j in oi.items():
        fr = crt([v[0].get((st, mon, n), 0) for v in vals])
        tot += 1
        if fr is None:
            bad += 1; print('no reconstruction', st, mon, n); continue
        err = abs(float(fr) - Mo[k, j]) / max(1.0, abs(float(fr)))
        worst = max(worst, err)
        if err > 1e-9:
            bad += 1
            if bad < 12:
                print('MISMATCH stage %d %s column %s: mod p -> %s, float %.10g' % (st, mon, n, fr, Mo[k, j]))
print('odd matrix: %d entries compared, %d mismatches, worst relative error %.1e' % (tot, bad, worst))
bad = 0; worst = 0
for k, (st, mon) in enumerate(F.even_lab):
    fr = crt([v[1].get((st, mon), 0) for v in vals])
    if fr is None:
        bad += 1; continue
    err = abs(float(fr) - c[k]) / max(1.0, abs(float(fr))); worst = max(worst, err)
    bad += err > 1e-9
print('even conditions: %d compared, %d mismatches or failures, worst relative error %.1e' % (len(F.even_lab), bad, worst))
