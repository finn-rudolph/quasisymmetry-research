# Last updated 2026-11-23 08:52 by M76 (Claude Opus 5.5)
"""Mod-p test: at a random tau0 in F_p, which Macaulay degree K (rows A2^k * row, k <= K) puts every e_(A2^0, u_m)
into the row space of A_K(tau0)?  usage: mac_test.py line [Kmax=12] [seed=1]"""
import sys, random, time
sys.path.insert(0, 'swarm/M76')
import m76lib
def LOAD(line, lmax=11):
    if line.startswith('raw:'): return m76lib.load_raw(line[4:], lmax)
    if line.startswith('chart:'): return m76lib.load_chart_line(line[6:])
    if line.startswith('curve:'): return m76lib.load_chart_curve(line[6:].split(','))
    if line.startswith('chartalg:'): return m76lib.load_chart_line_alg(line[9:].split(','))
    if line.startswith('curvequad:'):
        a, b, c = line[10:].split('/'); return m76lib.load_chart_curve_quad(a.split(','), b.split(','), c.split(','))
    if line.startswith('curverat:'):
        P, Q = line[9:].split('/'); return m76lib.load_chart_curve_rat(P.split(','), Q.split(','))
    return m76lib.load_line(line, lmax)
from flint import nmod_mat
P = 65521
line = sys.argv[1]; KMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 12; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
d, ucols, N = LOAD(line)
hk, uk = m76lib.columns(N)
keys = hk + uk; kidx = {k: i for i, k in enumerate(keys)}
dA = m76lib.a2deg(N)
print('line %s: %d rows, %d hi cols, u=%s, A2-degree %d, tau-degree %d' % (line, len(N), len(hk), ucols, dA, m76lib.tdeg(N)), flush=True)
rnd = random.Random(seed)
t0 = rnd.randrange(2, P)
def red(c): return (c.numerator % P) * pow(c.denominator % P, -1, P) % P
# rows at tau0 as {(e, col): val}
R0 = []
for r in N:
    out = {}
    for k, f in r.items():
        for (i, j), c in f.items():
            v = red(c) * pow(t0, i, P) % P
            out[(j, kidx[k])] = (out.get((j, kidx[k]), 0) + v) % P
    R0.append({k: v for k, v in out.items() if v})
for K in range(0, KMAX + 1):
    t1 = time.time()
    ne = K + dA + 1; nc = ne * len(keys)
    rows = []
    for k in range(K + 1):
        for r in R0:
            rows.append({(e + k) * len(keys) + c: v for (e, c), v in r.items()})
    M = nmod_mat(len(rows), nc, P)
    for i, r in enumerate(rows):
        for c, v in r.items(): M[i, c] = v
    rk = M.rank()
    ok = []
    for u in uk:
        c = kidx[u]
        M2 = nmod_mat(len(rows) + 1, nc, P)
        for i, r in enumerate(rows):
            for cc, v in r.items(): M2[i, cc] = v
        M2[len(rows), c] = 1
        ok.append(M2.rank() == rk)
    print('K=%d: %d x %d, rank %d, e_u in row space: %s (%.1fs)' % (K, len(rows), nc, rk, ok, time.time() - t1), flush=True)
    if all(ok): break
