"""M134 check 5: M35's g is M26's W, symbolically at a general point of the line (all jets free).

M26 defines G := B.grad F and W := B.(grad F x grad G). M35 Sec. 0 states g := W/(2 k b^6) with
    (1 + a^2) g = 2 k' a - 4 h^2 a - 4 h a (P~_0 + l_0) - 2 a a' P~_0 - 8 K q + a^2 (4 a P~_0^2 + 4 K P~_0 + 2 a P~_1),
so at a = 0: g = -8 K q. Here W is computed in real Cartesian coordinates on the line (y = z = 0) from M35's engine
coefficients (gauge c_1 = 1, b = 1 at the point), with the first x-derivatives built here as in c4, and compared with
2 k g. If it holds, Theorem A_p's original hypothesis W(x0) != 0 (with F'(x0) != 0) is equivalent to q(x0) != 0."""
import sys, os
from fractions import Fraction
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M35'))
from pline import make_base, LineSystem, fq

B = make_base()
L = LineSystem(B, verbose=False, verify=True)
for n in (1, 2, 3):
    L.solve(n)
Z, red = B.zero, B.red

def realify(coeffs, maxdeg):
    """sum c_pq w^p wbar^q -> real and imaginary parts as {(i, j): poly} in (y, z), total degree <= maxdeg"""
    R, I = {}, {}
    for (p, q), (cr, ci) in coeffs.items():
        if p + q > maxdeg:
            continue
        c = {(0, 0): (Fraction(1), Fraction(0))}
        for s in [1] * p + [-1] * q:           # multiply by y + s i z
            out = {}
            for (i, j), (a, b) in c.items():
                for (di, dj, fr, fi) in ((1, 0, 1, 0), (0, 1, 0, s)):
                    k = (i + di, j + dj)
                    o = out.get(k, (Fraction(0), Fraction(0)))
                    out[k] = (o[0] + a * fr - b * fi, o[1] + a * fi + b * fr)
            c = out
        for k, (wr, wi) in c.items():
            R[k] = R.get(k, Z) + cr * fq(wr) - ci * fq(wi)
            I[k] = I.get(k, Z) + ci * fq(wr) + cr * fq(wi)
    return {k: red(v) for k, v in R.items()}, {k: red(v) for k, v in I.items()}

def parts(S, maxdeg):
    c0, c1 = {}, {}
    for (p, q), v in S.c.items():
        c0[(p, q)] = (v.re, v.im)
        gre, gim = B.k0 * S.d, B.h0 * (p - q - S.e)
        dre, dim = B.D(v.re), B.D(v.im)
        c1[(p, q)] = (red(dre + gre * v.re - gim * v.im), red(dim + gre * v.im + gim * v.re))
    return realify(c0, maxdeg), realify(c1, maxdeg)

def mul(f, g, N):
    out = {}
    for (a1, b1), v1 in f.items():
        for (a2, b2), v2 in g.items():
            if a1 + b1 + a2 + b2 <= N:
                k = (a1 + a2, b1 + b2)
                out[k] = out.get(k, Z) + v1 * v2
    return {k: red(v) for k, v in out.items()}

def add(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = out.get(k, Z) + v
    return out

dy = lambda f: {(i - 1, j): v * i for (i, j), v in f.items() if i >= 1}
dz = lambda f: {(i, j - 1): v * j for (i, j), v in f.items() if j >= 1}
at0 = lambda f: f.get((0, 0), Z)

((By, Bz), (By1, Bz1)) = parts(L.beta, 3)
((Bx, _), (Bx1, _)) = parts(L.bx, 3)
# F and its x-derivative, to normal degree 2
F = add(mul(Bx, Bx, 2), mul(By, By, 2), mul(Bz, Bz, 2))
F1 = add(*(mul(u, v, 2) for u, v in ((Bx, Bx1), (By, By1), (Bz, Bz1))))
F1 = {k: v * 2 for k, v in F1.items()}
# G = B.grad F to normal degree 1 (needs d_x F to degree 1, d_y F, d_z F to degree 1)
G = add(mul(Bx, F1, 1), mul(By, dy(F), 1), mul(Bz, dz(F), 1))
# on the line: grad F = (F_x, F_y, F_z) at (0, 0); grad G likewise; d_x G on the line = 0 (G odd, so G = 0 on l)
gF = (at0(F1), at0(dy(F)), at0(dz(F)))
gG = (Z, at0(dy(G)), at0(dz(G)))
Bl = (at0(Bx), at0(By), at0(Bz))
cr = (gF[1] * gG[2] - gF[2] * gG[1], gF[2] * gG[0] - gF[0] * gG[2], gF[0] * gG[1] - gF[1] * gG[0])
W = red(Bl[0] * cr[0] + Bl[1] * cr[1] + Bl[2] * cr[2])
v = B.var
K, k1, h, a, a1, q, P0, P1, l0, Q = v('K0'), v('k1'), v('h0'), v('a0'), v('a1'), v('q0'), v('P0'), v('P1'), v('l0'), B.Qv
k = B.k0
g = red(Q * (2 * k1 * a - 4 * h * h * a - 4 * h * a * (P0 + l0) - 2 * a * a1 * P0 - 8 * K * q
             + a * a * (4 * a * P0 * P0 + 4 * K * P0 + 2 * a * P1)))
ok = B.iszero(W - 2 * k * g)
print('checks on the line: grad F parallel to e_x:', B.iszero(gF[1]) and B.iszero(gF[2]), '; B perp e_x:', B.iszero(Bl[0]))
print('W = B.(grad F x grad G) equals 2 k g (b = 1), all jets free:', ok)
ctl = not B.iszero(W - 2 * k * g - q)
print('control (W - 2kg - q != 0):', ctl)
print('M35 g = M26 W/(2 k b^6):', 'ALL OK' if ok and ctl else 'FAILED')
raise SystemExit(0 if ok and ctl else 3)
