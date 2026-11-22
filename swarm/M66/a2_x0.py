# Last updated 2026-11-22 00:57 by M66 (Claude Fable 5.2)
"""M66 a2: the two level-(n-1) fibre directions (third generation) at a general axis-type jet, all symbolic.

F(c) = g(Re(nu c z^m)) - s(Re(sigma c z^m)), m = n-1 = L-3, sigma = u11 + i s2, nu = (2h + s2) + i (2P - u11),
for c = 1 and c = i; completed by the level-(m+1) particular solution, a level-(m+1) stream compensation of the z-free
stage-(L-1) rows, and the level-(m+2) particular solution.  Asserts: the z-type stage-(L-1) rows vanish identically
(F is invisible at stage L-1), every linearised equation holds.  Prints the stage-L column on the z-type rows.
usage: swarm/sw run M66 swarm/M66/a2_x0.py [L]
"""
import sys
import time
from m66lib import *

t0 = time.time()
L = int(sys.argv[1]) if len(sys.argv) > 1 else 10
m = L - 3
E = Engine(m + 2)
P, h, u11, u12, u21 = E.j2
half = cst(Fraction(1, 2))
s2 = half * (u12 + u21)
sig = (u11, s2)                       # sigma = u11 + i s2
nu = (cst(2) * h + s2, cst(2) * P - u11)   # nu = (2h + s2) + i (2P - u11)
rem, imm = ReIm(m)


def re_c(cplx, c):
    """Re(cplx * c * zeta^m) for c = (cr, ci) rational constants, cplx = (a, b) polynomials"""
    a, b = cplx
    cr, ci = c
    pr = a * cst(cr) - b * cst(ci)
    pi_ = a * cst(ci) + b * cst(cr)
    return pr * rem - pi_ * imm


cols = {}
for nm, c in (('X1', (1, 0)), ('Xi', (0, 1))):
    el = add((ONE, gel(re_c(nu, c))), (-ONE, stream(re_c(sig, c))))
    assert is_kernel(el, m)
    # first generation (stage L-2): must vanish
    c1 = E.dPsi(el, m - 3)
    assert not c1, 'F not in ker T'
    d = E.respond(el, m, m + 1)
    c2 = E.dPsi(d, m - 2)             # stage L-1 column of (F + level-(m+1) response)
    zt = {mm: v for mm, v in c2.items() if mm[2] > 0}
    assert not zt, ('F visible at stage L-1 on z-type rows', list(zt)[:4])
    psi = solve_stream({mm: -v for mm, v in c2.items()}, m + 1)
    d = add((ONE, d), (ONE, stream(psi)))
    assert not E.dPsi(d, m - 2)
    # level m+2 response
    rhs = {k: -v for k, v in rows_at(Lin(E.bg, d[0], d[1]), m + 2).items()}
    pc, pu = E.LV[m + 2].solve(rhs)
    d = (d[0] + pc, [d[1][i] + pu[i] for i in range(3)])
    for lv in range(m, m + 3):
        assert not rows_at(Lin(E.bg, d[0], d[1]), lv)
    print('%s: completed through level %d (invisible at stage %d; stream compensation at level %d) (%.1fs)'
          % (nm, m + 2, L - 1, m + 1, time.time() - t0), flush=True)
    cols[nm] = E.dPsi(d, m - 1)
for nm, c in cols.items():
    zt = {mm: v for mm, v in c.items() if mm[2] > 0}
    maxc = max([mm[2] for mm in zt] + [0])
    print('%s: %d z-type entries, max z-exponent %d' % (nm, len(zt), maxc))
    for mm in sorted(zt, key=lambda q: (-q[2], -q[0])):
        used = set()
        for e in zt[mm].to_dict():
            for i in range(3, NV):
                if e[i]:
                    used.add(VARS[i])
        s_ = str(zt[mm])
        print('   %s [%d terms; vars %s]: %s' % (mm, len(zt[mm].to_dict()), ' '.join(sorted(used)),
                                               s_ if len(s_) < 300 else s_[:300] + ' ...'))
print('done (%.1fs)' % (time.time() - t0))
