# Last updated 2026-11-19 05:48 by M47 (Claude Opus 5.5)
"""The engine of qslib.engines.pcross (M35) with the parameters in the coordinates (hh, g0, c0, p0):

    hh = h0 + (p0 + l0)/2,   c0 = p0 + l0,   so   h0 = hh - c0/2,   l0 = c0 - p0.

Only the parameter set-up differs from pcross.crossing (copied below, unchanged otherwise): the symbolic variables are
hh, g0, c0, p0 (any subset; the others are numbers), and h0, l0 enter as the linear expressions above; optional
s0 (number or 'sym'; default 0) for part (i).  The structural
guards of (AX_p) (g0, hh, 16 hh + g0, 32 hh + g0) then involve hh, g0 only.
A run in these coordinates equals a run of pcross.crossing at the corresponding (h0, g0, p0, l0) (the conditions are
polynomials in the parameters; checked in pgen.py --selftest)."""
from fractions import Fraction

from qslib.engines.pcross import SerBase, XS
from qslib.engines.pline import LineSystem

CPARS = ("hh", "g0", "c0", "p0")
# optional fifth parameter s0 (part (i)): the strain at the crossing; default 0 (parts (ii))


def crossing2(L, par, p=65521, nmax=None, n2zero=False, extra_zero=(), verbose=False):
    """par: dict hh, g0, c0, p0 (Fractions or 'sym').  Returns (SB, LineSystem, info) as pcross.crossing."""
    T = L
    sym = [k for k in CPARS + ('s0',) if par.get(k) == 'sym']
    names = list(sym) + ['a%d' % n for n in range(2, T + 1)] + ['s%d' % n for n in range(1, T)]
    names += ['nr%d' % n for n in range(2, T + 1)] + ['ni%d' % n for n in range(2, T + 1)]
    NPR = T // 2 + 5
    names += ['p%d' % n for n in range(1, NPR + 1)] + ['l%d' % n for n in range(1, NPR + 1)]
    SB = SerBase(names, p=p, prec=T)
    g = SB.gen
    z, o = SB.z, SB.o
    N = lambda x: x if not isinstance(x, (int, Fraction)) else SB.num(x)
    dead = set(extra_zero)
    if n2zero:
        dead |= {'nr2', 'ni2'}

    def U(n):
        return z if n in dead else g[n]

    def P_(k):
        return g[k] if k in sym else SB.num(Fraction(par[k]))
    HH, g0, C0, p0 = [P_(k) for k in CPARS]
    half_ = SB.scal(Fraction(1, 2))
    h0 = HH - C0 * half_
    l0 = C0 - p0
    s0 = g['s0'] if 's0' in sym else (SB.num(Fraction(par['s0'])) if par.get('s0') not in (None, 0) else z)
    hh = h0 + (p0 + l0) * half_
    a1 = g0 * half_ - hh * 2 + s0 * 2
    pim = -a1 - h0
    a = SB.ser([z, a1] + [U('a%d' % n) for n in range(2, T + 1)], T + 1)
    sg = SB.ser([s0] + [U('s%d' % n) for n in range(1, T)], T)
    mr = SB.ser([o, N(-1)] + [U('nr%d' % n) for n in range(2, T + 1)], T + 1)
    mi = SB.ser([z, pim] + [U('ni%d' % n) for n in range(2, T + 1)], T + 1)
    one = SB.ser([o], T + 1)
    dpsi = -a.integ()

    def prof(letter, c0, k):
        co = [c0] + [U('%s%d' % (letter, n)) for n in range(1, NPR + 1)]
        out = SB.ser([co[k]], T + 1)
        pw = one
        f = 1
        for n in range(1, T // 2 + 2):
            pw = pw * dpsi
            f *= n
            if k + n < len(co):
                out = out + pw * XS(SB, [co[k + n] * SB.scal(Fraction(1, f))], T + 1)
        return out
    KP = 6
    lser = [prof('l', l0, k) for k in range(KP)]
    Q = SB.inv(one + a * a)
    da = a.der()
    mm = SB.inv(mr * mr + mi * mi)
    dmr, dmi = mr.der(), mi.der()
    pir = (dmr * mr + dmi * mi) * mm
    pii = (dmi * mr - dmr * mi) * mm
    k = -(a * lser[0]) + a * da * Q - pir
    h = -(da * Q) - pii
    cc2 = SB.exp((a * lser[0]).integ() * (-2))
    ib2 = (mr * mr + mi * mi) * Q * SB.inv(cc2)
    Pser = [prof('p', p0, kk) * ib2 for kk in range(KP)]
    K = k - a * Pser[0]
    half = Fraction(1, 2)
    q = (sg - h - da * half + K * a - (one - a * a) * (Pser[0] + lser[0]) * half) * half
    SB.K0, SB.k0, SB.h0, SB.a0, SB.Qv = K, k, h, a, Q
    SB.KI = SB.inv(K)
    SB.psi0 = dpsi
    SB._vars = {'q0': q}
    SB.Pk = lambda j: Pser[j]
    SB.lk = lambda j: lser[j]
    LS = LineSystem(SB, verbose=verbose, verify=False)
    nmax = nmax or (L - 1 if (L - 1) % 2 == 0 else L - 2)
    for n in range(1, nmax + 1):
        LS.solve(n)
    return SB, LS, dict(a1=a1, pim=pim, hh=hh, names=names)
