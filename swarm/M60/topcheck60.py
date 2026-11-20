"""M60: is a core regular at infinity for weights w?  The w-weighted top forms of the core polynomials (parameters
weight 1 unless given) are Kummer-substituted (x -> x^w, so they become homogeneous in the standard grading) and
msolve computes their reduced Groebner basis: a finite vdim means the top forms have only the trivial common zero
(no solutions at infinity in the weighted compactification); vdim None means a positive-dimensional cone at infinity.
usage: topcheck60.py CORE.pkl "s1v=2,nr3=3,..." [--keep i,j,...] [--timeout S]"""
import sys, os, pickle, argparse
from flint import nmod_mpoly_ctx
from qslib import msolve
ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('w'); ap.add_argument('--keep', default='')
ap.add_argument('--timeout', type=float, default=300)
A = ap.parse_args()
D = pickle.load(open(A.core, 'rb'))
names, p = D['names'], D['p']
w = {n: 1 for n in names}
for it in A.w.split(','):
    v, x = it.split('='); w[v] = int(x)
wv = [w[n] for n in names]
C = nmod_mpoly_ctx.get(names, p, 'degrevlex')
idx = [int(x) for x in A.keep.split(',')] if A.keep else range(len(D['polys']))
tops = []
for k in idx:
    P = D['polys'][k]
    wd = {m: sum(a * b for a, b in zip(m, wv)) for m in P}
    top = max(wd.values())
    # Kummer substitution: exponent e_j -> e_j (the variable y_j stands for x_j^(1/w_j)); in y the monomial x^e is
    # y^(w*e), of standard degree = weighted degree
    tops.append(C.from_dict({tuple(a * b for a, b in zip(m, wv)): c for m, c in P.items() if wd[m] == top}))
SCR = os.environ.get('M60_SCR', '.')
path = os.path.join(SCR, 'top_%s.ms' % A.w.replace(',', '_').replace('=', ''))
msolve.write_input(path, tops, p, names)
r = msolve.run_msolve(path, timeout=A.timeout, mode='g2', threads=4, linalg=44, max_pairs=300)
ans = r.answer
def cone_dim(lms, names):
    import itertools, re
    ev = []
    for lm in lms:
        e = set()
        for fac in lm.split('*'):
            fac = fac.strip()
            nm = re.match(r'([A-Za-z_][A-Za-z_0-9]*)', fac)
            if nm and nm.group(1) in names:
                e.add(nm.group(1))
        ev.append(e)
    best = 0
    for r in range(len(names), -1, -1):
        for S in itertools.combinations(names, r):
            Sset = set(S)
            if all(not e.issubset(Sset) for e in ev):
                return r
    return 0


if ans.ok:
    vd = ans.vdim() if not ans.is_unit else 0
    if vd is None:
        print('affine dimension of the top-form cone: %d (of %d variables)' % (cone_dim(ans.leading_monomials(), list(ans.variables)), len(ans.variables)))
    print('weights %s: top forms of %d polys; GB %s in %.1fs; vdim %s -> %s' % (
        A.w, len(tops), ans.status, r.seconds, vd, 'REGULAR at infinity (only the origin)' if vd is not None else 'cone at infinity is positive-dimensional'))
else:
    print('weights %s: no answer (%s) in %.1fs' % (A.w, ans.reason[:80], r.seconds))
