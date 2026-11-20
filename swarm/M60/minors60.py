"""M60: charts on a pivot coefficient of an unknown v that occurs linearly in a block of core polynomials.

usage: minors60.py CORE.pkl v k0 OUT_AN.pkl OUT_B.pkl [--block i,j,...] [--subst d]
  Block: the polynomials F_k = c_k v + r_k with deg_v F_k = 1 (default: all of them).  k0: the pivot polynomial.
  Q := c_k0 with its parameter-monomial content removed (the content is a unit off the parameter guard).
  Chart AN (Q != 0): the minors M_k = c_k0 r_k - c_k r_k0 (k in block, k != k0), parameter content removed; with
    --subst d also every non-block polynomial of v-degree <= d with v = -r_k0/c_k0 substituted and the denominator
    cleared (c_k0^deg_v F(-r_k0/c_k0)); guard Q added.  v does not occur in the chart-AN core.
    Exactness: each M_k and each cleared substitution lies in the ideal of the core (M_k = c_k0 F_k - c_k F_k0), and
    where c_k0 != 0 the core is equivalent to {F_k0} + {M_k} + {substituted polys}; so a unit ideal for chart AN with
    ALL non-block polys substituted is equivalent to "no solution with Q != 0"; with only the block it is sufficient.
  Chart B (Q = 0): the full core with Q appended (F_k0 then reads r_k0 = 0 modulo Q... kept as is).
"""
import sys, pickle, argparse
from flint import nmod_mpoly_ctx

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('v'); ap.add_argument('k0', type=int)
ap.add_argument('out_an'); ap.add_argument('out_b')
ap.add_argument('--block', default=''); ap.add_argument('--subst', type=int, default=0)
A = ap.parse_args()
D = pickle.load(open(A.core, 'rb'))
names, pars, p = D['names'], D['params'], D['p']
C = nmod_mpoly_ctx.get(names, p, 'degrevlex')
F = [C.from_dict(d) for d in D['polys']]
iv = names.index(A.v)
pi = [names.index(q) for q in pars]
gens = list(C.gens())


def strip(f):
    e = None
    for m in f.monoms():
        mm = [m[i] for i in pi]
        e = mm if e is None else [min(a, b) for a, b in zip(e, mm)]
    mono = C.constant(1)
    for i, k in zip(pi, e):
        mono = mono * gens[i] ** k
    q, r = divmod(f, mono)
    assert r.is_zero()
    return q * pow(int(q.coeffs()[0]), -1, p)


block = [int(x) for x in A.block.split(',')] if A.block else [k for k, f in enumerate(F) if f.degrees()[iv] == 1]
assert A.k0 in block
img0 = list(gens); img0[iv] = C.from_dict({})
c0 = F[A.k0].derivative(iv); r0 = F[A.k0].compose(*img0, ctx=C)
Q = strip(c0)
an = []
for k in block:
    if k == A.k0:
        continue
    ck = F[k].derivative(iv); rk = F[k].compose(*img0, ctx=C)
    M = c0 * rk - ck * r0
    if not M.is_zero():
        an.append(strip(M))
nsub = 0
if A.subst:
    for k, f in enumerate(F):
        d = f.degrees()[iv]
        if k in block or d == 0 or d > A.subst:
            continue
        # c0^d f(-r0/c0) = sum_j f_j (-r0)^j c0^(d-j)
        acc, cur, fact = C.from_dict({}), f, 1
        for j in range(d + 1):
            fj = cur.compose(*img0, ctx=C) * pow(fact, -1, p)
            if not fj.is_zero():
                acc = acc + fj * (-r0) ** j * c0 ** (d - j)
            cur = cur.derivative(iv); fact *= (j + 1)
        if not acc.is_zero():
            an.append(strip(acc)); nsub += 1
for k, f in enumerate(F):
    if f.degrees()[iv] == 0:
        an.append(f); nsub += 1
keep = [i for i in range(len(names)) if i != iv]
names2 = [names[i] for i in keep]


def todict(f):
    out = {}
    for m, c in zip(f.monoms(), f.coeffs()):
        assert m[iv] == 0
        out[tuple(m[i] for i in keep)] = int(c)
    return out


# deduplicate proportional polynomials
seen, an2 = set(), []
for f in an:
    key = str(f)
    if key not in seen:
        seen.add(key); an2.append(f)
meta = dict(D['meta']); meta['chart'] = 'AN on %s coefficient of poly %d (block %s, subst %d)' % (A.v, A.k0, block, A.subst)
outA = dict(D); outA.update(names=names2, polys=[todict(f) for f in an2],
                            guards=[todict(g) for g in [strip(Q)]] + [todict(g) for g in [C.from_dict(gd) for gd in D['guards']] if g.degrees()[iv] == 0],
                            guard_str=[str(Q)[:80]], meta=meta, stages=None)
pickle.dump(outA, open(A.out_an, 'wb'))
print('chart AN: %d polys (%d minors, %d substituted/v-free) in %s; tdeg %s; guard Q %d terms tdeg %d' % (
    len(an2), len(an2) - nsub, nsub, names2, [f.total_degree() for f in an2], len(Q), Q.total_degree()))
metaB = dict(D['meta']); metaB['chart'] = 'B: %s coefficient of poly %d = 0' % (A.v, A.k0)
outB = dict(D); outB.update(polys=D['polys'] + [{tuple(m): int(c) for m, c in zip(Q.monoms(), Q.coeffs())}], meta=metaB,
                            stages=None)
pickle.dump(outB, open(A.out_b, 'wb'))
print('chart B: %d polys (core + Q)' % len(outB['polys']))
