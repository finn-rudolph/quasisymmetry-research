# Last updated 2026-11-23 08:06 by the prior-art checker of M78 (Claude Opus 5.5)
"""M78 prior-art test 1, all (h0, g0): where can exact-background domination fail?

As dominance.py, with h0, g0 symbolic (qexp over Q). For every monomial a^A x^B of normal degree k >= 2 of a raw
condition, its exact dominators are the linear monomials a^A x_j of the same condition with x_j in the support of B
(x_j = s0 allowed when B contains s0). Domination fails at (h0*, g0*) only if the coefficients (polynomials in h0, g0)
of ALL its exact dominators vanish there. This script computes, per distinct dominator set, the gcd of the dominator
coefficients and prints the distinct irreducible factors of these gcds (the curves where domination may fail; the
monomial's own coefficient is not checked, so a listed curve can be an over-count). Optional ('points'): the common
zeros of two coprime dominator coefficients (isolated points where domination may fail).

usage: dominance_sym.py L [points]
Run of record (L = 11, without 'points' not yet available): the stored log came from the first version, which ran the
points section unconditionally and aborted there (flint allocation failure under a 2.5 GB virtual-memory cap) after
printing the curve list; the buffered tail of that list (curves met by one monomial) may be incomplete.
"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
import qexp
from flint import fmpq_mpoly_ctx, Ordering

L = int(sys.argv[1])
t0 = time.time()
E = qexp.QEng(L, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
names = E.names
print('L=%d built %.1fs; %d conditions' % (L, time.time() - t0, len(E.conditions)), flush=True)
isn = lambda n: n == 's0' or (n[0] == 's' and n.endswith('v')) or n.startswith('nr') or n.startswith('ni')
NX = [i for i, n in enumerate(names) if isn(n)]
NA = [i for i, n in enumerate(names) if n.startswith('a') and n.endswith('v')]
ih, ig = names.index('h0'), names.index('g0')
is0 = names.index('s0')
other = [i for i, n in enumerate(names) if i not in NX and i not in NA and i not in (ih, ig)]
P = fmpq_mpoly_ctx.get(['h0', 'g0'], Ordering.degrevlex)

nl_total = 0; undominated_generic = 0
gcd_factors = {}     # factor string -> count of N-monomials
coprime_sets = {}    # frozenset of coefficient strings -> list of polys (dominator coefficients), count
for ri, (st, lab, f) in enumerate(E.conditions):
    d = f.to_dict()
    for m in d:
        assert all(m[i] == 0 for i in other), (lab, 'unexpected variable')
    lin = {}   # (A, j) -> coefficient poly in (h0, g0)
    nl = {}    # (A, B) -> True
    for m, co in d.items():
        B = tuple(m[i] for i in NX); k = sum(B); A = tuple(m[i] for i in NA)
        if k == 1:
            j = [t for t, b in enumerate(B) if b][0]
            key = (A, j)
            mono = {(m[ih], m[ig]): co}
            lin[key] = lin.get(key, P.from_dict({})) + P.from_dict(mono)
        elif k >= 2:
            nl[(A, B)] = True
    for (A, B) in nl:
        nl_total += 1
        dom = [lin[(A, j)] for j, b in enumerate(B) if b and (A, j) in lin and not lin[(A, j)].is_zero()]
        if not dom:
            undominated_generic += 1
            continue
        g = dom[0]
        for q in dom[1:]:
            g = g.gcd(q)
            if g.total_degree() == 0:
                break
        if g.total_degree() > 0:
            for fac, e in g.factor()[1]:
                s = str(fac)
                gcd_factors[s] = gcd_factors.get(s, 0) + 1
        key = frozenset(str(q) for q in dom[:3])
        if key not in coprime_sets:
            coprime_sets[key] = [dom[:3], 0]
        coprime_sets[key][1] += 1
print('nonlinear monomials %d; with no exact dominator at generic (h0, g0): %d' % (nl_total, undominated_generic))
print('curves where every exact dominator of some monomial vanishes (irreducible factors of the gcds), with counts:')
for s, c in sorted(gcd_factors.items(), key=lambda t: -t[1]):
    print('   %-40s %d' % (s, c), flush=True)
if len(sys.argv) < 3 or sys.argv[2] != 'points':
    print('time %.1fs' % (time.time() - t0), flush=True)
    sys.exit(0)
# points: a point where every exact dominator of a monomial vanishes lies on a factor of its first dominator
# coefficient and on a factor of its second; collect the distinct factor pairs and intersect them (resultants)
import sympy as sp
h, gg = sp.symbols('h0 g0')
fcache = {}
def facs(q):
    s = str(q)
    if s not in fcache:
        fcache[s] = frozenset(str(fac) for fac, e in q.factor()[1]) if q.total_degree() > 0 else frozenset()
    return fcache[s]
pairs = {}
single = 0
for key, (dom, c) in coprime_sets.items():
    if len(dom) == 1:
        single += c
        continue
    if dom[0].gcd(dom[1]).total_degree() > 0:
        continue
    for a in facs(dom[0]):
        for b in facs(dom[1]):
            if a != b:
                k2 = tuple(sorted((a, b)))
                pairs[k2] = pairs.get(k2, 0) + c
print('monomials with exactly one exact dominator: %d (their failure curve is listed above)' % single)
print('distinct factor pairs of two coprime dominator coefficients: %d; their common zeros (sympy, over Q-bar):' % len(pairs))
for (a, b), c in sorted(pairs.items(), key=lambda t: -t[1])[:40]:
    A = sp.sympify(a.replace('^', '**')); B = sp.sympify(b.replace('^', '**'))
    sol = sp.solve([A, B], [h, gg], dict=True)
    print('   %s = %s = 0 (%d monomials): %s' % (a, b, c, sol[:6]))
print('time %.1fs' % (time.time() - t0), flush=True)
