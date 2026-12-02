"""M134 check 3: the hand derivation of levels 1-2 (swarm/M134/line_formulas.md) against M35's engine, symbolically.

Hand results (gauge c_1 = 1 at the point; K = k - a P0):
  b_01 = (K - i (h + P0 + l0)) / 2,       psi_20 = (a b_10 - q) / 2,   b_10 = conj(b_01),
  s_u  = -b S_u(e_x, e_perp) = h + a'/2 + 2 q - K a + (1 - a^2) P0 / 2 + l0 / 2     ((E0_p) before the factor c).
The engine's s_u is plib.run_engine's extra['s_u'] (from the engine's u-series)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M35'))
from pline import *

B = make_base()
L = LineSystem(B, verbose=False)
for n in (1, 2):
    L.solve(n)
v = B.var
K, h, a, a1, q, P0, l0, Q = v('K0'), v('h0'), v('a0'), v('a1'), v('q0'), v('P0'), v('l0'), B.Qv
half = fq(Fraction(1, 2))
b01 = L.bx.get(0, 1)
ok = B.iszero(b01.re - K * half) and B.iszero(b01.im + (h + P0 + l0) * half)
print('b_01 = (K - i(h + P0 + l0))/2:', ok)
b10 = CP(B, b01.re, -b01.im)
ps20 = L.psi.get(2, 0)
want = (b10 * a - CP(B, q)).sc(Fraction(1, 2))
ok2 = (ps20 - want).iszero()
print('psi_20 = (a b_10 - q)/2:', ok2)
ux, uc, F = L.useries(2)
ucx = uc.trunc(0).dx().get(0, 0)
s_u = B.red(ux.get(1, 0).im - ucx.im * fq(Fraction(1, 2)))
want_s = h + a1 * half + 2 * q - K * a + (1 - a * a) * P0 * half + l0 * half
ok3 = B.iszero(s_u - want_s)
print('s_u = h + a\'/2 + 2q - K a + (1 - a^2) P0/2 + l0/2:', ok3)
# controls
okc = not B.iszero(s_u - want_s - q)
print('control (s_u + q must differ):', okc)
allok = ok and ok2 and ok3 and okc
print('LEVEL-2 HAND FORMULAS:', 'ALL OK' if allok else 'FAILED')
raise SystemExit(0 if allok else 3)
