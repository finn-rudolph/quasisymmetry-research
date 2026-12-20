"""Are X151's scratch rows (C430, C420, Q40) the same polynomials as pole7.build(True)'s N, A, B (X158's N, A, B)?"""
import sys
sys.path.insert(0, "swarm/X151")
from spin_series import *
import pole7
r, F = load(3)
a, G = pole7.build(True)
print(r.names == a.names)
for s, t in [('C43', 'N'), ('C42', 'A'), ('Q4', 'B'), ('Q', 'Q'), ('C', 'C'), ('M', 'M')]:
    f, h = F[s], G[t]
    try:
        same = (str(f) == str(h))
    except Exception as e:
        same = repr(e)
    print(s, t, len(f), len(h), 'identical' if same is True else same)
