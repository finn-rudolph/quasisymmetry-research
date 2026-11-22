"""Referee of M65: the E_T(R) jet in CORE10, with a PARAMETRIC interval certificate (mpmath iv), independent of
M65's m65_core / s11_transport.

Parameters: P = the stored E_T parameters (runs/etcert_ET1_k22.json, 1200-bit rationals; h = 1 exact) with a box of
relative radius 2^-PR (PR < 500, so P contains the true E_T parameters: M65's Krawczyk box has relative radius 2^-500).
Start: the CORE10 point printed in runs/transport_ET1_k22.txt (25 digits).  Newton (mpmath) on the 5 x 5 stage-9 core at
the midpoint parameters; then Krawczyk with parameter intervals: K(X) = m - Y F(m, P) + (I - Y J_x(X, P))(X - m) inside
int X proves: for every p in P exactly one zero x(p) in X.  Then: the five informative stage-10 rows over X x P (natural
interval extension) and nr2 - q/2, ni2 + r/2 with q, r evaluated EXACTLY from M56's Q-model at the stored jet.
usage: ref_iv_transport.py ETCERT_JSON PR RX PREC   (run from the repository root of a scratch copy)
"""
import sys, os, gzip, json, hashlib, time, math
from fractions import Fraction
from mpmath import mp, iv, matrix
sys.path.insert(0, 'swarm/M56')
import m56_track as T
from flint import fmpq

SHA = '6760dd27f98399b3f26b4f9214f85a58dd462213735fbdfc1db3661bd7461063'
VARS = ('s1v', 's2v', 'nr2', 'nr3', 'ni2', 'h0', 'g0', 's0')
X0 = ('21.02560935479051059166977', '-27.39947948367457693124515', '-4.501868547023348643483022',
      '-11.74213728700686214494038', '-11.26677068063405552134391')       # runs/transport_ET1_k22.txt
path, PR, RX, PREC = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
t0 = time.time()
blob = open('rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz', 'rb').read()
assert hashlib.sha256(blob).hexdigest() == SHA
raw = json.loads(gzip.decompress(blob).decode())
idx = [raw['names'].index(v) for v in VARS]
polys = []
for P_ in raw['stage10']['polys']:
    d = {}
    for mon, c in P_:
        assert sum(mon) == sum(mon[i] for i in idx)
        e = tuple(mon[i] for i in idx)
        d[e] = d.get(e, 0) + int(Fraction(c))
    polys.append({e: c for e, c in d.items() if c})

dj = json.load(open(path))
z = [Fraction(x) for x in dj['z']]
hq, gq, sq = Fraction(1), z[54], z[55]
QM = T.QModel()
q2 = lambda c: fmpq(c.numerator, c.denominator)
vv = QM.vals([q2(x) for x in z[:28]], [q2(hq), q2(gq), q2(sq)])
qq, rr = QM.qpoly(*vv), QM.rpoly(*vv)
mp.prec = PREC
iv.prec = PREC
tomp = lambda x: mp.mpf(int(x.p)) / int(x.q)
qm, rm = tomp(qq), tomp(rr)


def ivq(fr):
    return iv.mpf(fr.numerator) / iv.mpf(fr.denominator)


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
# Newton at the midpoint parameters (mp)
par_mp = [mp.mpf(1), mp.mpf(gq.numerator) / gq.denominator, mp.mpf(sq.numerator) / sq.denominator]
x = [mp.mpf(a) for a in X0]
for it in range(40):
    pt = x + par_mp
    F = [ev(polys[j], pt) for j in range(5)]
    J = matrix([[ev(D[j][i], pt) for i in range(5)] for j in range(5)])
    dx = mp.lu_solve(J, matrix(F))
    x = [x[i] - dx[i] for i in range(5)]
    nd = max(abs(dx[i]) / (abs(x[i]) + 1) for i in range(5))
    if nd < mp.mpf(2) ** (-(PREC - 60)):
        break
print('Newton (mpmath, %d bits) at the stored E_T parameters: %d iterations, last relative step %s; %.1fs'
      % (PREC, it + 1, mp.nstr(nd, 3), time.time() - t0), flush=True)
# boxes
Pbox = [iv.mpf(1)]
for fr in (gq, sq):
    rad = abs(fr) / Fraction(2) ** PR
    Pbox.append(iv.mpf([ivq(fr - rad).a, ivq(fr + rad).b]))
m_iv = [iv.mpf(a) for a in x]                     # mp numbers are exact dyadics: point intervals
Xb = []
for a in x:
    r_ = abs(a) * mp.mpf(2) ** (-RX)
    Xb.append(iv.mpf([iv.mpf(a - r_).a, iv.mpf(a + r_).b]))
Fm = [ev(polys[j], m_iv + Pbox) for j in range(5)]
JX = [[ev(D[j][i], Xb + Pbox) for i in range(5)] for j in range(5)]
A = matrix(5, 5)
for a in range(5):
    for b in range(5):
        A[a, b] = JX[a][b].mid
Y = mp.inverse(A)
ok, marg = True, []
for a in range(5):
    acc = m_iv[a] - sum((iv.mpf(Y[a, k]) * Fm[k] for k in range(5)), iv.mpf(0))
    for b in range(5):
        e = iv.mpf(1 if a == b else 0) - sum((iv.mpf(Y[a, k]) * JX[k][b] for k in range(5)), iv.mpf(0))
        acc += e * (Xb[b] - m_iv[b])
    ok &= bool(acc.a > Xb[a].a) and bool(acc.b < Xb[a].b)
    rad = (mp.mpf(Xb[a].b) - mp.mpf(Xb[a].a)) / 2
    marg.append(float(max(abs(mp.mpf(acc.b) - x[a]), abs(x[a] - mp.mpf(acc.a))) / rad))
print('parametric Krawczyk (P: relative radius 2^-%d; X: 2^-%d): %s, max |K - m| / r = %.2e; %.1fs'
      % (PR, RX, 'PASS' if ok else 'FAIL', max(marg), time.time() - t0), flush=True)
print('x = (%s)' % ', '.join(mp.nstr(a, 25) for a in x))
print('nr2 - q/2 = %s,  ni2 + r/2 = %s  (q, r exact from the Q-model at the stored jet; relative: %s, %s)' % (
    mp.nstr(x[2] - qm / 2, 5), mp.nstr(x[4] + rm / 2, 5), mp.nstr(abs(x[2] - qm / 2) / abs(qm), 3),
    mp.nstr(abs(x[4] + rm / 2) / abs(rm), 3)))
for j in (8, 5, 9, 6, 17):
    val = ev(polys[j], Xb + Pbox)
    ab = ev({e: abs(c) for e, c in polys[j].items()}, [abs(a) for a in (Xb + Pbox)])
    sign = '+' if val.a > 0 else ('-' if val.b < 0 else '0?')
    print('   core[%d] over X x P: sign %s (certified iff not 0?), log10 |f| / f_abs = %.1f'
          % (j, sign, float(mp.log10(abs(mp.mpf(val.mid)) / mp.mpf(ab.mid)))))
print('total %.1fs' % (time.time() - t0))
