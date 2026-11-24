# Last updated 2026-11-23 20:12 by M83 (Claude Fable 5.2)
"""M83: the order-k boundary ideal J_k of a chart-N line system as a FAMILY over the line: t is an unknown, block
order (chart variables >> t) by msolve -e (qslib.msolve), characteristic p. For every basis element the leading
coefficient in F_p[t] (w.r.t. the chart variables, dp) is collected: at every t0 that is not a root of one of them
the specialised basis is a Groebner basis of J_k(t0) with the same leading monomials (Gianni, Kalkbrener), so the
roots contain the special values of the direction on the line. Prints the leading monomials (chart variables) and
the factorisation pattern of the product of the leading coefficients.
usage: jk_family.py SYS.json P w kv k SCRATCH"""
import sys, json, os, hashlib
sys.path.insert(0, 'swarm/M83/work')
from chartlib import chart
from qslib import msolve
from flint import nmod_mpoly_ctx, Ordering, nmod_poly
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); w = [int(x) for x in sys.argv[3].split(',')]; kv = sys.argv[4]; k = int(sys.argv[5]); scr = sys.argv[6]
yn, F, lab, Ds = chart(S, P, w, kv, None, maxtau=k - 1)
order = [v for v in yn if v not in ('tau', 't')] + ['tau', 't']
if os.environ.get('M83_ORDER'):      # another order of the chart variables (t stays last), e.g. to tell coordinate artefacts from special values
    order = os.environ['M83_ORDER'].split(',') + ['t']; assert sorted(order) == sorted(yn), (order, yn)
F = F + ['1*tau^%d' % k]
path = os.path.join(scr, 'jk_family_%d_%s_%d%s.ms' % (P, kv, k, '_alt' if os.environ.get('M83_ORDER') else ''))
msolve.write_input(path, F, P, order)
run = msolve.run_msolve(path, timeout=1500, mode='g2', threads=2, elim=len(order) - 1)
a = run.answer
print('p = %d, w = %s, chart %s, k = %d: msolve -e %d: %s %s, %d elements, %.1f s' % (P, w, kv, k, len(order) - 1, a.status, a.reason, len(a.basis), run.seconds), flush=True)
ctx = nmod_mpoly_ctx.get(order, P, Ordering.degrevlex)
nv = len(order)
lms, lcs = [], []
for g in a.basis:
    d = msolve.parse_polynomial(g, order)
    # leading monomial w.r.t. dp on the chart variables (first nv-1 slots), then its coefficient in t
    def key(e):
        ee = e[:nv - 1]
        return (sum(ee), tuple(-x for x in reversed(ee)))
    top = max(set(e[:nv - 1] for e in d), key=lambda ee: (sum(ee), tuple(-x for x in reversed(ee))))
    co = {}
    for e, c in d.items():
        if e[:nv - 1] == top: co[e[nv - 1]] = int(c) % P
    lms.append(top); lcs.append(nmod_poly([co.get(i, 0) for i in range(max(co) + 1)], P))
gens = {}
for m, c in zip(lms, lcs):
    if sum(m) == 0: continue   # elements in t alone
    gens.setdefault(m, []).append(c)
print('elements in t alone:', [str(c) for m, c in zip(lms, lcs) if sum(m) == 0][:3])
mins = [m for m in gens if not any(all(a <= b for a, b in zip(m2, m)) and m2 != m for m2 in gens)]
s = sorted('*'.join('%s^%d' % (n, e) if e > 1 else n for n, e in zip(order, m) if e) for m in mins)
print('minimal leading monomials over F_p(t): %d; sha256 of the list %s' % (len(mins), hashlib.sha256('\n'.join(s).encode()).hexdigest()[:16]))
fac = {}
for m in gens:
    for c in gens[m]:
        if c.degree() == 0: continue
        for f, mult in c.factor()[1]:
            fac[tuple(int(x) for x in f.coeffs())] = 1
print('degrees of the leading coefficients: max %d; distinct irreducible factors: %d, by degree %s' % (max(c.degree() for cs in gens.values() for c in cs), len(fac), {d: sum(1 for f in fac if len(f) - 1 == d) for d in sorted(set(len(f) - 1 for f in fac))}))
rat = sorted((-f[0] * pow(f[1], -1, P)) % P for f in fac if len(f) == 2)
print('rational roots (candidate special t):', rat)
def small(v):
    for b in range(1, 40):
        a_ = v * b % P
        if a_ > P // 2: a_ -= P
        if abs(a_) <= 60: return '%d/%d' % (a_, b) if b > 1 else str(a_)
    return str(v)
print('   as small rationals where possible:', [small(v) for v in rat])
