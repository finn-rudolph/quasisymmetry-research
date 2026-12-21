"""Conic-type data (HasConicTypeOn / HasLowerWaveOn of the packet) as exact Taylor jets."""
from fractions import Fraction as Fr
from math import factorial
from qs import *


def cos_sin(w, N):
    c = [Fr(0)] * N; s = [Fr(0)] * N
    for j in range(N):
        if j % 2 == 0: c[j] = Fr((-1) ** (j // 2)) * w ** j / factorial(j)
        else: s[j] = Fr((-1) ** (j // 2)) * w ** j / factorial(j)
    return Ser(c), Ser(s)


def conic_data(a, A, B, om, c0, s0, k0, prof_kwargs, UV, N, extra_modes=None, wave=None):
    """a in {1,2,4/3}; A,B=sqrt(A^2-1); om=omega; (c0,s0)=(cos,sin) of theta at the base point;
    k0 = k at the base point; UV=(U,V) (Fr or MP); returns (Data, dict of auxiliary series)."""
    assert A * A - 1 == B * B and B > 0 and A > 1 and c0 * c0 + s0 * s0 == 1 and k0 > 0 and k0 * k0 == A + B * c0
    C2, S2 = cos_sin(2 * om, N)
    cth = C2 * c0 - S2 * s0            # cos(theta0 + 2 om t)
    sth = S2 * c0 + C2 * s0
    K = cth * B + A                    # k^2
    k = K.sqrt(k0)
    assert (k * k - K).is_zero()
    kp = k.der()
    sigma = kp * k.inv() * (Fr(1) / om)
    n = a * om
    I2 = prof_kwargs["I2"]
    tau = (-(K.inv()) * om) + (I2 + (1 - a) * A * om)
    xi = K - A
    eta = -(k * kp) * (Fr(1) / om)
    # sanity: xi + i eta = B e^{i theta}
    assert (xi - cth * B).is_zero() and (eta - sth * B).is_zero()
    U, V = UV
    if wave is None:
        wave = {1: (2, 2), 2: (3, 1), Fr(4, 3): (3, 3)}[a]
    if a == Fr(4, 3):
        x = xi * xi - eta * eta; y = 2 * xi * eta
    else:
        x, y = xi, eta
    ma, mb = {}, {}
    ma[wave] = x * U - y * V
    mb[wave] = x * V + y * U
    if extra_modes:
        for (j, m), (p, qq) in extra_modes.items():
            c, s = cos_sin(m * n, N)
            ma[(j, m)] = c * p - s * qq
            mb[(j, m)] = s * p + c * qq
    prof = Profiles(prof_kwargs["b"], n, I2, prof_kwargs["I4"], prof_kwargs["I6"], prof_kwargs["j2"],
                    prof_kwargs["j4"], prof_kwargs["pp"], prof_kwargs["pp2"], prof_kwargs["pp4"])
    d = Data(prof, k, tau, sigma, ma, mb, N)
    return d, dict(K=K, cth=cth, sth=sth, xi=xi, eta=eta)


def check_regular(d):
    """the differential parts of RegularOn.modes for the stored modes"""
    ok = True
    for (j, m) in d.ma:
        a, b = d.ma[(j, m)], d.mb[(j, m)]
        ok &= (a.der() + b * (m * d.r.n)).is_zero() and (b.der() - a * (m * d.r.n)).is_zero()
    return ok
