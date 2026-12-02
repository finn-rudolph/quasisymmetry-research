"""
Numerical validation of nearaxis.build against an exact helically symmetric vacuum field
    chi = z + eps * I_1(k r) * sin(phi - k z)        (harmonic; u = d_z + k d_phi is a Killing field, u.grad chi = 1)
whose magnetic axis is a circular helix.  We
  (1) locate the axis, build the Frenet frame, normalise |B| = 1 on the axis;
  (2) fit the exact chi, F, G, H on the normal plane at s = 0 by polynomials in (z, zb);
  (3) read off Q, C, O (harmonic multipoles of chi), build all s-jets from helical symmetry
      (K = kappa e^{i tau s}, Q = Q0 e^{2 i tau s}, C = C0 e^{3 i tau s}, O = O0 e^{4 i tau s});
  (4) compare the series F, G, H produced by nearaxis.build(3) with the fitted exact ones.
Run:  python3 test_helical.py        (a few seconds)
"""
import numpy as np
from scipy.special import iv
from scipy.optimize import brentq
import dalg, nearaxis
from nearaxis import build, raw_rule

eps, k = 0.6, 1.0


def I1(x): return iv(1, x)
def I1p(x): return iv(0, x) - iv(1, x) / x


def Bcomp(r, xi):
    Br = eps * k * I1p(k * r) * np.sin(xi)
    Bp = eps / r * I1(k * r) * np.cos(xi)
    Bz = 1 - eps * k * I1(k * r) * np.cos(xi)
    return Br, Bp, Bz


def Ffun(r, xi):
    Br, Bp, Bz = Bcomp(r, xi)
    return Br ** 2 + Bp ** 2 + Bz ** 2


def fd(f, x, h):
    return (-f(x - 3 * h) + 9 * f(x - 2 * h) - 45 * f(x - h) + 45 * f(x + h) - 9 * f(x + 2 * h) + f(x + 3 * h)) / (60 * h)


def Bapply(f):
    """B(f) for a helically symmetric function f(r, xi)"""
    def g(r, xi):
        Br, Bp, Bz = Bcomp(r, xi)
        fr = fd(lambda t: f(t, xi), r, 2e-3)
        fx = fd(lambda t: f(r, t), xi, 2e-3)
        return Br * fr + (Bp / r - k * Bz) * fx
    return g


Gfun = Bapply(Ffun)
Hfun = Bapply(Gfun)

# axis: xi = 0, eps I1(kr)(1+k^2 r^2) = k r^2
r0 = brentq(lambda r: eps * I1(k * r) * (1 + k * k * r * r) - k * r * r, 1e-6, 0.5)
c = np.sqrt(1 + k * k * r0 * r0)
kappa, tau = r0 * k * k / c ** 2, k / c ** 2
b = np.sqrt(Ffun(r0, 0.0))
print(f"axis radius r0={r0:.6f}  kappa={kappa:.6f} tau={tau:.6f}  |B| on axis b={b:.6f}")
T = np.array([0, k * r0, 1.0]) / c
n = np.array([-1.0, 0, 0])
m = np.cross(T, n)
g0 = np.array([r0, 0, 0.0])


def cyl(x):
    r = np.hypot(x[0], x[1]); phi = np.arctan2(x[1], x[0])
    return r, phi - k * x[2], x[2]


def chi_exact(x):
    r, xi, z = cyl(x)
    return (z + eps * I1(k * r) * np.sin(xi)) / b


# sample points in the normal plane at s = 0
rng = np.random.default_rng(1)
rad = 0.10
pts = []
for _ in range(400):
    a = rng.uniform(0, 2 * np.pi); rr = rad * np.sqrt(rng.uniform(0, 1))
    pts.append(rr * np.exp(1j * a))
pts = np.array(pts)
DEG = 9
basis = [(i, j) for d in range(DEG + 1) for i in range(d + 1) for j in [d - i]]
A = np.array([[zz ** i * np.conj(zz) ** j for (i, j) in basis] for zz in pts])


def fit(fun):
    vals = np.array([fun(g0 + zz.real * n + zz.imag * m) for zz in pts])
    coef, *_ = np.linalg.lstsq(A, vals.astype(complex), rcond=None)
    return {ij: cf for ij, cf in zip(basis, coef)}


cchi = fit(chi_exact)
cF = fit(lambda x: Ffun(*cyl(x)[:2]) / b ** 2)
cG = fit(lambda x: Gfun(*cyl(x)[:2]) / b ** 3)
cH = fit(lambda x: Hfun(*cyl(x)[:2]) / b ** 4)
print("degree-1 part of chi (must vanish):", abs(cchi[(1, 0)]), abs(cchi[(0, 1)]))
print("z zb coefficient of chi_2 (must vanish):", abs(cchi[(1, 1)]))
Q0, C0, O0 = 2 * cchi[(0, 2)], 2 * cchi[(0, 3)], 2 * cchi[(0, 4)]
print("Q0 =", Q0, " C0 =", C0, " O0 =", O0)

env = {}
for j in range(8):
    env[f'K{j}'] = (1j * tau) ** j * kappa
    env[f'Kb{j}'] = np.conj(env[f'K{j}'])
    for nm, v0, mult in (('Q', Q0, 2), ('C', C0, 3), ('O', O0, 4)):
        env[f'{nm}{j}'] = (mult * 1j * tau) ** j * v0
        env[f'{nm}b{j}'] = np.conj(env[f'{nm}{j}'])

dalg.set_derivation(raw_rule)
N = 3
res = build(N)
worst = 0
for name, ser, ex in (('F', res['F'], cF), ('G', res['G'], cG), ('H', res['H'], cH)):
    for d in range(1, N + 1):
        for i in range(d + 1):
            jj = d - i
            pred = ser.get(i, jj).ev(env)
            err = abs(pred - ex[(i, jj)])
            worst = max(worst, err / (1 + abs(pred)))
            print(f"{name} coeff z^{i} zb^{jj}: engine {pred:.8f}  exact-fit {ex[(i, jj)]:.8f}  |diff| {err:.2e}")
# chi_3, chi_4 non-harmonic parts
ch = res['chit']
for (i, jj) in ((2, 1), (3, 1), (2, 2)):
    pred = ch.get(i, jj).ev(env)
    print(f"chi coeff z^{i} zb^{jj}: engine {pred:.8f} exact-fit {cchi[(i, jj)]:.8f} |diff| {abs(pred - cchi[(i, jj)]):.2e}")
print("worst relative discrepancy in F, G, H coefficients:", worst)
assert worst < 2e-4
print("TEST PASSED")
