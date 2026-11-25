"""M87 review: row supports of M60's plane core at h0 = 3 and h0 = 5 (mod 65521, same pivots). usage: support_3_vs_5.py CORE3.pkl CORE5.pkl"""
import pickle, sys
A = pickle.load(open(sys.argv[1], 'rb')); B = pickle.load(open(sys.argv[2], 'rb'))
assert A['names'] == B['names'], (A['names'], B['names'])
print('names', A['names'], 'pivots equal:', [x[0] for x in A['pivots']] == [x[0] for x in B['pivots']])
tot = onlyA = onlyB = 0
for i, (f, g) in enumerate(zip(A['polys'], B['polys'])):
    a, b = set(f), set(g); tot += len(a | b)
    if a != b:
        onlyA += len(a - b); onlyB += len(b - a)
        print('row %d: %d terms at h0=3, %d at h0=5; only at 3: %d, only at 5: %d' % (i, len(a), len(b), len(a - b), len(b - a)))
print('total monomials %d; only at h0=3: %d; only at h0=5: %d' % (tot, onlyA, onlyB))
