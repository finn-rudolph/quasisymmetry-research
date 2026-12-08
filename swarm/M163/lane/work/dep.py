from base import *
# which constants occur in which row, and degrees
for name in ROWS:
    f = L.jet[name]
    names = ALL + JETS
    occ = {}
    for ex in f:
        for i, n in enumerate(names):
            if ex[i]:
                occ[n] = max(occ.get(n, 0), abs(ex[i]))
    print(name, len(f), {n: occ[n] for n in CONST + JETS if n in occ})
