# X143 brief, first test (brief writer, 12 Dec 2026). Run from the repository root: swarm/sw run X143 swarm/X143/brief/radius.py <args>
import sys, numpy as np
sys.path.insert(0, 'swarm/X143/brief')
import dls_lin as L
kap, D = 3, int(sys.argv[1])
A, units = L.degree0_constraints(kap)
u, s, vh = np.linalg.svd(A)
null = vh[4:].conj()
inp = [L.combine_units(units, v) for v in null]
F, p, Xs, checks, res, nt = L.response(kap, D, inp, [(2, 1), (2, -1), (4, 1)])
print('residuals', res)
def growth(tag):
    out = []
    for d in range(D + 1):
        m = max([np.max(np.abs(a)) for (t, k, dd), a in F.items() if t == tag and dd == d] + [0])
        out.append(m)
    return out
for tag, name in [(0, 'ref F'), (1, 'dir1'), (3, 'dir3'), (6, 'N=2+'), (8, 'N=4+')]:
    g = growth(tag)
    print(f"{name:6s}", " ".join(f"{x:.1e}" for x in g))
    rr = [g[d] ** (-1.0 / d) for d in range(4, D + 1) if g[d] > 0]
    print("       root-test radius g_d^(-1/d), d>=4:", " ".join(f"{x:.3f}" for x in rr))
pg = [max([np.max(np.abs(a)) for (t, k, dd), a in p.items() if t == 0 and dd == d] + [0]) for d in range(D + 1)]
print('ref p ', " ".join(f"{x:.1e}" for x in pg))
