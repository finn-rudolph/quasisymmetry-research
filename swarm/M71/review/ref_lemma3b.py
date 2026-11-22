"""Referee check of M71 theorem.md Sec. 3, the hand proof of M25 Lemma 3 (b) (sympy, symbolic; own code).

The 3-jet of chi at x0 = 0 with c_1(0) = 1: Re[w + lambda0 x w + (nu/2) x^2 w - (nu/8)|w|^2 w + c3 w^3], lambda0 = k0 + i h0,
nu = lambda' + lambda^2 = (k1 + k0^2 - h0^2) + i (h1 + 2 k0 h0). Checks every displayed line of the proof:
grad F(0) = 2 k0 e_x; G_x(0) = 0; G_y(0), G_z(0) as displayed; W(0) = -2 k0 G_z; u(0) = (0, 1, -G_y/G_z); a0 = G_y/G_z;
g0 = -G_z; hence (b). Also: the 3-jet is exactly harmonic, and the c_1 it encodes has c_1'(0) = lambda0, c_1''(0) = nu.
Usage: python swarm/M71/review/ref_lemma3b.py
"""
from sympy import symbols, I, re, im, expand, simplify, diff, Rational, Matrix, conjugate

x, y, z = symbols('x y z', real=True)
k0, h0, k1, h1, cr, ci = symbols('k0 h0 k1 h1 cr ci', real=True)
w = y + I * z
lam0 = k0 + I * h0
nu = (k1 + k0 ** 2 - h0 ** 2) + I * (h1 + 2 * k0 * h0)
c3 = cr + I * ci
chi = expand(re(expand(w + lam0 * x * w + nu / 2 * x ** 2 * w - nu / 8 * (y ** 2 + z ** 2) * w + c3 * w ** 3)))
ok = []


def chk(name, cond):
    ok.append(bool(cond))
    print(('PASS ' if cond else 'FAIL ') + name)


chk('3-jet harmonic', expand(diff(chi, x, 2) + diff(chi, y, 2) + diff(chi, z, 2)) == 0)
at0 = {x: 0, y: 0, z: 0}
B = [diff(chi, v) for v in (x, y, z)]
chk('B(0) = e_y', [b.subs(at0) for b in B] == [0, 1, 0])
F = expand(sum(b ** 2 for b in B))
gF = [diff(F, v) for v in (x, y, z)]
chk('grad F(0) = 2 k0 e_x', [expand(g.subs(at0)) for g in gF] == [2 * k0, 0, 0])
G = expand(sum(b * g for b, g in zip(B, gF)))
gG = [expand(diff(G, v).subs(at0)) for v in (x, y, z)]
Gy = Rational(5, 2) * k0 ** 2 + Rational(3, 2) * h0 ** 2 - Rational(3, 2) * k1 + 12 * cr
Gz = -3 * k0 * h0 + h1 / 2 - 12 * ci
chk('G_x(0) = 0', gG[0] == 0)
chk('G_y(0) = (5/2)k0^2 + (3/2)h0^2 - (3/2)k1 + 12 Re c3', expand(gG[1] - Gy) == 0)
chk('G_z(0) = -3 k0 h0 + h1/2 - 12 Im c3', expand(gG[2] - Gz) == 0)
N0 = Matrix([2 * k0, 0, 0]).cross(Matrix(gG))
W0 = expand(N0.dot(Matrix([0, 1, 0])))
chk('W(0) = -2 k0 G_z', expand(W0 + 2 * k0 * Gz) == 0)
u0 = N0 / W0
chk('u(0) = (0, 1, -G_y/G_z)', simplify(u0[0]) == 0 and simplify(u0[1] - 1) == 0 and simplify(u0[2] + Gy / Gz) == 0)
a0 = simplify(0 * u0[1] - 1 * u0[2])                    # a = B_z u_y - B_y u_z
g0 = simplify(W0 / (2 * k0))                            # W = 2 k g b^6, b = 1
chk('a0 = G_y/G_z, g0 = -G_z', simplify(a0 - Gy / Gz) == 0 and simplify(g0 + Gz) == 0)
# (b): 24 gamma_3 = (-5k^2 - 3h^2 + 3k' - 2 g a) + i (2 g - 6 k h + h'), gamma_3(0) = c3 at c_1(0) = 1
reb = -5 * k0 ** 2 - 3 * h0 ** 2 + 3 * k1 - 2 * g0 * a0
imb = 2 * g0 - 6 * k0 * h0 + h1
chk('Lemma 3 (b): 24 Re c3 = -5k^2 - 3h^2 + 3k\' - 2 g a', simplify(24 * cr - reb) == 0)
chk('Lemma 3 (b): 24 Im c3 = 2g - 6kh + h\'', simplify(24 * ci - imb) == 0)
# negative control
chk('control (-5 -> -4) fails', simplify(24 * cr - (reb + k0 ** 2)) != 0)
# Lemma 3 (a) at 0: V00 = F_x (G_y + i G_z)(0) = -2 g0 k0 (a0 + i)
V00 = 2 * k0 * (gG[1] + I * gG[2])
chk('Lemma 3 (a): V00 = -2 g0 k0 (a0 + i)', simplify(expand(V00 + 2 * g0 * k0 * (a0 + I))) == 0)
print('ALL OK' if all(ok) else 'FAILED', '(%d checks)' % len(ok))
