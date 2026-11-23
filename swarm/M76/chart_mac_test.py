# Last updated 2026-11-23 08:51 by M76 (Claude Opus 5.5)
"""Part B, mod p: on X41's chart (M75's scaled N over Q[r, z, A2], 51 x 29, stage <= 11; swarm/M75/mac.py), keep ONE
parameter (r or z) and linearise the other two variables by Macaulay rows x^j A2^k row_i (j <= Kx, k <= KA). At a
random value of the parameter mod p: is every e_(0,0,U_m) in the row space?  usage: chart_mac_test.py r|z Kxmax KAmax"""
import sys, random, time
sys.path.insert(0, 'swarm/M75')
import mac
from flint import nmod_mat
P = 65521
par = sys.argv[1]; KX = int(sys.argv[2]); KA = int(sys.argv[3])
c3, order, N = mac.build(11)
kidx = {k: i for i, k in enumerate(order)}
ip = 0 if par == 'r' else 1; ix = 1 - ip
rnd = random.Random(3); p0 = rnd.randrange(2, P)
def red(c): c = c if hasattr(c, 'p') else c; return (int(c.p) % P) * pow(int(c.q) % P, -1, P) % P
base = []
dx = dA = 0
for st, lab, row in N:
    out = {}
    for k, f in row.items():
        for m, c in f.to_dict().items():
            m = tuple(int(x) for x in m)
            v = red(c) * pow(p0, m[ip], P) % P
            key = (m[ix], m[2], kidx[k])
            out[key] = (out.get(key, 0) + v) % P
            dx = max(dx, m[ix]); dA = max(dA, m[2])
    base.append({k: v for k, v in out.items() if v})
uks = [kidx[k] for k in order if not any(k[0])]
print('chart, parameter %s = %d mod %d: %d rows, %d columns, degree in the other variable %d, in A2 %d' % (par, p0, P, len(base), len(order), dx, dA), flush=True)
for kx in range(KX + 1):
    for ka in range(KA + 1):
        t1 = time.time()
        nx, na = kx + dx + 1, ka + dA + 1
        def col(ex, ea, c): return (ex * na + ea) * len(order) + c
        rows = []
        for j in range(kx + 1):
            for k in range(ka + 1):
                for b in base: rows.append({col(ex + j, ea + k, c): v for (ex, ea, c), v in b.items()})
        nc = nx * na * len(order)
        M = nmod_mat(len(rows) + 1, nc, P)
        for i, r in enumerate(rows):
            for c, v in r.items(): M[i, c] = v
        rk = M.rank(); ok = []
        for u in uks:
            M[len(rows), col(0, 0, u)] = 1; ok.append(M.rank() == rk); M[len(rows), col(0, 0, u)] = 0
        print('  K_%s=%d K_A2=%d: %d x %d, rank %d, e_U in row space %s (%.1fs)' % ('z' if par == 'r' else 'r', kx, ka, len(rows), nc, rk, ok, time.time() - t1), flush=True)
        if all(ok): break
