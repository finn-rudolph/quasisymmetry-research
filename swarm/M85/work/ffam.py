# Last updated 2026-11-24 12:14 by M85 (Claude Fable 5.2)
"""M85: the reduced Groebner basis of J_k = I + theta^k (+ zg g(t) - 1) of a toric chart modulo p with t a ring
VARIABLE, for (a) degrevlex in all variables, t last ('drl'; msolve -g 2), or (b) M83's block order (chart variables,
then t; 'block'; msolve -g 2 -e). Saves the full basis as a pickle for frecon.py:
   <SCRATCH>/ffam_g6_<P>_<NAME>_k<k>.pkl  (drl)      <SCRATCH>/tfam_g6_<P>_<NAME>_k<k>.pkl  (block; tfam.py's name)
theta = the product of the boundary variables, or of the variables named by th=... in the spec.
M85_EXTRA="h1;h2": the generators h_i * theta^(k-1) are added (J = I + theta^k + (h_i theta^(k-1)): the ideal of
Lemma C's localised form, one order lower); the pickle name then gets a suffix.
usage: ffam.py SYS.json P NAME SPEC k SCRATCH drl|block [threads] [timeout]      (M83_ORDER: variable order without t)"""
import sys, json, os, hashlib, pickle
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform
from qslib import msolve
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); name = sys.argv[3]; spec = sys.argv[4]; k = int(sys.argv[5]); scr = sys.argv[6]; mo = sys.argv[7]
threads = int(sys.argv[8]) if len(sys.argv) > 8 else 2; timeout = float(sys.argv[9]) if len(sys.argv) > 9 else 600
assert mo in ('drl', 'block')
tag = os.path.basename(sys.argv[1]).split('_N10')[0]
V, bd, A = toric_setup(spec)
dspec = dict(item.split('=', 1) for item in spec.split(';'))
tv = dspec['th'].split('*') if 'th' in dspec else bd
rows = []; G = {}
for p_ in S['polys']:
    if p_['label'] == 'inv':
        for kk, e, c in p_['terms']:
            if e[5] == 1: G[int(kk)] = (G.get(int(kk), 0) + int(c)) % P
        continue
    d = {}
    for kk, e, c in p_['terms']:
        key = (int(kk), tuple(e[:5])); d[key] = (d.get(key, 0) + int(c)) % P
    rows.append({a: v for a, v in d.items() if v})
T = toric_transform(rows, V, bd, A, k, tv)
aff = [v for v in V if v not in bd]
order = aff + ['zg'] + bd + ['t']
if os.environ.get('M83_ORDER'):
    order = os.environ['M83_ORDER'].split(',') + ['t']
    assert sorted(order) == sorted(aff + ['zg'] + bd + ['t']), order
nv = len(order); pos = {v: i for i, v in enumerate(order)}
polys = []
for r in T:
    d = {}
    for key, c in r.items():
        e = [0] * nv; e[pos['t']] = key[0]
        for j, v in enumerate(V): e[pos[v]] = key[1 + j]
        d[tuple(e)] = c
    if d: polys.append(d)
th = [0] * nv
for b in tv: th[pos[b]] = k
polys.append({tuple(th): 1})
gd = {}
for kk, c in G.items():
    if c:
        e = [0] * nv; e[pos['zg']] = 1; e[pos['t']] = kk; gd[tuple(e)] = c
gd[(0,) * nv] = P - 1; polys.append(gd)
extra = [h for h in os.environ.get('M85_EXTRA', '').split(';') if h]
for h in extra:
    hp = msolve.parse_polynomial(h, order)
    d = {}
    for e, c in hp.items():
        ee = list(e)
        for b in tv: ee[pos[b]] += k - 1
        d[tuple(ee)] = int(c) % P
    polys.append(d)
suffix = ('_x' + hashlib.sha256(';'.join(extra).encode()).hexdigest()[:6]) if extra else ''
stem = '%s_%s_%d_%s%s_k%d' % ('ffam' if mo == 'drl' else 'tfam', tag, P, name, suffix, k)
path = os.path.join(scr, stem + '.ms')
msolve.write_input(path, polys, P, order)
run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=threads, elim=(nv - 1 if mo == 'block' else 0))
a = run.answer
head = 'p = %d, line %s, chart %s, theta = %s, k = %d%s, %s, variables %s' % (P, tag, name, '*'.join(tv), k, (', extra generators (%s) theta^%d' % (', '.join(extra), k - 1)) if extra else '', mo, ','.join(order))
if not a.ok:
    print('%s: msolve NO ANSWER (%s) after %.0f s: unfinished' % (head, a.reason, run.seconds)); sys.exit(0)
if mo == 'block':
    def key(e): return (sum(e[:nv - 1]), tuple(-x for x in reversed(e[:nv - 1])), e[nv - 1])
else:
    def key(e): return (sum(e), tuple(-x for x in reversed(e)))
lms = []
for g in a.basis:
    p_ = msolve.parse_polynomial(g, order); lms.append(max(p_, key=key))
print('%s: %d basis elements, %.1f s, max rss %s kB; leading monomials sha256 %s' % (head, len(a.basis), run.seconds, run.max_rss_kb, hashlib.sha256(repr(tuple(sorted(lms))).encode()).hexdigest()[:16]), flush=True)
pickle.dump({'order': order, 'mo': mo, 'P': P, 'spec': spec, 'k': k, 'extra': extra, 'basis': list(a.basis)}, open(os.path.join(scr, stem + '.pkl'), 'wb'))
os.remove(path)
try: os.remove(path + '.out')
except OSError: pass
