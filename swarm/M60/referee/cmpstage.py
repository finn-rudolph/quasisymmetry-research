"""Referee M60: are the stage <= 10 conditions of the L = 11 export identical (over Q) to the L = 10 export?"""
import sys, json
sys.path.insert(0, sys.argv[3])
import qexp
c1, n1, k1, m1 = qexp.load(sys.argv[1]); c2, n2, k2, m2 = qexp.load(sys.argv[2])
def key(names, f):
    return frozenset((tuple((names[i], e) for i, e in enumerate(m) if e), str(c)) for m, c in zip(f.monoms(), f.coeffs()))
A = [(st, key(n1, f)) for st, lab, f in k1]
B = [(st, key(n2, f)) for st, lab, f in k2 if st <= 10]
print('L10 export: %d conds, stages %s' % (len(A), sorted(set(s for s, _ in A))))
print('L11 export stage<=10: %d conds; stage 11: %d' % (len(B), sum(1 for st, l, f in k2 if st == 11)))
print('same multiset with stages:', sorted(A, key=lambda x: (x[0], hash(x[1]))) == sorted(B, key=lambda x: (x[0], hash(x[1]))), set(A) == set(B))
used = set(n for st, l, f in k2 if st <= 10 for i, n in enumerate(n2) if f.degrees()[i])
print('variables in stage<=10 conds of L11:', sorted(used))
