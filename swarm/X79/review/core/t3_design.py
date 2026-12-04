"""T3: axis/design.md example (a,d) = (1,2): dim V_n at the magnetic axis with the referee engine,
built only from the normalized flux W (own Cauchy-Kowalevski solver for design.md eq. (1)) and the data
listed in design.md. V(B) depends only on the direction of B, B ~ W_z e_R + e_phi - W_R e_z.
Expected from the lane: J nullities 59, 64, 68 at L = 9, 10, 11, i.e. dim V_8, V_9, V_10 = 24, 25, 25."""
import sys, json, time
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, 'swarm/X79/review/core'); sys.path.insert(0, 'swarm/X18')
from vjet import Ring, dims
from seeds import scalar


def m2(a, b, N, p):
    out = np.zeros_like(a)
    for i in range(N + 1):
        for j in range(N + 1 - i):
            if a[i, j]:
                out[i:N + 1 - j, j] = 0  # placeholder, replaced below
    # simple O(N^4) convolution with truncation i+j <= N
    out = np.zeros_like(a)
    for i1 in range(N + 1):
        for j1 in range(N + 1 - i1):
            v = int(a[i1, j1])
            if not v:
                continue
            for i2 in range(N + 1 - i1 - j1):
                row = b[i2, :N + 1 - i1 - j1 - i2]
                out[i1 + i2, j1:j1 + len(row)] = (out[i1 + i2, j1:j1 + len(row)] + v * row) % p
    return out


def comp1(coef, s, N, p):
    out = np.zeros_like(s); pw = np.zeros_like(s); pw[0, 0] = 1
    for m, c in enumerate(coef):
        if m:
            pw = m2(pw, s, N, p)
        if c % p:
            out = (out + (c % p) * pw) % p
    return out


def dx(a, N, p):
    out = np.zeros_like(a)
    for i in range(1, N + 1):
        out[i - 1, :] = (i * a[i, :]) % p
    return out


def dy(a, N, p):
    out = np.zeros_like(a)
    for j in range(1, N + 1):
        out[:, j - 1] = (j * a[:, j]) % p
    return out


def solve_W(N, p, radial, Ucoef, Vcoef):
    """normalized GS (design.md (1)) Cauchy problem W(x,0)=radial, W_y(x,0)=0, R = 1 + x"""
    W = np.zeros((N + 3, N + 3), dtype=np.int64)
    for i, v in enumerate(radial[:N + 3]):
        W[i, 0] = scalar(v, p)
    Uc = [scalar(v, p) for v in Ucoef]; Vc = [scalar(v, p) for v in Vcoef]
    M = N + 2
    one = np.zeros_like(W); one[0, 0] = 1
    Rinv = np.zeros_like(W)
    for i in range(M + 1):
        Rinv[i, 0] = (-1) ** i % p
    R2 = np.zeros_like(W); R2[0, 0] = 1; R2[1, 0] = 2; R2[2, 0] = 1
    for k in range(0, M - 1):
        Wx = dx(W, M, p); Wy = dy(W, M, p); Wxx = dx(Wx, M, p)
        grad2 = (m2(Wx, Wx, M, p) + m2(Wy, Wy, M, p)) % p
        rhs = (-Wxx + m2(Wx, Rinv, M, p) - m2(comp1(Uc, W, M, p), (one + grad2) % p, M, p)
               - m2(R2, comp1(Vc, W, M, p), M, p)) % p
        for i in range(0, M - k - 1):
            W[i, k + 2] = rhs[i, k] * pow((k + 2) * (k + 1), -1, p) % p
    # residual check
    Wx = dx(W, M, p); Wy = dy(W, M, p)
    res = (dx(Wx, M, p) + dy(Wy, M, p) - m2(Wx, Rinv, M, p) + m2(comp1(Uc, W, M, p), (one + m2(Wx, Wx, M, p) + m2(Wy, Wy, M, p)) % p, M, p)
           + m2(R2, comp1(Vc, W, M, p), M, p)) % p
    bad = [(i, j) for i in range(M + 1) for j in range(M + 1 - i) if i + j <= M - 2 and res[i, j]]
    assert not bad, bad[:5]
    return W, M


def to_cart(R, g2, M):
    """substitute x -> sqrt(q) - 1, y -> z (Cartesian centre (1,0,0))"""
    p = R.p
    X = R.var(0, 1); Y = R.var(1); Z = R.var(2)
    q = (R.mul(X, X) + R.mul(Y, Y)) % p
    # sqrt(q) by Newton: s <- (s + q/s)/2
    s = R.const(1); inv2 = pow(2, -1, p)
    for _ in range(6):
        s = ((s + R.mul(q, R.inv(s))) * inv2) % p
    assert (R.mul(s, s) == q).all()
    xr = s.copy(); xr[0] = (xr[0] - 1) % p
    xp = [R.const(1)]; zp = [R.const(1)]
    for _ in range(R.N + 1):
        xp.append(R.mul(xp[-1], xr)); zp.append(R.mul(zp[-1], Z))
    out = R.zero()
    for i in range(min(M, R.N) + 1):
        for j in range(min(M, R.N) + 1 - i):
            v = int(g2[i, j])
            if v:
                out = (out + v * R.mul(xp[i], zp[j])) % p
    return out, s, X, Y


if __name__ == '__main__':
    radial = [0, 0, Fr(1, 2), 0, 0, Fr(1313, 48), Fr(-32897, 240), Fr(-5680987, 6720), Fr(1456973929, 161280)]
    V = [-1, 0, Fr(724763, 4)]
    S = [-3, 0, 0, Fr(-82905865, 12)]
    U = [s - v for s, v in zip(S + [0] * 3, V + [0] * 4)][:4]
    print('U', [str(u) for u in U], 'V', [str(v) for v in V], flush=True)
    for p in (40009, 40031):
        for n in (8, 9, 10):
            t = time.time()
            W, M = solve_W(n + 2, p, radial, U, V)
            Wx = dx(W, M, p); Wz = dy(W, M, p)
            R = Ring(n + 1, p)
            WxC, s, X, Y = to_cart(R, Wx, M)
            WzC, _, _, _ = to_cart(R, Wz, M)
            # B ~ W_z (X,Y,0) + (-Y,X,0) - R W_R e_z   (multiplied by R; same direction field)
            B = [(R.mul(WzC, X) - Y) % p, (R.mul(WzC, Y) + X) % p, (-R.mul(s, WxC)) % p]
            d = dims(B, R, n)
            d.update(p=p, L=n + 1, J_nullity_via_formula1=4 * (n + 1) - 1 + d['dimV'], V_minus_W=d['dimV'] - d['dimW3'],
                     hess=[int(W[2, 0]) * 2 % p, int(W[1, 1]), int(W[0, 2]) * 2 % p], sec=round(time.time() - t, 1))
            print(json.dumps(d), flush=True)
