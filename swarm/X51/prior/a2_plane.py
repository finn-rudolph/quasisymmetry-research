# Last updated 2026-11-27 14:45 by the prior-art checker of X51
"""a2_probe.py's weaker necessary A2 system on the whole (h, s) plane: unit pivots in h, s only, guards h s and W2.
Usage: a2_plane.py [timeout_s]"""
import sys, time
from pathlib import Path
root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / 'X45')); sys.path.insert(0, str(root / 'M40'))
from qslib import msolve
from audit import load, parts, P
from wall import build
from wzero import coefficients
from m40_red import reduce_ff, _coeffs_in, _strip_units
T = float(sys.argv[1]) if len(sys.argv) > 1 else 600
names, ctx, rows, om = load()
v, F, k, p3, p5, dk, dl, cf = parts(names, ctx, rows, om)
dst, eq9, eq10, kap, fp5, U = build()
labels = [lab for lab, f in rows.items() if lab[0] < 10]
drop = labels.index((9, (0, 4, 1)))
ns = list(dst.names()); gen = dict(zip(ns, dst.gens()))
w2 = cf(coefficients()[2])
zz = dst.from_dict({tuple(e[names.index(n)] if n in names else 0 for n in ns): int(c.p) * pow(int(c.q), -1, P) % P
                    for e, c in w2.to_dict().items()})
img = [dst.constant(0) if n == 'e5_1' else gen[n] for n in ns]
sub = lambda f: f.compose(*img)
base = [sub(f) for i, f in enumerate(eq9) if i != drop] + [sub(f) for f in eq10[:3]] + [sub(kap), sub(fp5)]
zz = sub(zz)
R = reduce_ff(base, dst, units=('ph', 'ps'), param_pivots=False, verbose=False)
assert not R['guards']
hi, si = ns.index('ph'), ns.index('ps')
for n, num, pv in R['elim']:
    j = ns.index(n); d = zz.degrees()[j]
    if d:
        zz = sum(c * num ** t * pv ** (d - t) for t, c in _coeffs_in(zz, j, dst).items())
        zz = _strip_units(zz, [hi, si], dst)
print(f'plane: {len(base)} rows -> {len(R["polys"])} after unit elimination in {R["used"]}; W2 guard {len(zz)} terms', flush=True)
scratch = root / 'X51' / 'scratch'; scratch.mkdir(exist_ok=True)
used = [n for i, n in enumerate(ns) if any(f.degrees()[i] > 0 for f in R['polys'] + [zz])]
path = scratch / 'a2_plane_W.ms'
out = msolve.write_input(path, R['polys'], P, used, guards=[gen['ph'] * gen['ps'], zz])
t0 = time.time()
r = msolve.run_msolve(path, timeout=T, mode='g2', threads=2, cores='0-3', max_rss_gb=2.5, linalg=44)
print(f'input {out.sha256}, {len(used)} variables, msolve -g 2 -l 44: ', end='')
try:
    a = r.answer
    print('UNIT' if a.is_unit else f'BASIS {len(a.basis)} elements', f'({time.time()-t0:.1f} s)')
except Exception as e:
    print('NO ANSWER (unfinished):', e); sys.exit(3)
