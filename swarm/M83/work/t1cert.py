# Last updated 2026-11-24 10:17 by M83 (Claude Fable 5.2)
"""M83 (extension): (T1) of Corollary T for a toric chart over the whole line, with an explicit list, WITHOUT the
block-order family of J_(k+1).
   J = I + theta^(k+1) (+ guard inverse zg) in F_p[chart variables, zg, t], t an ordinary variable.
   1. msolve: reduced Groebner basis G of J for degrevlex in all variables (t last); far cheaper than the block order.
   2. Singular (G declared a standard basis): normal forms n_i of t^i theta^k, i = 0, 1, ...; the first F_p-linear
      relation sum d_i n_i = 0 gives D(t) = sum d_i t^i with D(t) theta^k in J, the generator of (J : theta^k) ∩ F_p[t].
   3. Singular: reduce(D * theta^k, G) == 0 (the certificate: a reduction to zero is a representation in (G)).
Consequence: for every t0 in the algebraic closure of F_p with D(t0) != 0 (and guard != 0), theta^k lies in
I(t0) + theta^(k+1), hence in I(t0) locally at every point with theta = 0 (Nakayama; Remark 6 of theorem.md Sec. 2).
The roots of D are the exceptional values of (T1) for this chart; D is minimal for the statement
"theta^k in I(t0) + theta^(k+1) globally on the chart" only up to what the specialisation loses.
LOCALISED FORM (M83_EXTRA="h1;h2;..." polynomials in the chart variables, msolve syntax): J is enlarged by the
h_i * theta^k. Then D(t) theta^k in J gives (D(t) - sum h_i s_i) theta^k in I + theta^(k+1): for D(t0) != 0 the
function theta^k lies in I(t0) + theta^(k+1), hence in I(t0), locally at every point of {theta = 0} where all h_i
vanish (e.g. h = U: the corner points {T = U = 0} of a chart with theta = T; h = yn2: the points with yn2 = 0).
OPEN SET (M83_INV="h"): a variable zi with zi h - 1 is added: the same statement on {h != 0}.
usage: t1cert.py SYS.json P NAME SPEC k SCRATCH [threads] [timeout] [maxdeg]      (M83_ORDER as in tfam.py)"""
import sys, json, os, hashlib, time
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform, singular
from qslib import msolve
from flint import nmod_poly, nmod_mat
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); name = sys.argv[3]; spec = sys.argv[4]; k = int(sys.argv[5]); scr = sys.argv[6]
threads = int(sys.argv[7]) if len(sys.argv) > 7 else 1; timeout = float(sys.argv[8]) if len(sys.argv) > 8 else 600
maxdeg = int(sys.argv[9]) if len(sys.argv) > 9 else 120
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
T = toric_transform(rows, V, bd, A, k + 1, tv)
aff = [v for v in V if v not in bd]
order = aff + ['zg'] + bd + ['t']
if os.environ.get('M83_ORDER'):
    order = os.environ['M83_ORDER'].split(',') + ['t']
    assert sorted(order) == sorted(aff + ['zg'] + bd + ['t']), order
inv = os.environ.get('M83_INV', '')          # the open set {inv != 0}: a variable zi with zi * inv - 1
if inv:
    order.insert(order.index('zg'), 'zi')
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
for b in tv: th[pos[b]] = k + 1
polys.append({tuple(th): 1})
gd = {}
for kk, c in G.items():
    if c:
        e = [0] * nv; e[pos['zg']] = 1; e[pos['t']] = kk; gd[tuple(e)] = c
gd[(0,) * nv] = P - 1; polys.append(gd)
extra = [h for h in os.environ.get('M83_EXTRA', '').split(';') if h]
for h in extra:
    hp = msolve.parse_polynomial(h, order)
    d = {}
    for e, c in hp.items():
        ee = list(e)
        for b in tv: ee[pos[b]] += k
        d[tuple(ee)] = int(c) % P
    polys.append(d)
if inv:
    hp = msolve.parse_polynomial(inv, order)
    gi = {}
    for e, c in hp.items():
        ee = list(e); ee[pos['zi']] += 1; gi[tuple(ee)] = int(c) % P
    gi[(0,) * nv] = P - 1; polys.append(gi)
variant = hashlib.sha256((';'.join(extra) + '|' + inv).encode()).hexdigest()[:6] if (extra or inv) else 'glob'
path = os.path.join(scr, 't1cert_%s_%d_%s_k%d_%s.ms' % (tag, P, name, k, variant))
msolve.write_input(path, polys, P, order)
run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=threads, elim=0)
a = run.answer
head = 'p = %d, line %s, chart %s, theta = %s, k = %d%s, order %s' % (P, tag, name, '*'.join(tv), k, ((', localised at {%s = 0}' % ' = '.join(extra)) if extra else '') + ((', on the open set {%s != 0}' % inv) if inv else ''), ','.join(order))
if not a.ok:
    print('%s: msolve (degrevlex, t a variable) NO ANSWER (%s) after %.0f s: unfinished' % (head, a.reason, run.seconds)); sys.exit(0)
