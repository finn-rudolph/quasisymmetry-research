"""M70 prior-art check, test (b): census of E_T and of H (= E_det) on a plane of F_p^3, with M40's engine.

At every F_p-point (h, g, s) of the plane (g s != 0) every Galois orbit of invariant stage-9 jets is tested exactly as
in M40's `m40_slice.slice_test` (rank C, rank M, dim Pi, v in Pi). Added here (K45): at every orbit with dim Pi > 0
(a point of H) the test is repeated at two random values of the five free even coordinates of levels 7-8.

A point of E_T is a point where some orbit has v in Pi (v != 0 automatically, as g s != 0).
Counts: a curve pi(E_T) meets a plane in finitely many points (O(1) F_p-points, about one per F_p-rational component);
a surface meets it in a curve (about p F_p-points). H is a surface (M40): about p points per plane (control).

usage: census_et.py p PLANE OUT [i0 i1]      PLANE: 'h=1' (points (1, g, s)) or 'a,b,c,d' (the plane a h + b g + c s = d,
       parametrised by two of the coordinates); OUT: jsonl file (appended; points already in it are skipped);
       i0 i1: only the points with index in [i0, i1) of the plane's point list (for splitting over cores).
Temporary msolve files go to $M70_TMP (default /tmp); nothing is written into swarm/M40/.
"""
import sys, os, json, time, random
from fractions import Fraction
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
sys.path.insert(0, ROOT)
from m40_engine import Model, modp
import m40_slice, m40_red, m40_point as mp

m40_slice.RUNS = os.environ.get('M70_TMP', '/tmp')


def plane_points(p, plane):
    pts = []
    if plane.startswith('h='):
        h = int(plane[2:])
        for g in range(1, p):
            for s in range(1, p):
                pts.append((h, g, s))
        return pts
    a, b, c, d = [int(x) for x in plane.split(',')]
    assert c % p != 0
    ci = pow(c, -1, p)
    for h in range(p):
        for g in range(1, p):
            s = (d - a * h - b * g) * ci % p
            if s != 0:
                pts.append((h, g, s))
    return pts


def orbit_test(M, B, Rd, ob, h, g, s, free_vals=None):
    """M40's orbit_record with optional values of the free coordinates (K45)."""
    K = ob.K
    vals = mp.full_point(B, Rd, ob.coords, K, free_vals=free_vals)
    names = B['names']
    labels, cols, mat = mp.odd_matrix_at(B, M, vals, K)
    iP, iu = cols.index('Pp'), cols.index('q11')
    Cmat = [[x for j, x in enumerate(r) if j not in (iP, iu)] for r in mat]
    rC = mp.rank_K(Cmat, K)
    rM = mp.rank_K(mat, K)
    q = K(2) * mp.eval_poly(B['extras']['u2_200'], names, vals, K)
    hh, gg, ss = K(modp(h, M.p)), K(modp(g, M.p)), K(modp(s, M.p))
    vP = q + K(4) * hh * ss
    vu = -q + (gg - K(4) * hh) * ss
    dpi = 2 - (rM - rC)
    vin = False
    if dpi > 0:
        ker, _ = mp.kernel_K(mat, K)
        proj = [[v[iP], v[iu]] for v in ker]
        vin = bool(mp.in_span(proj, [vP, vu], K))
    return dict(rC=rC, rM=rM, dpi=dpi, vin=vin)


def point_test(M, h, g, s, rng):
    p = M.p
    t0 = time.time()
    B = M.build(Fraction(h), Fraction(g), Fraction(s), verbose=False)
    Rd = m40_red.reduce_even(B, verbose=False)
    path = os.path.join(m40_slice.RUNS, 'm70_%d_%d_%d_%d_p%d.ms' % (os.getpid(), h, g, s, p))
    st, orbits = mp.solve_points(list(Rd['inv']), Rd['ev'], p, path, timeout=600, threads=1)
    rec = dict(h=h, g=g, s=s, p=p, status=st, npts=sum(o.deg * o.mult for o in orbits), norb=len(orbits),
               nonred=sum(o.deg for o in orbits if o.coords is None), free=list(Rd['free']), H=[], ET=[])
    for ob in orbits:
        if ob.coords is None:
            continue
        r = orbit_test(M, B, Rd, ob, h, g, s)
        if r['dpi'] > 0:
            r['deg'] = ob.deg
            r['free_checks'] = []
            for _ in range(2):
                fv = {n: rng.randrange(1, p) for n in Rd['free']}
                r2 = orbit_test(M, B, Rd, ob, h, g, s, free_vals=fv)
                r['free_checks'].append([r2['rC'], r2['rM'], r2['dpi'], r2['vin']])
            rec['H'].append(r)
            if r['vin']:
                rec['ET'].append(r)
    rec['sec'] = round(time.time() - t0, 2)
    return rec


if __name__ == '__main__':
    p = int(sys.argv[1]); plane = sys.argv[2]; out = sys.argv[3]
    pts = plane_points(p, plane)
    if len(sys.argv) > 5:
        pts = pts[int(sys.argv[4]):int(sys.argv[5])]
    done = set()
    if os.path.exists(out):
        for line in open(out):
            r = json.loads(line); done.add((r['h'], r['g'], r['s']))
    M = Model(p, 9, verbose=False)
    rng = random.Random(p * 1000 + len(pts))
    t0 = time.time(); n = 0
    with open(out, 'a') as fh:
        for (h, g, s) in pts:
            if (h, g, s) in done:
                continue
            try:
                rec = point_test(M, h, g, s, rng)
            except Exception as e:
                rec = dict(h=h, g=g, s=s, p=p, error=repr(e)[:300])
            fh.write(json.dumps(rec) + '\n'); fh.flush(); n += 1
            if rec.get('ET') or rec.get('error'):
                print('(%d,%d,%d) p=%d: %s' % (h, g, s, p, 'ERROR ' + rec['error'] if 'error' in rec else 'E_T %s' % rec['ET']), flush=True)
    print('done %d points in %.0f s' % (n, time.time() - t0), flush=True)
