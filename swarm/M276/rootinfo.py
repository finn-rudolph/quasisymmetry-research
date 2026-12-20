"""M276. Numerical helper for circleall.py and circleall2.py (mpmath, 60 digits).  Not exact.

positive_roots(f):  the positive real zeros of an fmpz_poly.
common_root(polys, n0):  polys are dictionaries {(a, b): c} for sum c n^a y^b.  At n = n0 the zeros y of the first
polynomial are computed, and for each the size of the others relative to the sum of the absolute values of their
terms.  Returns the list of (y, worst relative size), best first.
"""
import mpmath as mp

mp.mp.dps = 60


def positive_roots(f):
    co = [mp.mpf(int(f[i])) for i in range(f.degree(), -1, -1)]
    rts = mp.polyroots(co, maxsteps=2000, extraprec=4000)
    out = [r.real for r in rts if abs(r.imag) < mp.mpf(10)**(-30) and r.real > 0]
    return sorted(out)


def at_n(poly, n0):
    """coefficients in y, highest first"""
    d = max(b for (_, b) in poly)
    co = [mp.mpf(0)]*(d + 1)
    ab = [mp.mpf(0)]*(d + 1)
    for (a, b), c in poly.items():
        t = mp.mpf(int(c))*n0**a
        co[d - b] += t
        ab[d - b] += abs(t)
    return co, ab


def common_root(polys, n0):
    c0, _ = at_n(polys[0], n0)
    while c0 and c0[0] == 0:
        c0 = c0[1:]
    rts = mp.polyroots(c0, maxsteps=2000, extraprec=4000)
    out = []
    for y in rts:
        worst = mp.mpf(0)
        for p in polys[1:]:
            co, ab = at_n(p, n0)
            val = abs(mp.polyval(co, y))
            size = mp.polyval(ab, abs(y))
            worst = max(worst, val/size)
        out.append((y, worst))
    return sorted(out, key=lambda t: t[1])
