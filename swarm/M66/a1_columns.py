# Last updated 2026-11-22 01:35 by M66 (Claude Fable 5.2)
"""M66 a1: second-generation columns of the level-n named directions at a GENERAL axis-type jet (all symbolic).

For n = L-2 (default L = 10, n = 8): the seven elements of ker T_(n+1) on the level-n symbol kernel,
    G1 = g(Re z^n), G2 = g(Im z^n), SH1 = s(Re z^n), SH2 = s(Im z^n), SB = s(x^n),
    K1 = kk(Re z^(n-1)) + s(psi_1), K2 = kk(Im z^(n-1)) + s(psi_2)   (psi_i: stream compensation of T_(n+1)),
completed through level n+1, and their columns D Phi_(n-2) on the z-type rows, printed and compared with the complex
formulas (sigma = u11 + i s2, s2 = (u12 + u21)/2, mu = (u11 - P) + i (h + s2), W0/2 = ...).
usage: swarm/sw run M66 swarm/M66/a1_columns.py [L]
"""
import sys
import time
from fractions import Fraction as Fr
from m66lib import *

t0 = time.time()
L = int(sys.argv[1]) if len(sys.argv) > 1 else 10
n = L - 2
E = Engine(n + 1)
P, h, u11, u12, u21 = E.j2
ren, imn = ReIm(n)
rek, imk = ReIm(n - 1)


def first_gen(el):
    """T_(n+1) of a level-n kernel element: the stage-(n+1) column (degree n-3), z-free part and z-type part"""
    col = E.dPsi(el, n - 3)
    zt = {m: c for m, c in col.items() if m[2] > 0}
    zf = {m: c for m, c in col.items() if m[2] == 0}
    return zf, zt


dirs = {}
for nm, el in (('G1', gel(ren)), ('G2', gel(imn)), ('SH1', stream(ren)), ('SH2', stream(imn)), ('SB', stream(x ** n))):
    zf, zt = first_gen(el)
    assert not zf and not zt, (nm, 'not in ker T')
    dirs[nm] = E.respond(el, n, n + 1)
for nm, k in (('K1', rek), ('K2', imk)):
    zf, zt = first_gen(kkel(k))
    assert not zt
    psi = solve_stream({m: -c for m, c in zf.items()}, n)
    el = add((ONE, kkel(k)), (ONE, stream(psi)))
    zf, zt = first_gen(el)
    assert not zf and not zt
    dirs[nm] = E.respond(el, n, n + 1)
    print('%s: stream compensation psi = %s' % (nm, psi))
print('level-%d directions completed through level %d (%.1fs)' % (n, n + 1, time.time() - t0), flush=True)

cols = {nm: E.dPsi(d, n - 2) for nm, d in dirs.items()}
for nm, c in cols.items():
    zt = {m: v for m, v in c.items() if m[2] > 0}
    maxc = max([m[2] for m in zt] + [0])
    used = set()
    for v in zt.values():
        for e in v.to_dict():
            for i in range(3, NV):
                if e[i]:
                    used.add(VARS[i])
    print('%s: %d z-type entries, max z-exponent %d, variables: %s' % (nm, len(zt), maxc, sorted(used)))
    for m in sorted(zt, key=lambda m: (-m[2], -m[0])):
        s_ = str(zt[m])
        print('   %s: %s' % (m, s_ if len(s_) < 400 else s_[:400] + ' ...[%d terms]' % len(zt[m].to_dict())))
print('done (%.1fs)' % (time.time() - t0))
