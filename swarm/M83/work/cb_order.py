# Last updated 2026-11-23 18:42 by M83 (Claude Fable 5.2)
"""M83: the rows of a chart-N line system along the boundary component C_b of direction w = (2, 3, 1, 1, 1):
chart s1v = 1/tau, y_a2v = u + A0, y_nr2 = v + B0 (default A0 = B0 = -3/16), t symbolic. Prints for every row the
order of vanishing in (u, v, tau) along C_b (the (y_a3v, y_nr3)-plane) and builds the matrix of the order-2 initial
forms (columns u^2, uv, v^2, u tau, v tau, tau^2; entries in F_p[t][a3, n3]); its rank at random points and on
request the locus where the rank is < 6.
usage: cb_order.py SYS.json P [t0 | sym] [A0 B0]"""
import sys, json, random
from flint import nmod_mpoly_ctx, Ordering, nmod_mat
S = json.load(open(sys.argv[1])); P = int(sys.argv[2])
t0 = None if len(sys.argv) < 4 or sys.argv[3] == 'sym' else int(sys.argv[3])
def frac(s):
    a, _, b = s.partition('/'); return int(a) * pow(int(b) if b else 1, -1, P) % P
A0 = frac(sys.argv[4]) if len(sys.argv) > 4 else frac('-3/16'); B0 = frac(sys.argv[5]) if len(sys.argv) > 5 else frac('-3/16')
w = [2, 3, 1, 1, 1, 0]
names = ['t', 'tau', 'u', 'a3', 'v', 'n3']
ctx = nmod_mpoly_ctx.get(names, P, Ordering.degrevlex); t, tau, u, a3, v, n3 = ctx.gens()
ya2, ynr2 = u + A0, v + B0
pw = {}
def power(b, e):
    if (id(b), e) not in pw: pw[(id(b), e)] = b ** e
    return pw[(id(b), e)]
rows = []
for p_ in S['polys']:
    if p_['label'] == 'inv': continue
    terms = [(int(k), e, int(c) % P) for k, e, c in p_['terms']]
    assert all(e[5] == 0 for _, e, _ in terms)
    D = max(sum(a * b for a, b in zip(w, e)) for _, e, _ in terms)
    # group by (tau exponent, e1, e4): coefficient polynomial in t, a3, n3
    grp = {}
    for k, e, c in terms:
        te = D - sum(a * b for a, b in zip(w, e))
        key = (te, e[0], e[3])
        dd = grp.setdefault(key, {})
        tk = (k if t0 is None else 0, 0, 0, e[1], 0, e[4])
        cc = c if t0 is None else c * pow(t0, k, P) % P
        dd[tk] = (dd.get(tk, 0) + cc) % P
    # expand only up to total order 2 in (u, v, tau)
    parts = {}   # (i, j, l) -> coefficient poly, i + j + l <= 2, monomial u^i v^j tau^l
    for (te, e1, e4), dd in grp.items():
        if te > 2: continue
        cf = ctx.from_dict(dd)
        # (u + A0)^e1 (v + B0)^e4 truncated at order 2 - te
        from math import comb
        for i in range(0, min(e1, 2 - te) + 1):
            for j in range(0, min(e4, 2 - te - i) + 1):
                sc = comb(e1, i) * pow(A0, e1 - i, P) * comb(e4, j) * pow(B0, e4 - j, P) % P
                key = (i, j, te)
                parts[key] = parts.get(key, 0) + cf * sc
    rows.append((p_['label'], D, parts))
cols = [(2, 0, 0), (1, 1, 0), (0, 2, 0), (1, 0, 1), (0, 1, 1), (0, 0, 2)]
lin = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
ok = True
for lab, D, parts in rows:
    z0 = parts.get((0, 0, 0), 0); z0 = (z0 == 0) or z0.is_zero()
    z1 = all((parts.get(kk, 0) == 0) or parts[kk].is_zero() for kk in lin)
    ordv = 2 if (z0 and z1) else (1 if z0 else 0)
    ok = ok and ordv >= 2
    print(lab, 'D =', D, 'order along C_b:', '>= 2' if ordv == 2 else ordv)
print('all rows of order >= 2 along C_b:', ok)
def qmat(tv, av, nv):
    M = []
    for lab, D, parts in rows:
        r = []
        for kk in cols:
            f = parts.get(kk, 0)
            if f == 0: r.append(0); continue
            val = f(tv, 0, 0, av, 0, nv) if t0 is None else f(0, 0, 0, av, 0, nv)
            r.append(int(val))
        M.append(r)
    return nmod_mat(len(M), 6, [x for r in M for x in r], P)
random.seed(5)
print('rank of the 23 x 6 (or 9 x 6) matrix of order-2 initial forms at random (t, a3, n3):',
      [qmat(random.randrange(P) if t0 is None else t0, random.randrange(P), random.randrange(P)).rank() for _ in range(8)])
import pickle
pickle.dump({'rows': [(lab, D, {k: (dict(zip([tuple(m) for m in f.monoms()], [int(c) for c in f.coeffs()])) if f != 0 else {}) for k, f in parts.items()}) for lab, D, parts in rows],
             'P': P, 't0': t0, 'A0': A0, 'B0': B0}, open(sys.argv[1].replace('.json', '_cb_%s.pkl' % (t0 if t0 is not None else 'sym')), 'wb'))
