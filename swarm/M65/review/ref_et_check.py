"""Referee of M65: re-derivation of the E_T(R) point at the stored 1200-bit rational point (runs/etcert_ET1_k22.json),
without M65's system 'ET' and without M56's choice of columns I / rows J.

1. Exact (fmpq) evaluation, from M56's Q-model (QModel, rebuilt from git), of the 28 even conditions F, the full odd
   matrix [C | c_P | c_u] (28 x 30 + 2), q = 2 u2_200, r = 2 u1_200 at (y; 1, g, s) (free coordinates 0).
2. Singular values (mpmath, 1400 bits) of C, [C | c_P | c_u], [C | v_P c_P + v_u c_u] and the control
   [C | v_u c_P + v_P c_u]:  v in Pi(y) iff rank [C | v_P c_P + v_u c_u] = rank C (M40 Sec. 3);  Pi a line iff
   rank [C | c_P | c_u] = rank C + 1.
3. The Jacobian of M65's system 'ET' (m65_et.Model.sys_ET, the code with the dq/dg, dq/ds fix) against central finite
   differences of its residual at 3600 bits (the bug class that made Newton linear in the lane's first run).
usage: ref_et_check.py ETCERT_JSON   (run from the repository root of a scratch copy)
"""
import sys, os, json, time, math
from fractions import Fraction
sys.path.insert(0, 'swarm/M56'); sys.path.insert(0, 'swarm/M65')
import flint
from flint import fmpq, arb
from mpmath import mp, matrix, svd_r
import m56_track as T

t0 = time.time()
d = json.load(open(sys.argv[1]))
z = [Fraction(x) for x in d['z']]
y, w, g, s = z[:28], z[28:54], z[54], z[55]
h = Fraction(1)
QM = T.QModel()
q2 = lambda c: fmpq(c.numerator, c.denominator)
v = QM.vals([q2(x) for x in y], [q2(h), q2(g), q2(s)])
assert all(v[QM.names.index(n)] == 0 for n in T.FREE)
Fv = QM.evalF(v)


def lg(x):
    return -1e9 if x == 0 else (abs(int(x.p)).bit_length() - int(x.q).bit_length()) * math.log10(2)


print('point: (h, g, s) = (1, %.15f, %.15f), g v = %.6f; Q-model rebuilt; %.1fs' % (
    float(g), float(s), float(g * (g - 4 * h + 4 * s)), time.time() - t0))
print('1. exact F at the stored point: log10 max |F_i| = %.0f (max |y| = %.3e)' % (max(lg(f) for f in Fv), max(abs(float(x)) for x in y)))
M = QM.evalM(v)
q = QM.qpoly(*v)
r = QM.rpoly(*v)
vP, vu = q + 4 * q2(h) * q2(s), -q + (q2(g) - 4 * q2(h)) * q2(s)
mp.prec = 1400
tomp = lambda x: mp.mpf(int(x.p)) / int(x.q)
print('   q = %s, r = %s, v = (%s, %s)' % tuple(mp.nstr(tomp(a), 22) for a in (q, r, vP, vu)))
Mm = [[tomp(M[i][j]) for j in range(32)] for i in range(28)]
vPm, vum = tomp(vP), tomp(vu)


def sv(cols):
    A = matrix(28, len(cols))
    for i in range(28):
        for k, c in enumerate(cols):
            A[i, k] = c(i)
    S = svd_r(A, compute_uv=False)
    S = sorted([S[k] for k in range(min(A.rows, A.cols))], reverse=True)
    return S


def show(name, S):
    l = [float(mp.log10(x / S[0])) if x > 0 else -1e9 for x in S]
    print('   %-34s %d singular values; log10 (sigma_k / sigma_1), smallest four: %s' % (
        name, len(S), ', '.join('%.0f' % x for x in l[-4:])))


C = [lambda i, j=j: Mm[i][j] for j in range(30)]
show('C (28 x 30)', sv(C))
show('[C | c_P | c_u]', sv(C + [lambda i: Mm[i][30], lambda i: Mm[i][31]]))
show('[C | v_P c_P + v_u c_u]', sv(C + [lambda i: vPm * Mm[i][30] + vum * Mm[i][31]]))
show('control [C | v_u c_P + v_P c_u]', sv(C + [lambda i: vum * Mm[i][30] + vPm * Mm[i][31]]))
print('   %.1fs' % (time.time() - t0), flush=True)

# 3. Jacobian of 'ET' against finite differences
import m65_et as E
Mo = E.Model()
flint.ctx.prec = 3600
harb = arb(1)
zq = [q2(x) for x in z]
R0, J0, _ = Mo.sys_ET([arb(x) for x in zq], harb)
worst = -1e9
dl = fmpq(1, 2 ** 1000)
for k in range(56):
    hk = abs(zq[k]) * dl
    zp = list(zq); zp[k] = zq[k] + hk
    zm = list(zq); zm[k] = zq[k] - hk
    Rp, _, _ = Mo.sys_ET([arb(x) for x in zp], harb)
    Rm, _, _ = Mo.sys_ET([arb(x) for x in zm], harb)
    for i in range(56):
        fd = (Rp[i] - Rm[i]) / (2 * arb(hk))
        den = abs(J0[i][k]) + abs(fd)
        if den.mid() != 0:
            rel = abs(fd - J0[i][k]) / den
            m_, e_ = rel.mid().man_exp()
            if int(m_) != 0:
                worst = max(worst, math.log10(abs(int(m_))) + int(e_) * math.log10(2))
print('3. Jacobian of sys_ET vs central differences (step 2^-1000 relative, 3600 bits), all 56 x 56 entries: '
      'log10 max relative deviation = %.0f;  %.1fs' % (worst, time.time() - t0))
