"""X79 brief writer: t-adic orders along the vertical ray from a ROUND axis WITHOUT up-down symmetry.

psi = (q - 1)^2 + 4 q z^2 + f h3, h3 = z (q - 1)^2 - (4/3) q z^3, q = R^2, I = 1, P' = -16 (Solov'ev c = 4 plus an
up-down odd homogeneous Grad-Shafranov solution: Delta* h3 = 0, and h3 has zero gradient and Hessian at the axis
(1, 0), so the axis Hessian stays round, a = d = 8, b = 0). Centre (1, 0, t); entries polynomial in t (cleared
assembler). Prints the elementary-divisor orders over F_p[[t]] for f = 0 (control) and two f != 0.
Usage: python swarm/X79/brief/round_odd_ray.py"""
import json, sys, time
from fractions import Fraction as Fr
import numpy as np
from flint import nmod_mat
sys.path.insert(0, 'swarm/X79/brief'); sys.path.insert(0, 'swarm/X25'); sys.path.insert(0, 'swarm/X18')
from seeds import Cart, scalar, diagnostics       # noqa: E402
from independent_assembly import MHS              # noqa: E402
from circular_ray_orders import array, pivots     # noqa: E402
import circular_ray_orders as cro                 # noqa: E402


def seed(L, p, f, zc):
    S = Cart(L, p=p); T = S.R; red, mul = T.red, T.mul
    one = T.zero(); one[0] = 1
    x = one.copy(); x[T.idx[(1, 0, 0)]] = 1
    y = T.zero(); y[T.idx[(0, 1, 0)]] = 1
    z = scalar(zc, p) * one; z[T.idx[(0, 0, 1)]] = 1
    q = red(mul(x, x) + mul(y, y)); qi = T.inverse(q); qm = q.copy(); qm[0] = (qm[0] - 1) % p
    fm, c43 = scalar(f, p), scalar(Fr(4, 3), p)
    z2 = mul(z, z); z3 = mul(z2, z); qm2 = mul(qm, qm)
    psi = red(qm2 + 4 * mul(q, z2) + fm * red(mul(z, qm2) - c43 * mul(q, z3)))
    psiz = red(8 * mul(q, z) + fm * red(qm2 - 4 * mul(q, z2)))
    psiq = red(2 * qm + 4 * z2 + fm * red(2 * mul(z, qm) - c43 * z3))
    radial = mul(psiz, qi)
    B = [red(mul(radial, x) - mul(qi, y)), red(mul(radial, y) + mul(qi, x)), red(-2 * psiq)]
    pressure = red(-16 * psi); pressure[0] = 0
    cv = np.zeros(L + 1, dtype=S.dt); cv[0] = (-16) % p
    dv = np.zeros(L + 1, dtype=S.dt)
    return S, S.pack(pressure, B, cv, dv)


F = None


def evaluate(t, p, c):
    old, x = seed(9, p, F, str(t))
    new = MHS(9, p); xx = new.pack_seed(old, x); res, J = new.evaluate(xx)
    assert not np.any(np.asarray(res) % p)
    return np.asarray(J, dtype=np.int64) % p


if __name__ == '__main__':
    for f in ('0', '1', '-5/3'):
        F = f
        S, X = seed(9, 40009, f, '0'); dg = diagnostics(S, X); assert dg['residual_max'] == 0
        cro.evaluate = evaluate
        sys.argv = ['x', '--c=' + f, '--prime', '40009', '--precision', '12', '--degree', '40']
        print(json.dumps(dict(f=f, axis_residual=dg['residual_max'])), flush=True)
        cro.main()
