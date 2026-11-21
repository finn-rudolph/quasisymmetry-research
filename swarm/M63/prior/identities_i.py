"""M63 prior test: exact identities over Z among CORE10's polynomials ((AX)(i); core[0..4] = stage-9 core).
Checks (True = exact identity of polynomials in Z[h0, g0, s0, s1v, s2v, nr2, nr3, ni2]):
  M51/its referee: core[14] = (2h0 - g0) core[2];  core[0] - core[13] = -4 s0 (2nr2 - h0^2 + h0 g0 + 4h0 s0) core[2];
                   core[18] = core[4] + 16 h0^2 g0 s0 core[3];
  new here:        core[10] = (h0^2 - h0 g0 - 4h0 s0 - 2nr2) core[1];
                   core[12] - core[5] and core[15] - core[6]: search for a form a*core[i] + b*core[j] with a, b
                   (monomial) x (the 4-term factor) found by factoring.
usage: swarm/sw run M63 swarm/M63/prior/identities_i.py
Last updated 2026-11-21 by the brief writer of M63 (Claude Opus 5.5)"""
import sys
sys.path.insert(0, 'swarm/M46')
import m46lib
from flint import fmpz_mpoly_ctx
core = m46lib.load_core('stage10')
C = fmpz_mpoly_ctx.get(m46lib.PARS + m46lib.X, 'degrevlex')
h0, g0, s0, s1v, s2v, nr2, nr3, ni2 = C.gens()
F = [C.from_dict({tuple(a) + tuple(e): c for e, v in q.items() for a, c in v.items()}) for q in core]
Lq = 2 * nr2 - h0 ** 2 + h0 * g0 + 4 * h0 * s0
print('core[14] = (2h0 - g0) core[2]:', F[14] - (2 * h0 - g0) * F[2] == 0)
print('core[0] - core[13] = -4 s0 Lq core[2]:', F[0] - F[13] + 4 * s0 * Lq * F[2] == 0)
print('core[18] = core[4] + 16 h0^2 g0 s0 core[3]:', F[18] - F[4] - 16 * h0 ** 2 * g0 * s0 * F[3] == 0)
print('core[10] = -Lq core[1]:', F[10] + Lq * F[1] == 0)
# core[12] - core[5] = 4 h0 g0 BIG, BIG + core[1] = c * h0 s0 * (5-term) * (1829-term)
D = F[12] - F[5]
q, r = divmod(D, 4 * h0 * g0)
assert r == 0
R = q + F[1]
c0, fl = R.factor()
print('core[12] - core[5] = 4 h0 g0 (-core[1] + R), R =', c0, [(str(g) if len(g) < 8 else '<%d terms>' % len(g), m) for g, m in fl])
for k in (0, 13):
    for g, m in fl:
        if len(g) == 1829:
            print('   R has core[%d] as factor: %s' % (k, g - F[k] == 0 or g + F[k] == 0))
D = F[15] - F[6]
q, r = divmod(D, -16 * s0 * h0 ** 2)
assert r == 0
R = q - F[4]
c0, fl = R.factor()
print('core[15] - core[6] = -16 h0^2 s0 (core[4] + R), R =', c0, [(str(g) if len(g) < 8 else '<%d terms>' % len(g), m) for g, m in fl])
for g, m in fl:
    if len(g) == 6698:
        print('   R has core[1] as factor:', g - F[1] == 0 or g + F[1] == 0)
