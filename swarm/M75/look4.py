import sys
sys.path.insert(0, 'swarm/M75')
import m75lib
Lmax = int(sys.argv[1])
ctx, rows = m75lib.scaled_matrix(Lmax)
S = m75lib.SNAMES
from collections import Counter
for st, lab, ents in rows:
    mons = Counter()
    for j, e in enumerate(ents):
        for m in e.to_dict():
            mons[tuple(int(x) for x in m[3:8])] += 1          # exponents of A3..A7
    print(st, lab, 'A3..A7 monomials:', sorted(mons))
