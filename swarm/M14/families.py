"""Exact jets (mod p, base point = origin of shifted coordinates) of known non-Killing strong-QS pairs (u, n)
without |B| (M14).  Each returns a Jet (tj.Jet) with u, n truncated at degree N.

  pinch(N):    screw pinch with constant pitch angle chi: n = sin(chi) e_theta + cos(chi) e_z, (sin, cos) rational
               (t = 1/2 -> (3/5, 4/5)), u = f(r) d_theta + h(r) e_z with f' r sin + h' cos = 0: h = r^2, f = -2 r cot.
               twisted, curved, div n = 0.  Base point (r0, 0, 0), r0 = 2.
  beltrami(N): n = (0, sin qx, cos qx), u_c = c n + (n x grad c)/q, c = c(x, w), w = y cos qx - z sin qx.
               twisted, kappa = 0, div n = 0.  Base point 0 shifted by (x0, y0, z0) = (0, 1, 2) to make c generic.
  p1prime(N):  C4's P1': chi = x - Gam(y), psi = z - f(chi), n = (Gam'(y), 1, 0)/sqrt(1 + Gam'^2), u = (1, 0, f'(chi)).
               untwisted.  Base point 0.
"""
import numpy as np
from tj import Jet, S3, P, inv_mod
from fractions import Fraction


def q(x):
    fr = Fraction(x)
    return fr.numerator % P * inv_mod(fr.denominator) % P


def var(ax, N, shift=0):
    v = S3.var(ax, N)
    if shift:
        v = v + q(shift)
    return v


def const(c, N):
    return S3.const(q(c), N)


def compose1(coefs, X, N):
    """sum_k coefs[k] X^k (X a series with arbitrary constant term)."""
    out = S3.const(0, N)
    pw = S3.const(1, N)
    for c in coefs:
        out = out + pw * q(c)
        pw = pw * X
    return out


def sin_cos_series(arg, N):
    """sin(arg), cos(arg) for a series arg with ZERO constant term (exact rational Taylor coefficients)."""
    s = S3.const(0, N)
    c = S3.const(0, N)
    pw = S3.const(1, N)
    fact = 1
    for k in range(0, N + 1):
        if k > 0:
            pw = pw * arg
            fact *= k
        term = pw * q(Fraction(1, fact))
        if k % 4 == 0:
            c = c + term
        elif k % 4 == 1:
            s = s + term
        elif k % 4 == 2:
            c = c - term
        else:
            s = s - term
    return s, c


def pinch(N, r0=2):
    J = Jet(N)
    x = var(0, N, r0)
    y = var(1, N)
    z = var(2, N)
    r2 = x * x + y * y
    r = r2.sqrt(r0)
    rinv = r.inv()
    sn, cs = Fraction(3, 5), Fraction(4, 5)
    eth = [(-1) * y * rinv, x * rinv, S3.const(0, N)]
    J.n = [eth[0] * q(sn), eth[1] * q(sn), const(cs, N)]
    # f = -2 r cot(chi), cot = cs/sn = 4/3 ; h = r^2
    f = r * q(-2 * cs / sn)
    J.u = [f * (-1) * y, f * x, r2]
    return J


def beltrami(N, qq=Fraction(3, 2), shift=(0, 1, 2), ccoef=None):
    J = Jet(N)
    x0, y0, z0 = shift
    X = S3.var(0, N)
    x = X + q(x0)
    y = var(1, N, y0)
    z = var(2, N, z0)
    # sin(q x), cos(q x) with x0 = 0 (keep x0 = 0 so the argument has no constant term)
    assert x0 == 0
    sn, cs = sin_cos_series(X * q(qq), N)
    n = [S3.const(0, N), sn, cs]
    w = y * cs - z * sn
    # c(x, w) = 1 + x + 2 w + x w + w^2 / 3 + x^2 w (generic polynomial)
    if ccoef is None:
        c = 1 + x + w * 2 + x * w + w * w * q(Fraction(1, 3)) + x * x * w
        cx = 1 + w + x * w * 2
        cw = x + 2 + w * q(Fraction(2, 3)) + x * x
    else:
        raise NotImplementedError
    # grad c = cx grad x + cw grad w ; grad w = (-q z cos... ) : w = y cos(qx) - z sin(qx)
    # dw/dx = -q y sin(qx) - q z cos(qx), dw/dy = cos(qx), dw/dz = -sin(qx)
    gw = [(y * sn + z * cs) * q(-qq), cs, (-1) * sn]
    gc = [cx + cw * gw[0], cw * gw[1], cw * gw[2]]
    # n x grad c
    cr = [n[1] * gc[2] - n[2] * gc[1], n[2] * gc[0] - n[0] * gc[2], n[0] * gc[1] - n[1] * gc[0]]
    qi = inv_mod(q(qq))
    J.n = n
    J.u = [c * n[i] + cr[i] * qi for i in range(3)]
    return J


def p1prime(N):
    J = Jet(N)
    x = S3.var(0, N)
    y = S3.var(1, N)
    z = S3.var(2, N)
    # Gam(y) = y^2/2 + y^3/3 -> Gam' = y + y^2 ; f(chi) = chi^2 + chi^3  -> f' = 2 chi + 3 chi^2
    gp = y + y * y
    chi = x - (y * y * q(Fraction(1, 2)) + y * y * y * q(Fraction(1, 3)))
    fp = chi * 2 + chi * chi * 3 + 1
    nrm = (1 + gp * gp).sqrt(1)
    ni = nrm.inv()
    J.n = [gp * ni, ni, S3.const(0, N)]
    J.u = [S3.const(1, N), S3.const(0, N), fp]
    return J
