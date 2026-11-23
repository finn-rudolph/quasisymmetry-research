"""M74 prior-art check, step 3: no identity can exclude v from Pi10, because explicit points of the coordinate space have
v(y) in Pi10(y).

The slice core of odd10_staircase.py (15 rows x (o3_0, o3_2, o3_3, o4_2, Pp, q11), pivots non-zero constants at the
slice) is jointly AFFINE in the even coordinates of levels 6-9 (checked here again). So with the levels 3-5 fixed at
random values and x = (w; a, b) fixed with (a, b) = v(y) = (q + 4hs, -q + (g - 4h)s), q = 2 u2_200 (a function of e3_3
only), "core(y) x = 0" is a LINEAR system in the level-6..9 coordinates; solve it. Then verify on the ORIGINAL 44 x 39
odd matrix of a fresh Model(p, 10) build at the slice (no staircase involved): rank [C10 | v_P c_P + v_u c_u] = rank C10,
i.e. v(y) in Pi10(y). A point with a + b != 0 in Pi10 rules out any identity "(1, 1) in W" (every lam with lam C10 = 0
would give lam (c_P, c_u) . (a, b) = 0).
usage: odd10_point.py p h g s [ntrials]     (reads $M74_TMP/core10_slice_p<p>.pkl)
"""
import sys, os, time, pickle, random
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
sys.path.insert(0, ROOT)
from fractions import Fraction
import numpy as np
from m40_engine import Model, rref, modp, nullspace

TMP = os.environ.get('M74_TMP', '/tmp')
p = int(sys.argv[1]); h, g, s = [Fraction(a) for a in sys.argv[2:5]]
ntr = int(sys.argv[5]) if len(sys.argv) > 5 else 3
hp, gp, sp = modp(h, p), modp(g, p), modp(s, p)
d = pickle.load(open(os.path.join(TMP, 'core10_slice_p%d.pkl' % p), 'rb'))
names = d['names']; core = d['core']; nv = len(names)
top = [k for k, n in enumerate(names) if n[:2] in ('e6', 'e7', 'e8', 'e9')]
low = [k for k in range(nv) if k not in top]
assert max(sum(m[k] for k in top) for r in core for e in r for m in e) <= 1, 'core not affine in levels 6-9'
used_top = sorted({k for r in core for e in r for m in e for k in top if m[k]})
print('core %d x %d; affine in %d level-6..9 coordinates: %s' % (len(core), len(core[0]), len(used_top),
                                                                 [names[k] for k in used_top]), flush=True)
low_rows = [r for r, row in enumerate(core) if not any(m[k] for e in row for m in e for k in top)]
assert len(low_rows) <= 1, 'more than one low row: the w-solve below handles one'
print('core rows free of the level-6..9 coordinates (solved for w first): %s' % [d['left'][r] for r in low_rows],
      flush=True)

t0 = time.time()
M = Model(p, 10, verbose=False)
B = M.build(h, g, s, verbose=False)
assert B['names'] == names
cols = M.onames_all; jP, jq = cols.index('Pp'), cols.index('q11')
Cc = [j for j in range(len(cols)) if j not in (jP, jq)]
rk = lambda X: len(rref(X % p, p)[1])
print('fresh build at the slice (%.1fs)' % (time.time() - t0), flush=True)


def ev_mono(m, vals):
    v = 1
    for k, e in enumerate(m):
        if e:
            v = v * pow(vals[k], e, p) % p
    return v


rng = random.Random(2026)
for tr in range(ntr):
    vals = [rng.randrange(1, p) for _ in range(nv)]
    q = 2 * sum(c * ev_mono(m, vals) for m, c in d['u2_200'].items()) % p
    a = (q + 4 * hp * sp) % p; b = (-q + (gp - 4 * hp) * sp) % p
    assert (a + b - gp * sp) % p == 0
    w = [rng.randrange(1, p) for _ in range(4)]
    # rows free of the level-6..9 coordinates (found: one, row 18 of stage 8) are linear in w: solve them for w
    for r in low_rows:
        ent = [sum(c * ev_mono(m, vals) for m, c in e.items()) % p for e in core[r]]
        jj = max(range(4), key=lambda j: ent[j] != 0)
        assert ent[jj], 'low row without a C entry'
        rest = (sum(ent[j] * w[j] for j in range(4) if j != jj) + ent[4] * a + ent[5] * b) % p
        w[jj] = (-rest) * pow(ent[jj], -1, p) % p
    x = w + [a, b]
    # linear system: sum_j core[r][j](y) x_j = 0, affine in the used top coordinates
    Mrow = np.zeros((len(core), len(used_top) + 1), dtype=np.int64)
    for r, row in enumerate(core):
        for j, ent in enumerate(row):
            for m, c in ent.items():
                ks = [k for k in used_top if m[k]]
                lowval = 1
                for k, e in enumerate(m):
                    if e and k not in top:
                        lowval = lowval * pow(vals[k], e, p) % p
                coef = c * lowval % p * x[j] % p
                col = used_top.index(ks[0]) if ks else len(used_top)
                Mrow[r, col] = (Mrow[r, col] + coef) % p
    Aff = Mrow[:, :-1]; rhs = (-Mrow[:, -1]) % p
    aug = np.hstack([Aff, rhs[:, None]]) % p
    R, piv = rref(aug.copy(), p)
    if len(used_top) in piv:
        print('trial %d: linear system inconsistent (rank %d)' % (tr, len(piv)), flush=True)
        continue
    sol = [rng.randrange(1, p) for _ in used_top]          # free coordinates random, pivot coordinates solved
    for i, pc in enumerate(piv):
        acc = R[i, -1]
        for c in range(len(used_top)):
            if c != pc and c not in piv:
                acc = (acc - R[i, c] * sol[c]) % p
        sol[pc] = acc % p
    for c, k in enumerate(used_top):
        vals[k] = int(sol[c])
    resid = [sum(sum(c * ev_mono(m, vals) for m, c in ent.items()) * x[j] for j, ent in enumerate(row)) % p for row in core]
    assert not any(resid), 'core(y*) x != 0'
    pt = dict(zip(names, vals))
    Mx = np.zeros((len(B['odd']), len(cols)), dtype=np.int64)
    for i, (st, mon, dd) in enumerate(B['odd']):
        for j, c in enumerate(cols):
            if c in dd:
                vv = dd[c].subs(pt)
                Mx[i, j] = 0 if vv.is_zero() else int(vv.leading_coefficient())
    C10 = Mx[:, Cc]
    rC = rk(C10); rM = rk(Mx)
    cv = (a * Mx[:, jP] + b * Mx[:, jq]) % p
    rCv = rk(np.hstack([C10, cv[:, None]]))
    # the other direction of Pi: is (1, -1) in Pi too?
    c2 = (Mx[:, jP] - Mx[:, jq]) % p
    rC2 = rk(np.hstack([C10, c2[:, None]]))
    print('trial %d: linear system rank %d in %d unknowns; at the point y*: rank C10 %d, rank M10 %d, dim Pi10 %d; '
          'rank [C10 | v_P c_P + v_u c_u] = %d -> v(y*) in Pi10(y*): %s (v = (%d, %d), v1 + v2 = g s != 0); '
          '(1,-1) in Pi10: %s' % (tr, len(piv), len(used_top), rC, rM, 2 - (rM - rC), rCv, rCv == rC, a, b,
                                  rC2 == rC), flush=True)
print('total %.1fs' % (time.time() - t0), flush=True)
