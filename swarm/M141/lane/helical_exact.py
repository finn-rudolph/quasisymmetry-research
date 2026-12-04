"""M141: exact closure of the helical-axis family (helical_solve.py): the third residual (the 5 x 5 minor of the
augmented lam-system with row 6) vanishes on {R0 = R3 = 0}. In python-flint over Q: substitute I2 from R0
(I2 = (14 T0 k0^2 + 37 nu)/(13 k0^2), times powers of 13 k0^2 to clear), then divide by R3 restricted to R0.
"""
import sys
from pathlib import Path
import sympy as sp
from flint import fmpq_mpoly_ctx, Ordering, fmpq

HERE = Path(__file__).resolve().parent
sys.argv = sys.argv[:1]
exec(open(HERE / 'helical_solve.py').read().split("print('lam-system")[0])
ctx = fmpq_mpoly_ctx.get(['k0', 'T0', 'nu', 'I2', 'pp'], Ordering.lex)
K0, TT, NU, II, PPv = ctx.gens()
syms = (k0, T0, nu, I2, pp)


def conv(e):
    e = sp.expand(e)
    if e == 0:
        return ctx.from_dict({(0, 0, 0, 0, 0): fmpq(0)})
    P = sp.Poly(e, *syms)
    return ctx.from_dict({m: fmpq(int(sp.fraction(c)[0]), int(sp.fraction(c)[1])) for m, c in P.terms()})


Mfull = A.row_join(b)
idx = [1, 2, 4, 5]
R0 = 13 * II * K0**2 - 14 * TT * K0**2 - 37 * NU
R3 = (-36 * II**2 * K0**4 - 30 * II * TT * K0**4 + 171 * II * K0**2 * NU + 78 * TT**2 * K0**4 + 52 * TT * K0**2 * NU
      + 7 * K0**6 - 25 * K0**4 * NU**2 - 227 * NU**2)
for extra in (0, 3, 6):
    Mf = [[conv(Mfull[i, j]) for j in range(5)] for i in idx + [extra]]


    def det(m):
        if len(m) == 1:
            return m[0][0]
        s = None
        for j in range(len(m)):
            if m[0][j].is_zero():
                continue
            sub = [row[:j] + row[j + 1:] for row in m[1:]]
            t = m[0][j] * det(sub) * (1 if j % 2 == 0 else -1)
            s = t if s is None else s + t
        return s if s is not None else m[0][0] * 0


    D = det(Mf)
    # substitute I2 = (14 T0 k0^2 + 37 nu)/(13 k0^2): homogenise by the I2-degree
    dI = D.degrees()[3]
    num = 14 * TT * K0**2 + 37 * NU
    den = 13 * K0**2
    Ds = None
    for m, c in D.to_dict().items():
        t = ctx.from_dict({(m[0], m[1], m[2], 0, m[4]): c}) * num**m[3] * den**(dI - m[3])
        Ds = t if Ds is None else Ds + t
    r3 = None
    for m, c in R3.to_dict().items():
        t = ctx.from_dict({(m[0], m[1], m[2], 0, m[4]): c}) * num**m[3] * den**(2 - m[3])
        r3 = t if r3 is None else r3 + t
    q_, r_ = divmod(Ds, r3)
    print('row %d: minor has %d terms (I2-degree %d); on R0 = 0 the remainder mod R3 is %s'
          % (extra, len(D), dI, 'ZERO' if r_.is_zero() else 'nonzero (%d terms)' % len(r_)), flush=True)
    if not r_.is_zero():
        # lex division by r3 in T0 may not be the right test: compare with the resultant-free check via pseudo-division
        print('   (remainder leading term)', str(r_)[:200])
