# Last updated 2026-11-23 11:52 by M80 (Claude Opus 5.5)
"""Second implementation of tropint.py's Newton-polygon step (internal check): for every undecided factor of every
order (and every target), the edges of the Newton polygon computed with scipy.spatial.ConvexHull (qhull) instead of
the monotone chain, inner normals by a different rule (normal pointing to the centroid), edge polynomials rebuilt from
the lattice points on each edge; compared with tropint.rays() as dicts {w: coefficient list mod l}.
usage: tropcheck.py l decided_file json_files..."""
import sys, json, re, importlib.util
from math import gcd
import numpy as np
from scipy.spatial import ConvexHull
L = int(sys.argv[1]); DFILE = sys.argv[2]; FILES = sys.argv[3:]
argv0 = sys.argv
sys.argv = ['tropint.py', 'U1', str(L), DFILE] + FILES
spec = importlib.util.spec_from_file_location('tropint', 'swarm/M80/tropint.py')
src = open('swarm/M80/tropint.py').read(); src = src[:src.index('DEC = {key(parse(')]
T = {}; exec(compile(src, 'tropint_head', 'exec'), T)
sys.argv = argv0
def rays2(d):
    pts = np.array(sorted(d), dtype=float)
    P = [tuple(map(int, p)) for p in pts]
    if len(P) == 1: return {}
    A = np.array(P)
    # collinear?
    v = A - A[0]
    if np.linalg.matrix_rank(v) <= 1:
        dvec = v[np.argmax(np.abs(v).sum(1))]; g = gcd(int(abs(dvec[0])), int(abs(dvec[1])))
        n1 = (-int(dvec[1]) // g, int(dvec[0]) // g); normals = [n1, (-n1[0], -n1[1])]
        faces = [(n, [p for p in P]) for n in normals]
    else:
        H = ConvexHull(A); cen = A[H.vertices].mean(0); faces = []
        for a, b, c in H.equations:  # a x + b y + c <= 0 inside; inner normal = -(a, b)
            n = np.array([-a, -b]); k = np.max(np.abs(n)); n = n / k
            # make an integer primitive vector
            for den in range(1, 200):
                m = n * den
                if np.allclose(m, np.round(m), atol=1e-9): break
            m = np.round(m).astype(int); g = gcd(abs(int(m[0])), abs(int(m[1]))); w = (int(m[0]) // g, int(m[1]) // g)
            val = min(w[0] * p[0] + w[1] * p[1] for p in P)
            on = [p for p in P if w[0] * p[0] + w[1] * p[1] == val]
            if len(on) >= 2: faces.append((w, on))
    out = {}
    for w, on in faces:
        if len(on) < 2: continue
        dv = (-w[1], w[0])
        pr = sorted((p[0] * dv[0] + p[1] * dv[1], p) for p in on)
        p0 = pr[0][0]; nn = dv[0] ** 2 + dv[1] ** 2
        cs = {}
        for pv, p in pr: cs[(pv - p0) // nn] = d[p] % L
        out[w] = [cs.get(k, 0) for k in range(max(cs) + 1)]
    return out
DEC = {T['key'](T['parse'](l.split('#')[0].strip())) for l in open(DFILE) if l.split('#')[0].strip()}
n = bad = 0; seen = set()
for fn in FILES:
    for r in json.load(open(fn))['runs']:
        for s in r['factors']:
            if s in seen: continue
            seen.add(s); d = T['parse'](s)
            if T['key'](d) in DEC: continue
            A = {w: [int(c) for c in E.coeffs()] for w, E in T['rays'](d).items()}
            B = rays2(d)
            n += 1
            if A != B:
                bad += 1
                if bad <= 3: print('  mismatch:', s[:60], sorted(A), sorted(B))
print('tropcheck mod %d: %d distinct undecided factors, rays and edge polynomials agree for %d, differ for %d' % (L, n, n - bad, bad))
