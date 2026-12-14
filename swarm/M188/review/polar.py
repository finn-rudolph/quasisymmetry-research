"""Independent polar Fourier derivative of M188's reduced problem at k=C=1.
From repo root use SW_MEM_GB=1 SW_THREADS=1 swarm/sw run M188 swarm/M188/review/polar.py
All signs by Arb. The L2 projections and singular value ratios are numerical.
"""
from flint import arb, arb_mat, ctx
import numpy as np

ctx.prec = 192


def block(m, p, R):
    r = arb(str(R))
    half = arb(1)/2

    def radial(n):
        # I_|n| normalized to one at r, derivatives of order 1 to 3 there.
        n = abs(n)
        a = n/r + r.bessel_i(n+1)/r.bessel_i(n)
        d = 1 + (n/r)**2 - a/r
        return a, d, (1 + (n*n+1)/r**2)*a - d/r - 2*n*n/r**3

    a, d, e = radial(m)
    J1 = m*((a*a+d)/r - a/r**2)
    J2 = m*((3*a*d+e)/r - 2*(a*a+d)/r**2 + 2*a/r**3)
    G1 = 2*a*d + 2*m*m*(a-1/r)/r**2

    def side(n):
        b, c, _ = radial(n)
        j = (m*b + n*a)/r
        jp = (m*c + n*d + (m+n)*a*b - j)/r
        return 2*j, 2*m*jp/r, 2*(a*b + m*n/r**2)

    left, right = side(m-p), side(m+p)
    # columns: phi sidebands m-p,m+p, h harmonic, boundary cos, phase sin
    rows = [[1, 0, 0, a/2, half], [0, 1, 0, a/2, -half],
            [left[0], right[0], 1, 2*J1, 0],
            [left[1], right[1], m*p/r**2, 2*m/r*(J2-J1/r), 2*p*J1/r],
            [left[2], right[2], 0, G1, 0]]
    D = arb_mat(rows).det()
    if p == 1:
        # Eliminate the sidebands and harmonic with boundary fixed, unit phase.
        B = (right[1]-left[1])/2 - m/r**2*(right[0]-left[0])/2 + 2*J1/r
        A = r*a
        H = (4*r**2 + 4*(A*A-3*A+2*m*m)
             + 2*(A*A + m*m*(2*A-3))*(r**2/(A*A-m*m)-1))
        assert D.contains(0) and B > 0 and (B - m*H/r**4).contains(0)
    else:
        assert D > 0 or D < 0
    X = np.array(rows, dtype=float)
    X[2:] /= np.sqrt(2.)
    U, s, _ = np.linalg.svd(X)
    if p == 1:
        # Left null vector in the collocation L2 pairing
        v = U[:, -1].copy()
        v[:2] /= np.sqrt(2.)
        v /= v[-1]
        return abs(U[-1, -1]), v
    return s[-1]/s[0], '+' if D > 0 else '-'


grid = '0.05 0.1 0.2 0.35 0.5 0.75 1 1.5 2 3 4 6'.split()
print('m R |projection|/|forcing|  p=2,3,4: singular ratios, determinant signs')
for m in (1, 2, 3):
    for r in grid:
        ratio, null = block(m, 1, r)
        sv, signs = zip(*(block(m, p, r) for p in (2, 3, 4)))
        print(m, r, f'{ratio:.7f}', *(f'{x:.3g}' for x in sv), ''.join(signs))
        if r in ('0.5', '1', '2', '4'):
            print('   cokernel', *(f'{x:.7f}' for x in null))
for m, r, P in ((1, '1', 6), (2, '1.5', 6), (1, '0.5', 8)):
    print('extra modes', m, r, ''.join(block(m, p, r)[1] for p in range(5, P+1)))

print('Opposite endpoint signs by interval determinant evaluation, no uniqueness asserted')
for m, start, stop in ((2, 2, 4), (3, 4, 6)):
    for p in (2, 3, 4):
        lo, hi = start * 10**7, stop * 10**7
        def val(v):
            return f'{v // 10**7}.{v % 10**7:07d}'
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if block(m, p, val(mid))[1] == '-':
                lo = mid
            else:
                hi = mid
        assert block(m, p, val(lo))[1] == '-' and block(m, p, val(hi))[1] == '+'
        print('m', m, 'p', p, val(lo), '-', val(hi), '+')
