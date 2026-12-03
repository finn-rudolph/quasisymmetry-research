"""X79 brief writer: X18's stage-L Jacobian at the MAGNETIC AXIS of a general analytic tokamak.

Data (X26 Section 1, written in q = R^2): axis at R = R0, z = 0; Q = q - R0^2;
    psi(Q, 0) = sum_j F[j] Q^j,  psi_z(Q, 0) = sum_j G[j] Q^j   (F[0] = F[1] = G[0] = 0),
    I(psi) = sum_m I[m] psi^m,   P(psi) = sum_m P[m] psi^m       (P[0] = 0, I[0] P[1] != 0).
Grad-Shafranov in (Q, z): 4 (R0^2 + Q) psi_QQ + psi_zz + I I'(psi) + (R0^2 + Q) P'(psi) = 0,
solved by the Cauchy-Kowalevski recursion in z (exact mod the prime).
Field (X26 (3)): B = (psi_z x/q - I y/q, psi_z y/q + I x/q, -2 psi_Q), p = P(psi),
C(p) = P'(psi) I(psi), D(p) = I'(psi) with psi = psi(p) by series reversion.
The centre is the axis point (R0, 0, 0); there psi = p = 0, so no pressure recentring is needed.
Hessian in (R, z) at the axis: a = 8 R0^2 F[2], b = 2 R0 G[1], d = -a - I0 I1 - R0^2 P1.
"""
import sys
import numpy as np
from flint import nmod_mat

sys.path.insert(0, 'swarm/X18')
from seeds import Cart, scalar, diagnostics   # noqa: E402
from linearize import jacobian               # noqa: E402


def _mul2(a, b, N, p):
    """product of two 2D series (arrays (N+1)x(N+1), index [j][k] for Q^j z^k), truncated at j+k <= N"""
    out = np.zeros_like(a)
    ra = [j for j in range(N + 1) if a[j].any()]; rb = [j for j in range(N + 1) if b[j].any()]
    for j1 in ra:
        for j2 in rb:
            m = N + 1 - j1 - j2
            if m <= 0:
                continue
            out[j1 + j2, :m] = (out[j1 + j2, :m] + np.convolve(a[j1, :m], b[j2, :m])[:m]) % p
    return out


def _series_1d_mul(a, b, n, p):
    out = [0] * (n + 1)
    for i, x in enumerate(a[:n + 1]):
        if x:
            for j, y in enumerate(b[:n + 1 - i]):
                out[i + j] = (out[i + j] + x * y) % p
    return out


def _compose_1d_into_2d(coef, psi, N, p):
    """sum_m coef[m] psi^m for a 2D series psi with zero constant term"""
    out = np.zeros_like(psi)
    power = np.zeros_like(psi); power[0, 0] = 1
    for m, c in enumerate(coef):
        if m:
            power = _mul2(power, psi, N, p)
            if not power.any():
                break
        if c:
            out = (out + c * power) % p
    return out


def gs_axis_series(N, p, R0, F, G, I, P):
    """psi as a 2D series c[j, k] (Q^j z^k), j + k <= N, mod p."""
    q0 = scalar(R0, p) ** 2 % p
    Fm = [scalar(v, p) for v in F]; Gm = [scalar(v, p) for v in G]
    Im = [scalar(v, p) for v in I]; Pm = [scalar(v, p) for v in P]
    n1 = N + 2
    Im += [0] * (n1 + 2 - len(Im)); Pm += [0] * (n1 + 2 - len(Pm))
    dI = [(m + 1) * Im[m + 1] % p for m in range(n1)]
    IdI = _series_1d_mul(Im, dI, n1, p)                 # I I'(psi)
    dP = [(m + 1) * Pm[m + 1] % p for m in range(n1)]    # P'(psi)
    c = np.zeros((N + 1, N + 1), dtype=np.int64)
    for j in range(N + 1):
        if j < len(Fm): c[j, 0] = Fm[j]
        if j < len(Gm) and j + 1 <= N: c[j, 1] = Gm[j]
    assert c[0, 0] == 0 and c[1, 0] == 0 and c[0, 1] == 0
    for k in range(0, N - 1):
        Sa = _compose_1d_into_2d(IdI, c, N, p)
        Sb = _compose_1d_into_2d(dP, c, N, p)
        Qser = np.zeros_like(c); Qser[1, 0] = 1
        S = (Sa + q0 * Sb + _mul2(Qser, Sb, N, p)) % p
        for j in range(0, N - k - 1):
            num = (4 * q0 * (j + 2) * (j + 1) * int(c[j + 2, k]) + 4 * (j + 1) * j * int(c[j + 1, k]) + int(S[j, k])) % p
            c[j, k + 2] = (-num * pow((k + 2) * (k + 1), -1, p)) % p
    return c