print('%s: degrevlex basis of J_%d with t a variable: %d elements, %.1f s, max rss %s kB' % (head, k + 1, len(a.basis), run.seconds, run.max_rss_kb), flush=True)
gens = ',\n'.join(g.replace(' ', '') for g in a.basis)
thk = '*'.join('%s^%d' % (b, k) for b in tv)
t0 = time.time()
def nfs(lo, hi, start):
    """normal forms of t^i theta^k for lo <= i <= hi, given the normal form of t^(lo-1) theta^k (start) or None"""
    code = ('ring r = %d, (%s), dp;\noption(redSB);\nideal G = %s;\nattrib(G, "isSB", 1);\npoly n = %s;\nint i;\n'
            'for (i = %d; i <= %d; i++) { n = reduce(n, G); print("NF " + string(i) + " " + string(n)); n = t * n; }\nquit;\n'
            % (P, ','.join(order), gens, ('reduce(%s, G)' % thk) if start is None else 't*(%s)' % start, lo, hi))
    out = singular(code, timeout=3000, mem_kb=5000000)
    res = {}
    for l in out.split('\n'):
        if l.startswith('NF '):
            _, i, s = l.split(' ', 2); res[int(i)] = s.strip()
    return res, out
NF = {}; D = None; step = 24; lo = 0; mons = {}
while lo <= maxdeg and D is None:
    res, out = nfs(lo, lo + step - 1, NF.get(lo - 1))
    if len(res) < step:
        print('   Singular gave %d of %d normal forms; tail: %s' % (len(res), step, out[-300:].replace('\n', ' | '))); break
    NF.update(res)
    vecs = []
    for i in range(lo + step):
        d = msolve.parse_polynomial(NF[i], order) if NF[i] != '0' else {}
        for e in d: mons.setdefault(e, len(mons))
        vecs.append(d)
    M = nmod_mat(len(vecs), max(len(mons), 1), P)
    for i, d in enumerate(vecs):
        for e, c in d.items(): M[i, mons[e]] = int(c) % P
    # first i with n_i in the span of n_0..n_(i-1): rank of the first i+1 rows equals rank of the first i rows
    Mt = M.transpose()
    for i in range(lo + step):
        sub = nmod_mat(len(mons) or 1, i + 1, P)
        for r_ in range(len(mons)):
            for c_ in range(i + 1): sub[r_, c_] = Mt[r_, c_]
        ns = sub.nullspace()
        if ns[1] > 0:
            X = ns[0]; d = [int(X[j, 0]) for j in range(i + 1)]
            assert d[i] != 0
            inv = pow(d[i], -1, P); D = [x * inv % P for x in d]; break
    lo += step
if D is None:
    print('%s: no relation among the normal forms of t^i theta^k up to i = %d: (T1) at order %d NOT certified (unfinished or false)' % (head, lo - 1, k)); sys.exit(0)
Dp = nmod_poly(D, P)
Ds = '+'.join('%d*t^%d' % (c, i) for i, c in enumerate(D) if c)
code = ('ring r = %d, (%s), dp;\nideal G = %s;\nattrib(G, "isSB", 1);\npoly D = %s;\nprint("CERT " + string(reduce(D * %s, G) == 0));\nquit;\n' % (P, ','.join(order), gens, Ds, thk))
out = singular(code, timeout=3000, mem_kb=5000000)
cert = [l for l in out.split('\n') if l.startswith('CERT ')]
def small(v):
    for b in range(1, 300):
        a_ = v * b % P
        if a_ > P // 2: a_ -= P
        if abs(a_) <= 300: return '%d/%d' % (a_, b) if b > 1 else str(a_)
    return str(v)
fac = []
for f, mlt in Dp.factor()[1]:
    cf = [int(x) for x in f.coeffs()]
    fac.append(('root %s' % small((-cf[0] * pow(cf[1], -1, P)) % P) if len(cf) == 2 else 'irreducible of degree %d' % (len(cf) - 1)) + (' (multiplicity %d)' % mlt if mlt > 1 else ''))
print('%s: D(t) of degree %d with D(t) theta^%d in J_%d; certificate reduce(D theta^k, G) == 0: %s; %.0f s Singular\n   factors of D mod p: %s\n   D = %s  [sha256 %s]' %
      (head, len(D) - 1, k, k + 1, cert[0].split()[1] if cert else '? ' + out[-200:], time.time() - t0, '; '.join(fac) if fac else '(constant: no exceptional value)', Ds, hashlib.sha256(Ds.encode()).hexdigest()[:16]), flush=True)
for f_, mlt in Dp.factor()[1]:
    if f_.degree() > 1: print('   factor of D (coefficients, constant term first): %s' % [int(x) for x in f_.coeffs()])
json.dump({'P': P, 'name': name, 'k': k, 'order': order, 'extra': extra, 'inv': inv, 'D': D}, open(os.path.join(scr, 't1cert_%s_%d_%s_k%d_%s.json' % (tag, P, name, k, variant)), 'w'))
