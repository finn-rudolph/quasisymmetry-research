import json
from collections import defaultdict
d = json.load(open('swarm/X64/lane/r4_exact.json'))
PARAM = ('hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG')
for k, terms in d.items():
    deg = defaultdict(int); allv = defaultdict(int); pm = set()
    for n, den, mons in terms:
        pp = []
        for v, e in mons:
            allv[v] = max(allv[v], e)
            if v in PARAM:
                deg[v] = max(deg[v], e); pp.append((v, e))
        pm.add(tuple(sorted(pp)))
    print(k, len(terms), 'maxdeg', dict(allv))
    print('   param monomials:', sorted(pm))
