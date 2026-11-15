"""Check of Lemma C1 (ridge junk, second generation), exact mod p, normal form B0 = e_z, u0 = (a,0,1):
psi = l^n, l = H13 x + H23 y;  k = (0, (psi_y, -psi_x, 0));  response  dchi_{n+1} = 0,
du_n = z phi' H hp - phi'' hp [ z (ht.H x_perp) + z^2 |h|^2 / 2 ] - phi' (hp.H x_perp) e_z,  phi = psi' (as a function of l).
Claims: (i) (k, response) solves the linearised equations of levels n, n+1 at any 3-jet in Z_3;
        (ii) Delta[ delta(u.grad F) ]_{n-2} = -(1/2) W0 |h|^2 z n(n-1)(n-2) l^(n-3)  +  P_{n-2}(x, y).
usage: ridge_check.py [n] [seed]"""
import sys
import numpy as np
from gen21 import *

n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
p = P
rng = np.random.default_rng(seed)
S3 = Stage(3, p)
a = int(rng.integers(2, p))
X3 = random_jet(S3, 3, rng, level1=(np.array([0, 0, 1]), np.array([a, 0, 1])))
S = Stage(n + 2, p)
R = S.R
Xb = lift(S3, X3, S)
chi, u = S.fields(Xb)
hs = hess(R, chi)
H = np.array([[hs[i][j][0] for j in range(3)] for i in range(3)])
h13, h23 = int(H[0][2]), int(H[1][2])
h2 = (h13 * h13 + h23 * h23) % p
bd = base_data(S3, X3)
W0 = bd['W0']


def mono(e):
    v = R.zero(); v[R.idx[e]] = 1; return v


x, y, z = mono((1, 0, 0)), mono((0, 1, 0)), mono((0, 0, 1))


def powr(f, m):
    out = R.zero(); out[0] = 1
    for _ in range(m):
        out = R.mul(out, f)
    return out


def sc(c, f):
    return (int(c) % p) * f % p


l = R.red(sc(h13, x) + sc(h23, y))
fall = lambda m: 1 if m == 0 else np.prod([n - i for i in range(m)], dtype=object)      # n(n-1)...(n-m+1)
ph1 = sc(int(fall(1)) % p, powr(l, n - 1))        # phi'   (derivative of l^n wrt l)
ph2 = sc(int(fall(2)) % p, powr(l, n - 2))
ph3 = sc(int(fall(3)) % p, powr(l, n - 3))
hp = np.array([h23, (-h13) % p, 0])               # h-perp
ht = np.array([h13, h23, 0])
k_u = [sc(hp[i], ph1) for i in range(3)]          # (psi_y, -psi_x, 0) = phi'(l) hp
Hhp = H @ hp % p
Hx = [R.red(sc(H[i][0], x) + sc(H[i][1], y) + sc(H[i][2], z)) for i in range(3)]
Hxp = [R.red(sc(H[i][0], x) + sc(H[i][1], y)) for i in range(3)]
htHxp = R.red(sum(sc(ht[i], Hxp[i]) for i in range(3)))
hpHxp = R.red(sum(sc(hp[i], Hxp[i]) for i in range(3)))
i2 = pow(2, p - 2, p)
brack = R.red(R.mul(z, htHxp) + sc(h2 * i2, R.mul(z, z)))
du = []
for i in range(3):
    t = R.red(sc(Hhp[i], R.mul(z, ph1)) - sc(hp[i], R.mul(ph2, brack)))
    if i == 2:
        t = R.red(t - R.mul(ph1, hpHxp))
    du.append(t)
dchi = R.zero()
# (i) linearised equations at levels n and n+1
v = S.pack(dchi, [R.red(k_u[i] + du[i]) for i in range(3)])
r = S.jacobian(Xb) @ v % p
print('n', n, ' linearised residual at levels n, n+1 zero:', not np.any(r[(S.rowlev == n) | (S.rowlev == n + 1)]),
      ' (level n+2 residual nonzero:', bool(np.any(r[S.rowlev == n + 2])), ')')
# (ii) delta(u.grad F) = du.grad F + 2 u.grad(B.grad dchi)
B = grad(R, chi); F = dot(R, B, B); gF = grad(R, F)
dtot = [R.red(k_u[i] + du[i]) for i in range(3)]
duF = dot(R, dtot, gF)
dPhi = deg_part(R, lap(R, duF), n - 2)
pred = sc((-W0 * h2 % p) * i2 % p, R.mul(z, ph3))
predn = deg_part(R, pred, n - 2)
diff = (dPhi - predn) % p
zdep = [j for j, m in enumerate(hom(n - 2)) if m[2] > 0]
print(' W0 =', W0, ' z-dependent part of dPhi_{n-2} equals -(1/2) W0 |h|^2 z phi\'\'\'(l):', not np.any(diff[zdep]),
      ' (z-free remainder nonzero:', bool(np.any(diff)), ')')
