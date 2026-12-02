"""
Floating-point check of the first-order step used in Theorems 9-12 (result.md, Section 7f); not part of a proof.

At a circle (K = k0, Q = 0, G = gamma) with constants that satisfy the background relations (the parts of order 0 of
E1, E2, E3 and J = 0), the linearisation of  D0(I3) = 0, E1 = conj(E1) = E2 = conj(E2) = 0, E3 = 0  at the frequency nu is
a 6 x 2 complex matrix L(nu) acting on the amplitudes (A, conj B) of K1.  By Proposition 7.12(b) it has rank 2 unless
a_G = 0 and Q_nu(Gamma^2 a_F^2) = 0.  The program takes random real parameters, solves the background relations for
three of the constants, and prints the smallest second singular value of L(nu) over nu = 1/2, 1, 3/2, ..., 40
(normalised by nu^4); then it does the same at an exceptional point (a_G = 0, Q_4 = 0, exceptional d_FG, d_GG, h_FFF),
where the rank drops exactly at nu = 4.
Run: python3 code/first_order_rank.py        (10 s)
"""
import io
import contextlib
import numpy as np

src = open(__file__.replace('first_order_rank.py', 'thin_tube4.py')).read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index("import os\nimport pickle\npickle.dump")])
rows = {'C3': (cA, cB)}
bgp = {}
for nm in ('E1', 'E1c', 'E2', 'E2c', 'E3'):
    z, (rA, rB) = circle(E[nm])
    rows[nm] = (rA, rB)
    bgp[nm] = z
consts = ['dFG', 'dGG', 'aFFF', 'aFF', 'eta']


def env_of(par, cst, nuv=1.0):
    en = dict(I=1j, k0=par['k0'], k0i=1 / par['k0'], gr=par['gr'], Gm=par['Gm'], aF=par['aF'], aG=par['aG'], nu=nuv)
    en.update(cst)
    return en


def solve_background(par, rng):
    # the background relations are affine in the five constants: solve them (least squares + random null vector)
    def vec(cst):
        en = env_of(par, cst)
        out = []
        for nm in ('E1', 'E2', 'E3'):
            v = complex(bgp[nm].ev(en))
            out += [v.real, v.imag]
        return np.array(out)
    zero = {c_: 0.0 for c_ in consts}
    v0 = vec(zero)
    A = np.array([vec(dict(zero, **{c_: 1.0})) - v0 for c_ in consts]).T
    sol, _, rk, _ = np.linalg.lstsq(A, -v0, rcond=None)
    ns = np.linalg.svd(A)[2][rk:]
    sol = sol + sum(rng.normal() * n_ for n_ in ns)
    cst = dict(zip(consts, sol))
    return cst, np.max(np.abs(vec(cst))), rk


def sigma2(par, cst, nuv):
    en = env_of(par, cst, nuv)
    Mx = np.array([[complex(rows[nm][0].ev(en)), complex(rows[nm][1].ev(en))] for nm in ('C3', 'E1', 'E1c', 'E2', 'E2c', 'E3')])
    sv = np.linalg.svd(Mx, compute_uv=False)
    return sv[1] / nuv ** 4, sv[0] / nuv ** 4


rng = np.random.default_rng(5)
worst = 1e9
for trial in range(6):
    par = dict(k0=1.0, gr=rng.normal() * 0.5, Gm=0.5 + rng.random(), aF=rng.normal(), aG=rng.normal() if trial < 4 else 0.0)
    cst, res, rk = solve_background(par, rng)
    vals = [(sigma2(par, cst, x)[0], x) for x in np.arange(1, 81) / 2.0]
    m = min(vals)
    worst = min(worst, m[0])
    print("random point %d (aG = %+.2f, aF = %+.2f): background residual %.0e (rank %d);  min over nu of sigma_2/nu^4 = %.2e at nu = %.1f" % (
        trial, par['aG'], par['aF'], res, rk, m[0], m[1]))
    assert res < 1e-9 and m[0] > 1e-4
# exceptional point: aG = 0, k0 = 1, nu = 4, y = Gm^2 aF^2 a root of Q_4
k0v, Gmv, grv, n0 = 1.0, 0.8, -0.3, 4.0
y = (-(64 * n0 ** 2 - 16 * n0 ** 4) + np.sqrt((64 * n0 ** 2 - 16 * n0 ** 4) ** 2 - 4 * 384 * n0 ** 6)) / (2 * 384)
aFv = np.sqrt(y) / Gmv
Dx = -1.5 * aFv * n0 ** 2 + n0 ** 4 / (32 * Gmv * (Gmv * aFv))
par = dict(k0=k0v, gr=grv, Gm=Gmv, aF=aFv, aG=0.0)
cst = dict(dGG=Dx / Gmv ** 2, dFG=-Dx * grv / Gmv ** 2, aFFF=3 * aFv ** 2 * (grv ** 2 + Gmv ** 2), aFF=0.3, eta=-0.2)
vals = [(sigma2(par, cst, x)[0], x) for x in np.arange(1, 81) / 2.0]
m = min(vals)
print("exceptional point (aG = 0, Q_4(Gm^2 aF^2) = 0): min sigma_2/nu^4 = %.1e at nu = %.1f; next smallest %.2e" % (m[0], m[1], sorted(vals)[1][0]))
assert m[1] == 4.0 and m[0] < 1e-10 and sorted(vals)[1][0] > 1e-4
print("OK")
