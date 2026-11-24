# Last updated 2026-11-23 21:40 by M83 (Claude Fable 5.2)
"""M83 (extension): the order-k boundary ideal J_k of the chart cv (weights w on the five jet unknowns; mu-cover if
w_c > 1; no inverse row) as a family over the line: t an unknown, block order (chart variables, DRL, tau last) >> t,
msolve -g 2 -e (qslib.msolve), modulo p. Prints the minimal leading monomials in the chart variables (sha256) and the
roots of the leading coefficients of ALL basis elements (Gianni-Kalkbrener: off them the specialised basis is a
Groebner basis of J_k(t0) with the same leading monomials). Saves the selected minimal elements for recon5.py.
usage: fam5.py SYS.json P w_a2v,..,w_nr3 chartvar k SCRATCH [threads] [timeout]"""
import sys, json, os, hashlib, pickle
sys.path.insert(0, 'swarm/M83/work')
from chartlib import chart5
from qslib import msolve
from flint import nmod_poly
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); w = [int(x) for x in sys.argv[3].split(',')]; cv = sys.argv[4]; k = int(sys.argv[5]); scr = sys.argv[6]
threads = int(sys.argv[7]) if len(sys.argv) > 7 else 2; timeout = float(sys.argv[8]) if len(sys.argv) > 8 else 800
tag = os.path.basename(sys.argv[1]).split('_N10')[0]
yn, rows, lab, Ds = chart5(S, P, w, cv, None, maxtau=k - 1)
order = yn + ['tau', 't']          # msolve order: first variable largest; t last and in its own block
nv = len(order)
polys = []
for r in rows:
    d = {}
    for key, v in r.items():
        kk, te = key[0], key[1]
        d[tuple(key[2:]) + (te, kk)] = v
    if d: polys.append(d)
polys.append({(0,) * len(yn) + (k, 0): 1})
GUARD = os.environ.get('M83_GUARD', '1') == '1'     # invert the guard polynomial of the line (from the inverse row): zg*G(t) - 1
if GUARD:
    G = {}
    for p_ in S['polys']:
        if p_['label'] == 'inv':
            for kk, e, c in p_['terms']:
                if e[5] == 1: G[int(kk)] = (G.get(int(kk), 0) + int(c)) % P
    ny = len(yn)                                    # zg sits between the y's and tau (first in the list is far slower)
    order = yn + ['zg', 'tau', 't']; nv = len(order)
    polys = [{key[:ny] + (0,) + key[ny:]: v for key, v in d.items()} for d in polys]
    gd = {(0,) * ny + (1, 0, kk): c for kk, c in G.items() if c}; gd[(0,) * nv] = P - 1
    polys.append(gd)
path = os.path.join(scr, 'fam5_%s_%d_%s_k%d%s.ms' % (tag, P, cv, k, '' if os.environ.get('M83_GUARD', '1') == '1' else '_ng'))
msolve.write_input(path, polys, P, order)
run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=threads, elim=nv - 1)
a = run.answer
if not a.ok:
    print('p = %d, line %s, w = %s, chart %s, k = %d: msolve NO ANSWER (%s) after %.0f s: unfinished' % (P, tag, w, cv, k, a.reason, run.seconds)); sys.exit(0)
def dpkey(ee): return (sum(ee), tuple(-x for x in reversed(ee)))
best, roots, nonlin = {}, set(), set()
for g in a.basis:
    d = {e: int(c) % P for e, c in msolve.parse_polynomial(g, order).items()}
    top = max(set(e[:nv - 1] for e in d), key=dpkey)
    co = {e[nv - 1]: c for e, c in d.items() if e[:nv - 1] == top}
    dl = max(co)
    if sum(top) == 0:
        print('   element in t alone:', g[:120]); continue
    if dl > 0:
        for f, mlt in nmod_poly([co.get(i, 0) for i in range(dl + 1)], P).factor()[1]:
            cf = [int(x) for x in f.coeffs()]
            if len(cf) == 2: roots.add((-cf[0] * pow(cf[1], -1, P)) % P)
            else: nonlin.add(tuple(cf))
    if top not in best or dl < best[top][0]: best[top] = (dl, d)
mins = [m for m in best if not any(m2 != m and all(x <= y for x, y in zip(m2, m)) for m2 in best)]
s = sorted('*'.join('%s^%d' % (n, e) if e > 1 else n for n, e in zip(order, m) if e) for m in mins)
def small(v):
    for b in range(1, 60):
        a_ = v * b % P
        if a_ > P // 2: a_ -= P
        if abs(a_) <= 100: return '%d/%d' % (a_, b) if b > 1 else str(a_)
    return str(v)
print('p = %d, line %s, w = %s, chart %s, k = %d: %d basis elements, %.1f s; minimal leading monomials %d, sha256 %s; roots of the leading coefficients: %s%s' %
      (P, tag, w, cv, k, len(a.basis), run.seconds, len(mins), hashlib.sha256('\n'.join(s).encode()).hexdigest()[:16], sorted(small(v) for v in roots),
       ('; non-linear factors of degrees %s' % sorted(len(f) - 1 for f in nonlin)) if nonlin else ''), flush=True)
pickle.dump({'order': order, 'mins': {m: best[m] for m in mins}, 'P': P, 'w': w, 'cv': cv, 'k': k, 'roots': sorted(roots), 'nonlin': sorted(nonlin)},
            open(os.path.join(scr, 'fam5_%s_%d_%s_k%d%s.pkl' % (tag, P, cv, k, '' if GUARD else '_ng')), 'wb'))
