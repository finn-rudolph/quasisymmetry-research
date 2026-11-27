"""M108 prior-art check: degree bounds and the cost of det M(t) mod p for a circuit's square system.
Last updated 2026-11-27 10:24 by the prior-art check of M108 (Claude Opus 5.5)

usage: swarm/sw run M108 swarm/M108/prior/det108.py DIR [--P 65521] [--npts 0]
DIR holds system.json and struct.json (circ108.py line). Prints the row and column degree bounds of det M(t)
(sums of the largest entry degree per row / column), the time of one det mod P, and with --npts n > bound the exact
degree of det M(t) mod P by interpolation at n points (and gcd with DIR/den_<P>.json if present).
"""
import argparse, json, os, sys, time, random
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M55'))
import cert_line as cl
from flint import nmod_mat, nmod_poly

ap = argparse.ArgumentParser()
ap.add_argument('dir'); ap.add_argument('--P', type=int, default=65521); ap.add_argument('--npts', type=int, default=0)
ap.add_argument('--part', default='', help='i/m: evaluate only the i-th of m slices of the points, save the values')
ap.add_argument('--combine', type=int, default=0, help='m: read the m saved slices and interpolate')
a = ap.parse_args()
S, polys, st, piv_unk, ent, one, n = cl.load_struct(os.path.join(a.dir, 'system.json'),
                                                    os.path.join(a.dir, 'struct.json'))
P = a.P
rmax, cmax = [0] * n, [0] * n
for r, c, tp in ent:
    d = max(k for k, v in tp.items() if v)
    rmax[r] = max(rmax[r], d); cmax[c] = max(cmax[c], d)
print('n = %d; det degree bounds: rows %d, columns %d' % (n, sum(rmax), sum(cmax)), flush=True)
coef = [(r, c, {k: cl.mod_coef(v, P) for k, v in tp.items()}) for r, c, tp in ent]


def M_at(t):
    A = nmod_mat(n, n, P)
    acc = {}
    for r, c, tp in coef:
        v = 0
        for k, q in tp.items():
            v += q * pow(t, k, P)
        acc[(r, c)] = (acc.get((r, c), 0) + v) % P
    for (r, c), v in acc.items():
        if v:
            A[r, c] = v
    return A


t0 = time.time()
d1 = M_at(12345).det()
print('one det mod %d: %.2f s (value %d)' % (P, time.time() - t0, int(d1)), flush=True)
if a.npts:
    pts = random.Random(7).sample(range(1, P), a.npts)
    t0 = time.time()
    if a.combine:
        vals = []
        for i in range(a.combine):
            vals += json.load(open(os.path.join(a.dir, 'detvals_%d_%d_%d.json' % (a.npts, i, a.combine))))
        assert len(vals) == len(pts)
    else:
        i0, m = (int(v) for v in a.part.split('/')) if a.part else (0, 1)
        sl = range(i0 * len(pts) // m, (i0 + 1) * len(pts) // m)
        vals = []
        for j, i in enumerate(sl):
            vals.append(int(M_at(pts[i]).det()))
            if j % 200 == 0:
                print('  %d dets, %.0f s' % (j, time.time() - t0), flush=True)
        if a.part:
            json.dump(vals, open(os.path.join(a.dir, 'detvals_%d_%d_%d.json' % (a.npts, i0, m)), 'w'))
            print('saved slice %s (%.0f s)' % (a.part, time.time() - t0), flush=True)
            raise SystemExit(0)
    # Lagrange interpolation by flint: product tree via nmod_poly
    X = nmod_poly([0, 1], P)
    D = nmod_poly([0], P)
    from functools import reduce
    Mx = reduce(lambda u, v: u * v, [X - t for t in pts])
    dM = Mx.derivative()
    for t, v in zip(pts, vals):
        q = Mx // (X - t)
        D = D + q * (v * pow(int(dM(t)), -1, P) % P)
    print('det M(t) mod %d: degree %d (from %d points, %.0f s)' % (P, D.degree(), a.npts, time.time() - t0),
          flush=True)
    chk = [t for t in random.Random(99).sample(range(1, P), 8) if t not in set(pts)][:4]
    ok = all(int(M_at(t).det()) == int(D(t)) for t in chk)
    print('interpolant agrees with det at %d further points: %s (if False: deg det >= %d)' % (len(chk), ok, a.npts),
          flush=True)
    fn = os.path.join(a.dir, 'den_%d.json' % P)
    if os.path.exists(fn):
        den = nmod_poly(json.load(open(fn))['coeffs'], P)
        print('den degree %d divides det: %s; det/den degree %d' % (den.degree(), (D % den).degree() < 0,
                                                                   D.degree() - den.degree()), flush=True)
