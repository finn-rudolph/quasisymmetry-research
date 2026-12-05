"""X81 referee (part S): germ dimension of V(B) at sample members of X26's shaped polynomial family, with X79's
referee engine (Cartesian, mod p), one member per parameter chart of X81's screen (d*Delta != 0, d = 0, Delta = 0).

psi = (q-1)^2 + (c q + d) z^2 + e (q^3 - 12 q^2 z^2 + 8 q z^4 - 3 q + 2), q = x^2 + y^2, I^2 = A - 4 d psi.
Direction R*B ~ N = (psi_z x - I y, psi_z y + I x, -2 q psi_q)   (B = (psi_z e_R + I e_phi - psi_R e_z)/R).
Centre (x, y, z) = (1, 0, 1/2); A chosen so that I(centre) is rational.
"""
import sys, time
from fractions import Fraction as Fr
sys.path.insert(0, 'swarm/X79/review/core')
import numpy as np
from vjet import Ring, dims
sys.path.insert(0, 'swarm/X81/review/spherical')
from pitch_vjet import sqrt1


def member(Rg, c, d, e, A, I0, X0=(1, 0, Fr(1, 2))):
    p = Rg.p
    md = lambda fr: Fr(fr).numerator * pow(Fr(fr).denominator, -1, p) % p
    x = Rg.var(0, md(X0[0])); y = Rg.var(1, md(X0[1])); z = Rg.var(2, md(X0[2]))
    q = (Rg.mul(x, x) + Rg.mul(y, y)) % p
    z2 = Rg.mul(z, z); q2 = Rg.mul(q, q); z4 = Rg.mul(z2, z2)
    one = Rg.const(1)
    qm1 = (q - one) % p
    H6 = (Rg.mul(q2, q) - 12 * Rg.mul(q2, z2) + 8 * Rg.mul(q, z4) - 3 * q + 2 * one) % p
    psi = (Rg.mul(qm1, qm1) + Rg.mul((md(c) * q + md(d) * one) % p, z2) + md(e) * H6) % p
    W = (md(A) * one - 4 * md(d) * psi) % p
    I = sqrt1(Rg, W * pow(md(I0) * md(I0) % p, -1, p) % p) * md(I0) % p
    psi_z = Rg.diff(psi, 2)
    # psi_q = (d psi/dx) / (2x) is not a ring operation; use q psi_q = (x psi_x + y psi_y)/2
    qpsiq = (Rg.mul(x, Rg.diff(psi, 0)) + Rg.mul(y, Rg.diff(psi, 1))) * pow(2, -1, p) % p
    N0 = (Rg.mul(psi_z, x) - Rg.mul(I, y)) % p
    N1 = (Rg.mul(psi_z, y) + Rg.mul(I, x)) % p
    N2 = (-2 * qpsiq) % p
    return [N0, N1, N2]


def psi_c(c, d, e):
    # psi at (q, z) = (1, 1/2)
    return Fr(c + d, 4) - Fr(5, 2) * e


cases = {}
# d*Delta != 0: X26's shaped_current (A = 43/12, I(centre) = 1) and a second member
cases['dDelta!=0 shaped_current c=2 d=1 e=1/24'] = (2, 1, Fr(1, 24), Fr(43, 12), 1)
c, d, e = 3, Fr(1, 2), Fr(1, 10)
cases['dDelta!=0 c=3 d=1/2 e=1/10'] = (c, d, e, 1 + 4 * d * psi_c(c, d, e), 1)
# d = 0 (I constant)
cases['d=0 c=2 e=1/24'] = (2, 0, Fr(1, 24), 1, 1)
cases['d=0 c=3 e=1/5'] = (3, 0, Fr(1, 5), 1, 1)
# Delta = 0: A = 4 d (1 + 2 e); I^2(centre) = 4 d (1 + 2e - psi_c) = 1 for d = 1/2, c = 2, e = 1/36
c, d, e = 2, Fr(1, 2), Fr(1, 36)
A = 4 * d * (1 + 2 * e)
assert A - 4 * d * psi_c(c, d, e) == 1
cases['Delta=0 c=2 d=1/2 e=1/36'] = (c, d, e, A, 1)
# Delta = 0, second member: c = 1, d = 2, e = 1/18 gives I^2(centre) = 4
c, d, e = 1, 2, Fr(1, 18)
A = 4 * d * (1 + 2 * e)
assert A - 4 * d * psi_c(c, d, e) == 4
cases['Delta=0 c=1 d=2 e=1/18'] = (c, d, e, A, 2)

def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    for p in (40009, 40031):
        Rg = Ring(nmax + 1, p)
        for name, (c, d, e, A, I0) in cases.items():
            if I0 is None:
                continue
            # class-T checks: Hessian diag(8 + 24 e, 2 (c + d - 12 e)) definite, c != -4, A > 0
            assert (1 + 3 * e) > 0 and (c + d - 12 * e) > 0 and c != -4 and A > 0
            t = time.time()
            B = member(Rg, c, d, e, A, I0)
            out = [(n, dd['dimV'], dd['dimW3']) for n in range(6, nmax + 1) for dd in [dims(B, Rg, n, ks=(3,))]]
            Delta = A - 4 * d * (1 + 2 * e)
            print(f'p={p} {name:42s} Delta={Delta} (n, dimV, dimW3): {out} {time.time() - t:.1f}s', flush=True)

main()
