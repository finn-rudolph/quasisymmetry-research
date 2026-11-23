"""M81: second implementation of item 1's CORE10 steps (parametric Krawczyk and the five rows' signs), in mpmath iv:
the code of the referee of M65 (swarm/M65/review/ref_iv_transport.py; polynomial evaluation, Newton, Krawczyk and row
enclosures copied unchanged in substance), driven by M81's records instead of M65's stored jet.  Independent of M81's
c10.py (arb) except for the start point (M81's 25-digit CORE10 point) and the parameter midpoints (40 digits).
P = (1, g, s) with g, s = M81's 40-digit midpoints +- 2^-PR relative (PR = 119 contains the E_T box of radius 2^-120
around the exact midpoint); X = Newton point +- 2^-RX relative.
usage: xcheck_iv.py POINTS.jsonl PR RX PREC INDEX [INDEX ...]   (RX = 0: try X radii 2^-95, -80, -65, -50 until PASS)"""
import sys, os, gzip, json, hashlib, time
from fractions import Fraction
from mpmath import mp, iv, matrix

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHA = '6760dd27f98399b3f26b4f9214f85a58dd462213735fbdfc1db3661bd7461063'
VARS = ('s1v', 's2v', 'nr2', 'nr3', 'ni2', 'h0', 'g0', 's0')
pp, PR, RX, PREC = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
want = [int(v) for v in sys.argv[5:]]
blob = open(os.path.join(ROOT, 'rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz'), 'rb').read()
assert hashlib.sha256(blob).hexdigest() == SHA
raw = json.loads(gzip.decompress(blob).decode())
idx = [raw['names'].index(v) for v in VARS]
polys = []
for P_ in raw['stage10']['polys']:
    d = {}
    for mon, c in P_:
        e = tuple(mon[i] for i in idx)
        d[e] = d.get(e, 0) + int(Fraction(c))
    polys.append({e: c for e, c in d.items() if c})
mp.prec = PREC
iv.prec = PREC


def ev(p, pt):
    md = [max(e[i] for e in p) if p else 0 for i in range(8)]
    pw = []
    for i in range(8):
        t = [pt[i] ** 0]
        for _ in range(md[i]):
            t.append(t[-1] * pt[i])
        pw.append(t)
    s = pt[0] * 0
    for e, c in p.items():
        t = c
        for i in range(8):
            if e[i]:
                t = t * pw[i][e[i]]
        s += t
    return s


def deriv(p, j):
    out = {}
    for e, c in p.items():
        if e[j]:
            f = list(e); f[j] -= 1
            out[tuple(f)] = c * e[j]
    return out


D = [[deriv(polys[j], i) for i in range(5)] for j in range(5)]
recs = {}
for l in open(pp):
    r = json.loads(l)
    if r['index'] in want:
        recs[r['index']] = r
for k in want:
    t0 = time.time()
    r = recs[k]
    g, s = mp.mpf(r['g40']), mp.mpf(r['s40'])
    par_mp = [mp.mpf(1), g, s]
    x = [mp.mpf(a) for a in r['x25']]
    for it in range(40):
        pt = x + par_mp
        F = [ev(polys[j], pt) for j in range(5)]
        J = matrix([[ev(D[j][i], pt) for i in range(5)] for j in range(5)])
        dx = mp.lu_solve(J, matrix(F))
        x = [x[i] - dx[i] for i in range(5)]
        nd = max(abs(dx[i]) / (abs(x[i]) + 1) for i in range(5))
        if nd < mp.mpf(2) ** (-(PREC - 60)):
            break
    Pbox = [iv.mpf(1)]
    for v in (g, s):
        rad = abs(v) * mp.mpf(2) ** (-PR)
        Pbox.append(iv.mpf([v - rad, v + rad]))
    m_iv = [iv.mpf(a) for a in x]
    Fm = [ev(polys[j], m_iv + Pbox) for j in range(5)]
    for RXk in ([RX] if RX > 0 else [95, 80, 65, 50]):
        Xb = []
        for a in x:
            r_ = abs(a) * mp.mpf(2) ** (-RXk)
            Xb.append(iv.mpf([a - r_, a + r_]))
        JX = [[ev(D[j][i], Xb + Pbox) for i in range(5)] for j in range(5)]
        A = matrix(5, 5)
        for a in range(5):
            for b in range(5):
                A[a, b] = JX[a][b].mid
        Y = mp.inverse(A)
        ok = True
        for a in range(5):
            acc = m_iv[a] - sum((iv.mpf(Y[a, kk]) * Fm[kk] for kk in range(5)), iv.mpf(0))
            for b in range(5):
                e = iv.mpf(1 if a == b else 0) - sum((iv.mpf(Y[a, kk]) * JX[kk][b] for kk in range(5)), iv.mpf(0))
                acc += e * (Xb[b] - m_iv[b])
            ok &= bool(acc.a > Xb[a].a) and bool(acc.b < Xb[a].b)
        if ok:
            break
    signs = ''
    for j in (8, 5, 9, 6, 17):
        val = ev(polys[j], Xb + Pbox)
        signs += '+' if val.a > 0 else ('-' if val.b < 0 else '0')
    print('index %6d: mpmath iv %d bits, P 2^-%d, X 2^-%d: Krawczyk %s; signs %s (arb run: %s) %s; |x - x25| rel %.1e; %.0f s' % (
        k, PREC, PR, RXk, 'PASS' if ok else 'FAIL', signs, r['signs'], 'AGREE' if signs == r['signs'] else 'DIFFER',
        float(max(abs(x[i] - mp.mpf(r['x25'][i])) / abs(x[i]) for i in range(5))), time.time() - t0), flush=True)
