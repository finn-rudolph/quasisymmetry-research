"""M141 late referee: control point sets for pcurv.py at a prime p.

Writes OUTDIR/x31_p<p>_sample.json (a random sample of X31's F_p-points, lane/x31.py enumerate_points) and
OUTDIR/hel_p<p>_sample.json (a random sample of the non-Killing helical points, lane/runs/hel_enum_p<p>.json).
Usage: ctl_points.py p n OUTDIR
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lane'))
import x31  # noqa: E402

p, n, out = int(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3])
keys = ('k0', 'P1', 'T0', 'nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4')
rng = random.Random(17)
X = sorted(x31.enumerate_points(p))
print('p %d: X31 points on the census domain %d' % (p, len(X)))
xs = rng.sample(X, min(n, len(X)))
json.dump({'p': p, 'survivors': [dict(zip(keys, k)) for k in xs]}, open(out / ('x31_p%d_sample.json' % p), 'w'))
H = json.load(open(Path(__file__).resolve().parents[1] / ('lane/runs/hel_enum_p%d.json' % p)))['survivors']
H = [h for h in H if not h.get('killing')]
print('p %d: helical non-Killing points %d' % (p, len(H)))
hs = rng.sample(H, min(n, len(H)))
json.dump({'p': p, 'survivors': hs}, open(out / ('hel_p%d_sample.json' % p), 'w'))
