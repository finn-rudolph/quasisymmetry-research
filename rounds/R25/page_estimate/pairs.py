"""Natural pairs: a terse project proof and a later step-by-step version of the same part."""
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure as m
P = {
 'E1b: X186 rotation s.1 and s.3 | M280 E1b without Lean notes': ([('swarm/X186/rotation.md', 5, 60), ('swarm/X186/rotation.md', 79, 108)], [('swarm/M280/proofs/B4.5_E1b.md', 13, 186)]),
 'E1c: X186 rotation s.4 | M280 expansions s.4': ([('swarm/X186/rotation.md', 109, 129)], [('swarm/M280/proofs/B4.5_expansions.md', 104, 152)]),
 'E2b: X186 sources s.5 | M280 E2b without Lean notes': ([('swarm/X186/sources.md', 184, 256)], [('swarm/M280/proofs/B4.5_E2b.md', 15, 223)]),
 'O: X186 sources s.3 | M280 O4 + expansions s.6': ([('swarm/X186/sources.md', 108, 139)], [('swarm/M280/proofs/B4.5_O4.md', 11, 90), ('swarm/M280/proofs/B4.5_expansions.md', 226, 333)]),
 'G: X186 proof s.3 | M280 expansions s.1': ([('swarm/X186/proof.md', 74, 102)], [('swarm/M280/proofs/B4.5_expansions.md', 14, 60)]),
 '19pi: X313 evaluation | X324 NL1b s.1-6': ([('swarm/X313/evaluation.md', 7, 81)], [('swarm/X324/NL1b.md', 45, 426)]),
}
items = {}
for i, (k, (a, b)) in enumerate(P.items()):
    items['a%d' % i] = '\n\n'.join(m.src(x) for x in a); items['b%d' % i] = '\n\n'.join(m.src(x) for x in b)
pg = m.typeset(items, 'pairs')
ta = tb = 0
for i, k in enumerate(P):
    a, b = pg['a%d' % i], pg['b%d' % i]; ta += a; tb += b
    print('%-66s %.2f -> %.2f  factor %.2f' % (k, a, b, b / a))
print('together %.2f -> %.2f factor %.2f' % (ta, tb, tb / ta))
