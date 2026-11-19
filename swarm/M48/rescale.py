"""M48: monomial rescaling of a stored core by the guarded parameters (units), to lower the degrees.

Last updated 2026-11-19 04:10 by M48 (Claude Fable 5.2)

The parameters P (h, s, g1 as far as present) are non-zero, so every variable v other than one "scaling" parameter q
may be replaced by  v = q^w(v) * v'  (w integer, any sign), and every equation divided by its power of q.  This is an
isomorphism of the solution sets over {q != 0}.  The script searches the weights that minimise (largest total degree,
sum of total degrees) of the rescaled equations, one scaling parameter after another (--by h,s), over a box
[-R, R]^n by coordinate descent from 0 (and exhaustively if the box is small), and writes cache/<tag>__r.out with
the same format as a core plus the list of substitutions.

usage: swarm/sw run M48 swarm/M48/rescale.py --core <tag> --by h [--R 4] [--set s=1] [--tagout name]
"""
import argparse, itertools, json, pickle, sys
from fractions import Fraction
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument('--core', required=True)
ap.add_argument('--by', default='h')
ap.add_argument('--R', type=int, default=4)
ap.add_argument('--tagout', default='')
ap.add_argument('--objective', default='max')       # max: (max degree, sum); sum: (sum of degrees, max)
A = ap.parse_args()
D = pickle.load(open('swarm/M48/cache/%s.out' % A.core, 'rb'))
p, order, pars = D['p'], list(D['order']), list(D['pars'])
E = [np.array(list(d.keys()), dtype=np.int64) for d in D['polys']]
Cf = [list(d.values()) for d in D['polys']]
n = len(order)


def profile(E, iq, w):
    """degrees after v_j = q^w_j v_j' (w_iq = 0), each equation divided by its q-content"""
    degs = []
    for e in E:
        qe = e[:, iq] + e @ w
        qe = qe - qe.min()
        other = e.sum(axis=1) - e[:, iq]
        degs.append(int((other + qe).max()))
    return degs


def score(degs):
    return (max(degs), sum(degs)) if A.objective == 'max' else (sum(degs), max(degs))


subs = []
print('core', A.core, 'variables', order, 'degrees', sorted(int(e.sum(axis=1).max()) for e in E))
for q in [x for x in A.by.split(',') if x]:
    iq = order.index(q)
    others = [j for j in range(n) if j != iq]
    w = np.zeros(n, dtype=np.int64)
    best = score(profile(E, iq, w))
    if (2 * A.R + 1) ** len(others) <= 200000:
        for cand in itertools.product(range(-A.R, A.R + 1), repeat=len(others)):
            ww = np.zeros(n, dtype=np.int64)
            ww[others] = cand
            sc = score(profile(E, iq, ww))
            if sc < best:
                best, w = sc, ww
    else:
        improved = True
        while improved:
            improved = False
            for j in others:
                for val in range(-A.R, A.R + 1):
                    ww = w.copy(); ww[j] = val
                    sc = score(profile(E, iq, ww))
                    if sc < best:
                        best, w, improved = sc, ww, True
    # apply
    newE = []
    for e in E:
        e = e.copy()
        qe = e[:, iq] + e @ w
        e[:, iq] = qe - qe.min()
        newE.append(e)
    E = newE
    subs.append((q, {order[j]: int(w[j]) for j in others if w[j]}))
    print('scaling by %s: weights %s -> max degree %d, sum %d' % (q, subs[-1][1], max(profile(E, iq, w * 0)), sum(profile(E, iq, w * 0))))
polys = []
for e, c in zip(E, Cf):
    d = {}
    for m, co in zip(map(tuple, e.tolist()), c):
        assert m not in d
        d[m] = co
    polys.append(d)
tagout = A.tagout or A.core + '__r'
pickle.dump(dict(order=order, pars=pars, polys=polys, p=p, rescaled=subs, source=A.core), open('swarm/M48/cache/%s.out' % tagout, 'wb'))
print('RESCALED', json.dumps(dict(tag=tagout, subs=subs, degrees=[int(e.sum(axis=1).max()) for e in E],
                                  terms=[len(e) for e in E])))