def reversion(P, n, p):
    """psi(s) with P(psi(s)) = s, as coefficients mod p (P[0] = 0, P[1] != 0)."""
    Pm = [scalar(v, p) for v in P] + [0] * (n + 2)
    inv1 = pow(Pm[1], -1, p)
    r = [0, inv1] + [0] * (n - 1)
    for k in range(2, n + 1):
        # coefficient of s^k in P(r(s)) with r[k] = 0 so far
        tot = 0
        power = [1] + [0] * n
        for m in range(1, k + 1):
            power = _series_1d_mul(power, r, n, p)
            tot = (tot + Pm[m] * power[k]) % p
        r[k] = (-tot * inv1) % p
    return r


def compose_1d(coef, inner, n, p):
    out = [0] * (n + 1); power = [1] + [0] * n
    for m, c in enumerate(coef):
        if m:
            power = _series_1d_mul(power, inner, n, p)
        if c:
            out = [(o + c * w) % p for o, w in zip(out, power)]
    return out


def axis_seed(L, p, R0=1, F=(), G=(), I=(1,), P=(0, -12)):
    S = Cart(L, p=p); T = S.R; red, mul = T.red, T.mul
    N = L + 2
    c = gs_axis_series(N, p, R0, list(F), list(G), list(I), list(P))
    one = T.zero(); one[0] = 1
    x = scalar(R0, p) * one; x[T.idx[(1, 0, 0)]] = 1
    y = T.zero(); y[T.idx[(0, 1, 0)]] = 1
    z = T.zero(); z[T.idx[(0, 0, 1)]] = 1
    q = red(mul(x, x) + mul(y, y)); qi = T.inverse(q)
    Qr = q.copy(); Qr[0] = (Qr[0] - scalar(R0, p) ** 2) % p
    Qp = [one.copy()]; zp = [one.copy()]
    for _ in range(N + 1):
        Qp.append(mul(Qp[-1], Qr)); zp.append(mul(zp[-1], z))
    psi = T.zero(); psiz = T.zero(); psiQ = T.zero()
    for j in range(N + 1):
        for k in range(N + 1 - j):
            v = int(c[j, k])
            if not v: continue
            if j + k <= L: psi = red(psi + v * mul(Qp[j], zp[k]))
            if k >= 1 and j + k - 1 <= L: psiz = red(psiz + (k * v % p) * mul(Qp[j], zp[k - 1]))
            if j >= 1 and j - 1 + k <= L: psiQ = red(psiQ + (j * v % p) * mul(Qp[j - 1], zp[k]))
    Im = [scalar(v, p) for v in I] + [0] * (L + 3)
    Pm = [scalar(v, p) for v in P] + [0] * (L + 3)
    def comp_ring(coef):
        out = T.zero(); power = one.copy()
        for m, cc in enumerate(coef[:L + 1]):
            if m: power = mul(power, psi)
            if cc: out = red(out + cc * power)
        return out
    Ir = comp_ring(Im)
    pressure = comp_ring(Pm); assert pressure[0] == 0
    radial = mul(psiz, qi); azim = mul(Ir, qi)
    B = [red(mul(radial, x) - mul(azim, y)), red(mul(radial, y) + mul(azim, x)), red(-2 * psiQ)]
    n = L + 1
    r = reversion(P, n, p)
    dP = [(m + 1) * Pm[m + 1] % p for m in range(n + 1)]
    dI = [(m + 1) * Im[m + 1] % p for m in range(n + 1)]
    Cpsi = _series_1d_mul(dP, Im[:n + 1], n, p)
    cv = np.array(compose_1d(Cpsi, r, n, p)[:L + 1], dtype=S.dt)
    dv = np.array(compose_1d(dI, r, n, p)[:L + 1], dtype=S.dt)
    X = S.pack(pressure, B, cv, dv)
    return S, X, c


def axis_rank(L, p, **data):
    S, X, c = axis_seed(L, p, **data)
    dg = diagnostics(S, X)
    A = jacobian(S, X)
    r = nmod_mat(A.tolist(), p).rank()
    return dict(L=L, prime=p, rank=r, nullity=S.nunk - r, regular_nullity=5 * L + 13,
                residual_max=dg['residual_max'], G=dg['G'], gradp0=dg['gradp0'], C0=dg['C0'],
                dFxdG=dg['invariant_cross'])


if __name__ == '__main__':
    # Solov'ev c = 2 in this parametrisation: psi = (q-1)^2 + 2 q z^2, I = 1, P = -12 psi
    # psi(Q,0) = Q^2 -> F = [0,0,1]; psi_z(Q,0) = 0; GS check: 4q*2 + 4q + 0 + q*(-12) = 0.
    import json
    for L in (7, 8, 9):
        print(json.dumps(axis_rank(L, 40009, R0=1, F=(0, 0, 1), G=(), I=(1,), P=(0, -12))), flush=True)
