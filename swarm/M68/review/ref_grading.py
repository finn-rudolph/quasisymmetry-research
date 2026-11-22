"""Referee of M68: the hidden grading of the B-top forms of CORE10's stage-9 rows, checked on the supports with own
code (no sympy, no m46lib.layers): B = (2, 4, 1, 3, 2) on (s1v, s2v, nr2, nr3, ni2); for each row core[j] the terms of
maximal B-degree (top layer) and of the next B-degree (layer 1); the weight w.e + 5 |a| with w = (3, 1, 4, 2, 3) must be
one number on the top layer of every row.  Also the weighted Bezout number prod d_j / prod B_i of the B-top system.
usage: python ref_grading.py   (from a copy of the repository root)"""
import sys
sys.path.insert(0, 'swarm/M46')
import m46lib
core = m46lib.load_core('stage10')
B = (2, 4, 1, 3, 2); w = (3, 1, 4, 2, 3)
print('variables', m46lib.X)
degs = []
for j in range(5):
    terms = [(e, a) for e, cp in core[j].items() for a in cp]
    bd = lambda e: sum(b * x for b, x in zip(B, e))
    d = max(bd(e) for e, a in terms)
    degs.append(d)
    top = [(e, a) for e, a in terms if bd(e) == d]
    l1 = [(e, a) for e, a in terms if bd(e) == d - 1]
    W = lambda e, a: sum(x * y for x, y in zip(w, e)) + 5 * sum(a)
    print('core[%d]: %d terms, B-degree %d; top layer %d terms, weights %s; layer 1 %d terms, weights %s' % (
        j, len(terms), d, len(top), sorted({W(e, a) for e, a in top}), len(l1), sorted({W(e, a) for e, a in l1})))
num = 1
for d in degs:
    num *= d
print('weighted Bezout number of the B-top system: %d / %d = %s (generic affine fibre 536)' % (num, 2 * 4 * 1 * 3 * 2, num / 48))
