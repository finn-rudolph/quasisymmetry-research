"""M60: monomial rescaling of the unknowns of a core by the line/plane parameters (an automorphism of the torus
t u != 0; the M51 referee's idea), chosen by a MILP that minimises  W * max_f deg(f) + sum_f deg(f)  after each
polynomial is divided by its parameter-monomial content.  x_j -> prod_q q^(a_jq) x_j with integer a_jq in [-B, B].

usage: rescale60.py CORE.pkl OUT.pkl [--bound B] [--w W]
For each polynomial only one constraint triple per distinct exponent vector of the unknowns is needed:
  min_q(f) <= e_q + a_q . e_x     (for the smallest e_q among the terms with that e_x),
  D_f >= |e_x| + sum_q (e_q + a_q . e_x - min_q(f))   (for the largest sum_q e_q among those terms).
"""
import sys, pickle, argparse
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('out')
ap.add_argument('--bound', type=int, default=4); ap.add_argument('--w', type=float, default=20.0)
A = ap.parse_args()
D = pickle.load(open(A.core, 'rb'))
names, pars = D['names'], D['params']
pi = [names.index(q) for q in pars]
xi = [i for i in range(len(names)) if i not in pi]
nx, nq, nf = len(xi), len(pi), len(D['polys'])
# variables: a[j][q] (nx*nq), m[f][q] (nf*nq), Dg[f] (nf), M (1)
na = nx * nq
def ia(j, q): return j * nq + q
def im(f, q): return na + f * nq + q
def iD(f): return na + nf * nq + f
iM = na + nf * nq + nf
nv = iM + 1
rows, lo, hi = [], [], []
for f, P in enumerate(D['polys']):
    grp = {}
    for mon in P:
        ex = tuple(mon[i] for i in xi); eq = tuple(mon[i] for i in pi)
        g = grp.setdefault(ex, [list(eq), sum(eq)])
        g[0] = [min(a, b) for a, b in zip(g[0], eq)]
        g[1] = max(g[1], sum(eq))
    for ex, (mineq, maxsum) in grp.items():
        for q in range(nq):          # m_fq - a_q.e_x <= mineq_q
            r = {im(f, q): 1.0}
            for j in range(nx):
                if ex[j]:
                    r[ia(j, q)] = r.get(ia(j, q), 0) - ex[j]
            rows.append(r); lo.append(-np.inf); hi.append(mineq[q])
        # D_f - sum_q a_q.e_x + sum_q m_fq >= |e_x| + maxsum
        r = {iD(f): 1.0}
        for q in range(nq):
            r[im(f, q)] = 1.0
            for j in range(nx):
                if ex[j]:
                    r[ia(j, q)] = r.get(ia(j, q), 0) - ex[j]
        rows.append(r); lo.append(sum(ex) + maxsum); hi.append(np.inf)
    rows.append({iM: 1.0, iD(f): -1.0}); lo.append(0); hi.append(np.inf)
Mx = lil_matrix((len(rows), nv))
for k, r in enumerate(rows):
    for c, v in r.items():
        Mx[k, c] = v
c = np.zeros(nv); c[iM] = A.w
for f in range(nf):
    c[iD(f)] = 1.0
lb = np.full(nv, -np.inf); ub = np.full(nv, np.inf)
lb[:na] = -A.bound; ub[:na] = A.bound
integ = np.zeros(nv); integ[:na] = 1
res = milp(c, constraints=LinearConstraint(Mx.tocsr(), lo, hi), integrality=integ, bounds=Bounds(lb, ub))
assert res.success, res.message
a = np.round(res.x[:na]).astype(int).reshape(nx, nq)
print('rescaling exponents (rows %s, cols %s):' % ([names[i] for i in xi], pars))
print(a)
# apply exactly
newp = []
before = [max(sum(m) for m in P) for P in D['polys']]
for P in D['polys']:
    Q = {}
    for mon, co in P.items():
        m = list(mon)
        for qq, iq in enumerate(pi):
            m[iq] += sum(a[j][qq] * mon[xi[j]] for j in range(nx))
        Q[tuple(m)] = co
    for iq in pi:
        mn = min(m[iq] for m in Q)
        Q = {tuple(e - (mn if k == iq else 0) for k, e in enumerate(m)): co for m, co in Q.items()}
    assert all(min(m) >= 0 for m in Q)
    newp.append(Q)
after = [max(sum(m) for m in P) for P in newp]
print('tdeg before: max %d sum %d; after: max %d sum %d' % (max(before), sum(before), max(after), sum(after)))
print('after:', after)
out = dict(D); out['polys'] = newp
out['meta'] = dict(D['meta']); out['meta']['rescale'] = a.tolist()
# guards stay valid only if they are parameter-only (monomial guards are removed by the parameter guard anyway)
out['guards'] = [g for g in D['guards'] if all(all(m[i] == 0 for i in xi) for m in g)]
pickle.dump(out, open(A.out, 'wb'))
print('WROTE', A.out)
