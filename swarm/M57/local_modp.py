# Last updated 2026-11-19 14:59 by M57
"""Local structure mod p of the stripped denominators D' at a point (h0, 0) of the line g0 = 0 (h0 in F_P) or at the
point [0:1:0] at infinity: Taylor shift / chart change, support near the point, Newton polygon (vertices), order,
and the local intersection number of each pair by Singular (local ordering ds, char P) on the polynomials truncated at
total degree TRUNC (exact if the answer is < TRUNC: Nakayama).
usage: local_modp.py D1.npz D2.npz D3.npz --point h0|inf [--trunc 400] [--sing]"""
import sys, os, itertools, subprocess
import numpy as np
from flint import nmod_poly
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def load(fn):
    Z = np.load(fn)
    P = int(Z['P'])
    D = Z['D'].astype(np.int64)
    nz = np.argwhere(D != 0)
    vh, vg = int(nz[:, 0].min()), int(nz[:, 1].min())
    D = D[vh:, vg:]
    nz = np.argwhere(D != 0)
    return P, D[:nz[:, 0].max() + 1, :nz[:, 1].max() + 1].copy()


def shift_h(D, a, P):
    """D(a + s, g) as array S[i, j] = coefficient of s^i g^j"""
    S = np.zeros_like(D)
    for j in range(D.shape[1]):
        col = [int(x) for x in D[:, j]]
        if any(col):
            p = nmod_poly(col, P).compose(nmod_poly([a % P, 1], P))
            c = [int(x) for x in p.coeffs()]
            S[:len(c), j] = c
    return S


def infinity(D):
    """chart at [0:1:0]: u = h/g, w = 1/g (= z/g): monomial h^a g^b -> u^a w^(d-a-b)"""
    nz = np.argwhere(D != 0)
    d = int(nz.sum(axis=1).max())
    S = np.zeros((D.shape[0], d + 1), dtype=np.int64)
    for a, b in nz:
        S[a, d - a - b] = D[a, b]
    return S


def newton(S):
    """vertices of the lower-left Newton polygon of the support of S (array [i, j])"""
    pts = sorted(set(map(tuple, np.argwhere(S != 0).tolist())))
    # for each i the minimal j
    mins = {}
    for i, j in pts:
        mins[i] = min(mins.get(i, 10 ** 9), j)
    cand = sorted(mins.items())
    # keep the points with j smaller than every point with smaller i
    stair, best = [], 10 ** 9
    for i, j in cand:
        if j < best:
            stair.append((i, j))
            best = j
    hull = []
    for p in stair:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1) <= 0:
                hull.pop()
            else:
                break
        hull.append(p)
    return hull


def mixed_area(V1, V2):
    """mixed covolume of two Newton polygons (vertex lists from the i-axis... both convenient) = area(N1+N2)-area(N1)-area(N2)
    where area = area of the region under the polygon (between the axes and the polygon)"""
    def area(V):
        # region bounded by the axes and the polygon: vertices from (0, y0) ... to (x1, 0)
        a = 0
        for (x1, y1), (x2, y2) in zip(V, V[1:]):
            a += (x2 - x1) * (y1 + y2)
        return a / 2.0
    def msum(A, B):
        # Minkowski sum of the lower boundaries (edges sorted by slope)
        def edges(V):
            return [(x2 - x1, y2 - y1) for (x1, y1), (x2, y2) in zip(V, V[1:])]
        E = sorted(edges(A) + edges(B), key=lambda e: e[1] / e[0] if e[0] else -1e18)
        x, y = A[0][0] + B[0][0], A[0][1] + B[0][1]
        out = [(x, y)]
        for dx, dy in E:
            x, y = x + dx, y + dy
            out.append((x, y))
        return out
    return area(msum(V1, V2)) - area(V1) - area(V2)


def sing_local(S1, S2, P, trunc, tag):
    names = ('s', 't')
    def poly(S):
        terms = []
        for i, j in np.argwhere(S != 0):
            if i + j < trunc:
                terms.append('%d*s^%d*t^%d' % (int(S[i, j]), i, j))
        return '+'.join(terms) if terms else '0'
    txt = 'ring r = %d, (s,t), ds;\npoly A = %s;\npoly B = %s;\nideal I = A, B;\nideal J = std(I);\nprint("VDIM " + string(vdim(J)));\nquit;\n' % (
        P, poly(S1), poly(S2))
    fn = os.path.join(HERE, 'work', 'loc_%s.sing' % tag)
    open(fn, 'w').write(txt)
    from singrun import run
    rc, el, peak, why = run(fn, fn + '.out', 900, 2.5)
    out = open(fn + '.out').read()
    v = [l for l in out.split('\n') if l.startswith('VDIM')]
    return (v[0] if v else 'NO ANSWER rc %s %s' % (rc, why)), el, peak


argv = sys.argv[1:]
pt = argv[argv.index('--point') + 1]
trunc = int(argv[argv.index('--trunc') + 1]) if '--trunc' in argv else 400
files = [a for a in argv if a.endswith('.npz')]
Ss = []
for fn in files:
    P, D = load(fn)
    if pt == 'inf':
        S = infinity(D)
    else:
        S = shift_h(D, int(pt), P)
    nz = np.argwhere(S != 0)
    order = int(nz.sum(axis=1).min())
    V = newton(S)
    Ss.append((fn, P, S, V))
    print('%s at %s: order %d, Newton polygon vertices %s' % (os.path.basename(fn), pt, order, V))
for (f1, P, S1, V1), (f2, _, S2, V2) in itertools.combinations(Ss, 2):
    msg = 'pair %s / %s: mixed covolume %.1f' % (os.path.basename(f1), os.path.basename(f2), mixed_area(V1, V2))
    if '--sing' in argv:
        v, el, peak = sing_local(S1, S2, P, trunc, '%s_%s_%s' % (pt, os.path.basename(f1)[:-4], os.path.basename(f2)[:-4]))
        msg += '; Singular local intersection (trunc %d): %s (%.1f s, %.2f GB)' % (trunc, v, el, peak)
    print(msg, flush=True)
