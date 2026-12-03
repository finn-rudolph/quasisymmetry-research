"""M136: the dilation weights and the degrees of the level-5 system in other charts of the dilation.
Weights (inverse length; from the field: K' = g - 2 Kb Q, g' = hF K - 2 gb Q, Q'' = Q2, J' = ImQQ3):
k 1, gam 2, bet 1, rho 2, hF 2, hFF 2, omF 0, lFF 0, lGG -2. Each polynomial of the k = 1 chart is homogenised with
k (k^(Wmax - W) per monomial) and then put in the chart bet = 1 or gam = 1 (or k = 1)."""
import pickle, sys
dd = pickle.load(open(sys.argv[1], 'rb'))
names = list(dd['names'])
W = {'k': 1, 'gam': 2, 'bet': 1, 'rho': 2, 'hF': 2, 'hFF': 2, 'omF': 0, 'lFF': 0, 'lGG': -2}
wt = [W[n] for n in names]
allp = [('N%d' % k, f) for k, f in sorted(dd['N'].items())] + [('W%d' % k, f) for k, f in sorted(dd['W'].items())] + \
       [('KC%d' % (i + 1), f) for i, f in enumerate(dd['KC'])]


def homog(f):
    ws = {e: sum(a * b for a, b in zip(e, wt)) for e in f}
    Wm = max(ws.values())
    return {(Wm - ws[e],) + e: c for e, c in f.items()}, Wm - min(ws.values())


hn = ['k'] + names
for nm, f in allp:
    H, spread = homog(f)
    line = '%-5s weight spread %2d |' % (nm, spread)
    for chart in ('k', 'bet', 'gam'):
        j = hn.index(chart)
        G = {}
        for e in H:
            ee = e[:j] + e[j + 1:]
            G[ee] = 1
        # strip monomial content
        nvv = len(hn) - 1
        m0 = [min(e[i] for e in G) for i in range(nvv)]
        degs = [max(e[i] - m0[i] for e in G) for i in range(nvv)]
        td = max(sum(e[i] - m0[i] for i in range(nvv)) for e in G)
        vn = [v for v in hn if v != chart]
        line += ' %s=1: tdeg %2d, terms %5d, %s |' % (chart, td, len(G), ','.join('%s%d' % (v[:3], d) for v, d in zip(vn, degs)))
    print(line)
