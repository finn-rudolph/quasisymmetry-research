"""M32 gx9: the mechanism behind (AX)(i), tested at F_p-rational invariant stage-9 jets (small prime p).

Input: a model of gx7_export_sym.py at a second jet of stellarator-symmetric type, (P, u11) symbolic (runs/<tag>.json).
1. Invariant system (o = 0, P = u11 = 0): constant-pivot reduction of the even equations, then all F_p-rational
   solutions by brute force (numpy).  These are the invariant stage-9 jets with strain over (T, u12, u21).
2. At each of them: the Jacobian of the ODD equations with respect to all odd directions (odd kernel coordinates and
   the two odd second-jet parameters P, u11), a numeric matrix mod p; its kernel K.
   Re-centring a stage-10 jet along the axis gives a tangent vector of the general stage-9 variety whose second-jet part
   has d(P + u11)/dl = -2 s2 (T - tau) != 0 (theorem.md Lemma 2 (e)).  So if (dP + du11) vanishes on K, NO stage-10 jet
   lies over this invariant stage-9 jet: this is how stage 10 removes the non-symmetric invariant jets.
   Reported: dim K, and the restrictions of dP, du11 to K.
"""
import sys, os, json, time, itertools
import numpy as np
from flint import nmod_mpoly_ctx, Ordering
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M16'))
from vj import rref, nullspace
OUT = os.path.join(HERE, 'runs')
tag = sys.argv[1]
D = json.load(open(os.path.join(OUT, tag + '.json')))
names, p, params = D['names'], D['p'], D['params']
assert params == ['Pp', 'q11']
ctx = nmod_mpoly_ctx.get(tuple(names), p, Ordering.degrevlex)
G = list(ctx.gens()); gi = {n: i for i, n in enumerate(names)}
ZERO = ctx.from_dict({})


def parse(s):
    d = {}
    for term in s.replace('-', '+-').split('+'):
        if not term:
            continue
        e = [0] * len(names); c = 1
        for fac in term.split('*'):
            if fac.lstrip('-')[0].isdigit():
                c = c * int(fac) % p
            elif '^' in fac:
                v, k = fac.split('^'); e[gi[v]] += int(k)
            else:
                e[gi[fac]] += 1
        key = tuple(e); d[key] = (d.get(key, 0) + c) % p
    return ctx.from_dict(d)


eqs = [(st, par, parse(s)) for st, par, s in D['eqs']]
oddn = [n for n in names if n[0] == 'o'] + params
evenn = [n for n in names if n[0] == 'e']
zero_odd = list(G)
for n in oddn:
    zero_odd[gi[n]] = ZERO
# ---- 1. invariant system and its reduction (substitutions recorded)
inv = [f.compose(*zero_odd) for st, par, f in eqs if par == 'even']
inv = [f for f in inv if not f.is_zero()]
sub = {}
while True:
    best = None
    for idx, f in enumerate(inv):
        for i, d in enumerate(f.degrees()):
            if d != 1:
                continue
            cf = f.derivative(i)
            if cf.is_constant() and not cf.is_zero():
                key = len(f)
                if best is None or key < best[0]:
                    best = (key, idx, i, int(cf.coefficient(0)))
    if best is None:
        break
    _, idx, i, cv = best
    f = inv[idx]
    expr = (f - G[i] * cv) * (p - pow(cv, -1, p))
    imgs = list(G); imgs[i] = expr
    inv = [g2.compose(*imgs) if g2.degrees()[i] > 0 else g2 for j, g2 in enumerate(inv) if j != idx]
    inv = [g2 for g2 in inv if not g2.is_zero()]
    for k in list(sub):
        if sub[k].degrees()[i] > 0:
            sub[k] = sub[k].compose(*imgs)
    sub[names[i]] = expr
used = set()
for f in inv:
    for i, d in enumerate(f.degrees()):
        if d:
            used.add(i)
vs = [names[i] for i in sorted(used)]
print('%s: invariant system reduced to %d equations in %d even unknowns %s (terms %s)' % (tag, len(inv), len(vs), vs, [len(f) for f in inv]), flush=True)
nv = len(vs)
assert nv <= 6, 'too many unknowns for brute force'
idx = [gi[v] for v in vs]
polys = [[(tuple(m[i] for i in idx), int(c)) for m, c in zip(f.monoms(), f.coeffs())] for f in inv]
polys.sort(key=len)
maxdeg = max(max(e) for t in polys for (e, _) in t)
grids = np.meshgrid(*[np.arange(p, dtype=np.int64)] * (nv - 1), indexing='ij')
pw = [[np.ones_like(grids[0])] for _ in range(nv - 1)]
for k in range(nv - 1):
    for d in range(1, maxdeg + 1):
        pw[k].append(pw[k][-1] * grids[k] % p)
sols = []
t0 = time.time()
for x0 in range(p):
    x0p = [pow(x0, d, p) for d in range(maxdeg + 1)]
    ok = None
    for t in polys:
        acc = np.zeros_like(grids[0])
        for e, c in t:
            c = c * x0p[e[0]] % p
            if c == 0:
                continue
            m = pw[0][e[1]]
            for k in range(1, nv - 1):
                if e[k + 1]:
                    m = m * pw[k][e[k + 1]] % p
            acc = (acc + c * m) % p
        z = (acc == 0)
        ok = z if ok is None else (ok & z)
        if not ok.any():
            break
    if ok.any():
        for pt in np.argwhere(ok):
            sols.append((x0,) + tuple(int(v) for v in pt))
print('F_%d-rational invariant stage-%d jets: %d %s (%.1fs)' % (p, D['L'], len(sols), sols[:5], time.time() - t0), flush=True)
# ---- 2. Jacobian of the odd equations at each invariant solution
odd_eqs = [(st, f) for st, par, f in eqs if par == 'odd']
dpolys = [[f.derivative(gi[n]).compose(*zero_odd) for n in oddn] for st, f in odd_eqs]
for sol in sols:
    point = {n: 0 for n in names}
    for v, val in zip(vs, sol):
        point[v] = val
    # eliminated even variables from the substitutions (free even variables stay 0)
    for k, expr in sub.items():
        v = expr.subs(point)
        point[k] = 0 if v.is_zero() else int(v.leading_coefficient())
    # check: all even equations vanish at the point
    res = [f.subs(point) for st, par, f in eqs if par == 'even']
    assert all(r.is_zero() for r in res), 'not a solution of the even equations'
    M = np.zeros((len(odd_eqs), len(oddn)), dtype=np.int64)
    for r_, row in enumerate(dpolys):
        for c_, dfp in enumerate(row):
            if not dfp.is_zero():
                v = dfp.subs(point)
                M[r_, c_] = 0 if v.is_zero() else int(v.leading_coefficient())
    K = nullspace(M, p)
    iP, i11 = oddn.index('Pp'), oddn.index('q11')
    lowodd = [i for i, n in enumerate(oddn) if n[0] == 'o' and int(n[1]) <= 4]
    print('  invariant jet %s: odd Jacobian %dx%d, rank %d, kernel dim %d; dP on kernel: %s, du11 on kernel: %s; kernel components on level-3,4 odd coordinates all zero: %s'
          % (sol, M.shape[0], M.shape[1], M.shape[1] - K.shape[1], K.shape[1],
             'ZERO' if not np.any(K[iP] % p) else 'non-zero', 'ZERO' if not np.any(K[i11] % p) else 'non-zero',
             not np.any(K[lowodd] % p)), flush=True)
