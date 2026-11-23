# Last updated 2026-11-23 08:06 by the prior-art checker of M78 (Claude Opus 5.5)
"""M78 prior-art test 1, control: how the nonlinear monomials are dominated (via s0 or via a shared x'), and a negative
control (a dominator with strictly more a2 is required: the count of failures must be positive, else the test is vacuous).
usage: dominance_control.py L h0 g0"""
import sys, os
sys.path.insert(0, 'swarm/M31')
import qexp
from collections import Counter
L, H0, G0 = int(sys.argv[1]), sys.argv[2], sys.argv[3]
E = qexp.QEng(L, H0, G0, 'sym', verbose=False)
for w in range(5, L + 1): E.solve_stage(w)
names = E.names
isn = lambda n: n == 's0' or (n[0] == 's' and n.endswith('v')) or n.startswith('nr') or n.startswith('ni')
NX = [i for i, n in enumerate(names) if isn(n)]; NA = [i for i, n in enumerate(names) if n.startswith('a') and n.endswith('v')]
is0 = names.index('s0')
c = Counter()
for st, lab, f in E.conditions:
    d = f.to_dict()
    face = {}
    for m in d:
        B = [m[i] for i in NX]
        if sum(B) == 1:
            j = NX[[t for t, b in enumerate(B) if b][0]]
            face.setdefault(j, set()).add(tuple(m[i] for i in NA))
    for m in d:
        B = [m[i] for i in NX]; k = sum(B)
        if k < 2: continue
        A = tuple(m[i] for i in NA)
        c['nl'] += 1
        if m[is0]: c['nl_with_s0'] += 1
        vs0 = m[is0] and A in face.get(is0, ())
        vx = any(m[i] and A in face.get(i, ()) for i in NX if i != is0)
        if vs0: c['dom_via_s0_exact'] += 1
        if vx: c['dom_via_xprime_exact'] += 1
        if not vs0 and not vx: c['undominated_exact'] += 1
        # negative controls: dominator must have strictly more of a2 (fails if test is trivial)
        A2 = tuple(a + (1 if t == 0 else 0) for t, a in enumerate(A))
        if not any(m[i] and any(all(x >= y for x, y in zip(Ap, A2)) for Ap in face.get(i, ())) for i in NX):
            c['ctrl_strict_a2_fail'] += 1
        # control: dominator not sharing a normal factor (any face monomial with same A) - weaker
        if not any(A in v for v in face.values()): c['no_face_with_same_A'] += 1
print(L, H0, G0, dict(c))
