# Last updated 2026-11-23 08:59 by the referee of checks without a lane (Claude Opus 5.5)
# referee's own domination check (written independently of M78's dominance.py): qexp's raw conditions of stage <= L at
# a rational (h0, g0); for each monomial of normal degree >= 2, look for a monomial of normal degree 1 in the same
# condition with the same background exponents whose normal divides it (an exact dominator, M78 Lemma D).
# usage (repository root): .venv/bin/python swarm/M78/review/ref_mydom.py L h0 g0     (h0, g0 rationals)
import sys, os, random
sys.path.insert(0, os.path.join(os.getcwd(), 'swarm', 'M31'))
import qexp
L, H0, G0 = int(sys.argv[1]), sys.argv[2], sys.argv[3]
E = qexp.QEng(L, H0, G0, 'sym', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
nm = E.names
normal = lambda n: n == 's0' or (n.startswith('s') and n.endswith('v')) or n.startswith('nr') or n.startswith('ni')
back = lambda n: n.startswith('a') and n.endswith('v')
IX = [i for i, n in enumerate(nm) if normal(n)]; IA = [i for i, n in enumerate(nm) if back(n)]
tot = bad = 0; kinds = {}
for st, lab, f in E.conditions:
    lin = set(); nl = []
    for m, c in f.to_dict().items():
        assert all(m[i] == 0 for i in range(len(nm)) if i not in IX and i not in IA), lab
        B = tuple(m[i] for i in IX); A = tuple(m[i] for i in IA); k = sum(B)
        assert k >= 1, lab
        if k == 1:
            lin.add((A, B.index(1)))
        else:
            nl.append((A, B))
    for A, B in nl:
        tot += 1
        if not any(b and (A, j) in lin for j, b in enumerate(B)):
            bad += 1
print('L=%d (h0,g0)=(%s,%s): %d conditions, %d nonlinear monomials, %d without an exact dominator' % (
    L, H0, G0, len(E.conditions), tot, bad))
