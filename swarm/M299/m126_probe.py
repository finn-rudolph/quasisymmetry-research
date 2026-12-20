"""M299. Probe M126's level-4 polynomials: variables, sizes, frame-rotation weights."""
import sys, time
sys.path.insert(0, 'swarm/M126/lane/code')
import level4
t = time.time()
d = level4.compute(3, verbose=False)
print("keys:", sorted(d.keys()), f"({time.time()-t:.1f} s)")
WT = {'K0': 1, 'Kb0': -1, 'g0': 1, 'gb0': -1, 'u0': -1, 'ub0': 1}
for k in ('C3', 'w11', 'e03', 'e12'):
    p = d[k]
    vs = sorted(p.vars())
    wts = set()
    for m, c in p.d.items():
        wt = 0
        for v, e in m:
            if v in WT:
                wt += WT[v] * e
            elif v.startswith('Qb'):
                wt -= 2 * e
            elif v.startswith('Q'):
                wt += 2 * e
        wts.add(wt)
    print(k, "terms", p.nterms(), "rotation weights of monomials:", sorted(wts))
    print("   vars:", vs)
