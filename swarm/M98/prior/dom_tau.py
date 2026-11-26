# Last updated 2026-11-26 10:20 by the prior-art check of M98 (Claude Opus 5.5)
"""M98 prior-art check, test 2: which of M78's domination failures lie on g0 = 2h0 (edcba67e: 13 monomials)?
Same rule as swarm/M78/prior/dominance_sym.py (qexp over Q, h0, g0, s0 symbolic; for every monomial a^A x^B of normal
degree >= 2 its exact dominators are the linear monomials a^A x_j of the same condition with x_j | x^B); here every
monomial whose dominator gcd has the factor 2h0 - g0 is printed with its condition, its dominators and their
coefficients factored (to see whether they are of the form tau * a_n * s_j, tau = g0/2 - h0).
usage: swarm/sw run M98 swarm/M98/prior/dom_tau.py L"""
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
print('== dom_tau.py L=%d built %.1fs; %d conditions' % (L, time.time() - t0, len(E.conditions)), flush=True)
isn = lambda n: n == 's0' or (n[0] == 's' and n.endswith('v')) or n.startswith('nr') or n.startswith('ni')
NX = [i for i, n in enumerate(names) if isn(n)]
NA = [i for i, n in enumerate(names) if n.startswith('a') and n.endswith('v')]
ih, ig = names.index('h0'), names.index('g0')
P = fmpq_mpoly_ctx.get(['h0', 'g0'], Ordering.degrevlex)
h0, g0 = P.gens()


def mon(A, B):
    s = [('%s^%d' % (names[NA[i]], a) if a > 1 else names[NA[i]]) for i, a in enumerate(A) if a]
    s += [('%s^%d' % (names[NX[i]], b) if b > 1 else names[NX[i]]) for i, b in enumerate(B) if b]
    return '*'.join(s) or '1'


def fac(q):
    c, fl = q.factor()
    return '%s*%s' % (c, '*'.join('(%s)%s' % (f, '^%d' % e if e > 1 else '') for f, e in fl))


hits = 0
for ri, (st, lab, f) in enumerate(E.conditions):
    d = f.to_dict()
    lin, nl = {}, {}
    for m, co in d.items():
        B = tuple(m[i] for i in NX); k = sum(B); A = tuple(m[i] for i in NA)
        if k == 1:
            j = [t for t, b in enumerate(B) if b][0]
            lin[(A, j)] = lin.get((A, j), P.from_dict({})) + P.from_dict({(m[ih], m[ig]): co})
        elif k >= 2:
            nl[(A, B)] = nl.get((A, B), P.from_dict({})) + P.from_dict({(m[ih], m[ig]): co})
    for (A, B), own in nl.items():
        dom = [((A, j), lin[(A, j)]) for j, b in enumerate(B) if b and (A, j) in lin and not lin[(A, j)].is_zero()]
        if not dom:
            continue
        g = dom[0][1]
        for _, q in dom[1:]:
            g = g.gcd(q)
        if g.total_degree() > 0 and (any(str(fa) in ('2*h0 - g0', 'g0 - 2*h0', '-2*h0 + g0') for fa, e in g.factor()[1])):
            hits += 1
            print('-- stage %d %s: monomial %s (own coefficient %s)' % (st, lab, mon(A, B), fac(own) if not own.is_zero() else '0'))
            for (A_, j), q in dom:
                print('     dominator %s: %s' % (mon(A_, tuple(1 if t == j else 0 for t in range(len(NX)))), fac(q)))
print('monomials on 2h0 - g0: %d; time %.1fs' % (hits, time.time() - t0), flush=True)
