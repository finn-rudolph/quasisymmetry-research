"""Referee of M88: ET0 and its four charts (e24, e32, main2A, main2B) at sample points (g, s) of the plane h0 = 0.
Last updated 2026-11-26 18:05 by the referee of M88 (Claude Opus 5.5)
usage (M70_TMP set to a directory with M70's h0_chart.pkl, e.g. gen_et0.sh's OUT/m70):
  et0pts.py p NPTS SEED OUTDIR
At each random point (g, s) with g s != 0 it writes, with swarm/M88/et0.py's build() and the Kummer weights of
swarm/M88/gate_inputs.sh (WP full ET0, WE e24/e32, W2A, W2B, WC control; DRL ET0 exceeds 3 GB even at a point), the
full ET0, the four charts and the control (the even core alone), and solves each with msolve (workstation master,
-l 2).
Consistency check of the split at points (ET0 [1] <=> all four charts [1]); the control is expected [1] at a random
point (the curve C0 is missed).
"""
import sys, os, random
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M88')); sys.path.insert(0, ROOT)
import et0
from qslib import msolve

p, n, seed, outdir = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
os.makedirs(outdir, exist_ok=True)
W = dict(
    WP="w0=3,w1=3,w2=2,w3=5,w4=4,w5=7,w6=6,w7=9,w8=8,e3_1=2,e3_2=2,e4_2=4,e4_3=4,e4_4=3,e5_3=6,e5_4=5,e6_4=8,e6_5=7,e7_5=9",
    WC="e4_2=3,e4_3=3,e4_4=2,e5_3=5,e5_4=4,e6_4=7,e6_5=6",
    WE="w0=2,w1=2,w3=4,w4=3,w5=6,w6=5,w7=8,w8=7,e4_2=3,e4_3=3,e4_4=2,e5_3=5,e5_4=4,e6_4=7,e6_5=6,e7_5=8",
    W2A="w1=3,w2=2,w4=4,e3_1=2,e3_2=2,e4_2=4,e4_3=4,e4_4=3,e5_3=6,e5_4=5,e6_4=8,e6_5=7,e7_5=10",
    W2B="w0=4,w1=4,w2=3,w4=5,e3_1=3,e3_2=3,e4_2=5,e4_3=5,e4_4=4,e5_3=7,e5_4=6,e6_4=9,e6_5=8,e7_5=10")


def kummer(R, vs, polys, wsub):
    G = dict(zip(vs, R.gens()))
    img = list(R.gens())
    for item in wsub.split(','):
        v, w = item.split('=')
        if v in vs:
            img[vs.index(v)] = G[v] ** int(w)
    return [f.compose(*img, ctx=R) for f in polys]


rnd = random.Random(seed)
for k in range(n):
    g, s = rnd.randrange(1, p), rnd.randrange(1, p)
    res = []
    for system, chart, wk in (('ET0', '', 'WP'), ('ET0', 'e24', 'WE'), ('ET0', 'e32', 'WE'), ('ET0', 'main2A', 'W2A'),
                              ('ET0', 'main2B', 'W2B'), ('control', '', 'WC')):
        R, vs, polys, used = et0.build(p, system, line=(g, s, 0, 0), chart=chart)
        polys = kummer(R, vs, polys, W[wk])
        tag = 'pt%d_%s_%s' % (k, system, chart or 'full')
        path = os.path.join(outdir, tag + '.ms')
        msolve.write_input(path, polys, p, used)
        r = msolve.run_msolve(path, timeout=600, mode='g2', threads=4, linalg=2)
        res.append('%s %s (%d eq, %d unk, %.1f s)' % (tag, r.answer.status, len(polys), len(used), r.seconds))
    print('point %d (g, s) = (%d, %d) mod %d: %s' % (k, g, s, p, '; '.join(res)), flush=True)
