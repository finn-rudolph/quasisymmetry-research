"""
Tests of the level-3 / level-4 equations (code/level4.py).

(a) Exact helically symmetric field chi = z + eps I_1(k r) sin(phi - k z): the constants hF, omF, omG, hFF,
    lFF, lFG, lGG, hFFF are fitted from part of the equations; the remaining equations must then hold
    (level 2: Im hF = 0; level 3: nothing left; level 4: 3 real redundant equations).
(b) Candidate family Q = 0, K = alpha e^{i Om s} + beta e^{-i Om s}: passes level 3 with omF = 4, omG = 0,
    hFF = 5 hF.  Level 4 decides.

Run: python3 code/test_level4.py
"""
import numpy as np
from scipy.special import iv
from scipy.optimize import brentq
import level4
from level4 import compute, names

d = compute(3, verbose=False)
NEW = ('hFFF', 'lFF', 'lFG', 'lGG')


def lin_solve(residuals, envs, unknowns):
    """residuals: list of P, affine in the unknown constants; envs: list of env dicts (without the unknowns).
    Returns least-squares solution, residual norm, and rhs norm."""
    rows, rhs = [], []
    for env in envs:
        for p in residuals:
            p0 = p
            coefs = []
            for nm in unknowns:
                coefs.append(p.coeff(nm, 1))
                p0 = p0.coeff(nm, 0)
                assert p.degree_in(nm) <= 1
            a = [cf.ev(env) for cf in coefs]
            b0 = -p0.ev(env)
            rows.append([x.real for x in a]); rhs.append(b0.real)
            rows.append([x.imag for x in a]); rhs.append(b0.imag)
    A, b = np.array(rows), np.array(rhs)
    x, *_ = np.linalg.lstsq(A, b, rcond=None)
    return x, np.linalg.norm(A @ x - b), np.linalg.norm(b), np.linalg.matrix_rank(A, tol=1e-9)


def base_env(K, g, Qjets):
    env = {'K0': K, 'Kb0': np.conj(K), 'g0': g, 'gb0': np.conj(g), 'u0': 1 / K, 'ub0': 1 / np.conj(K)}
    for j, q in enumerate(Qjets):
        env[f'Q{j}'] = q
        env[f'Qb{j}'] = np.conj(q)
    return env


# ------------------------------------------------------------------ (a) helical exact solution
eps, k = 0.6, 1.0
I1 = lambda x: iv(1, x)
r0 = brentq(lambda r: eps * I1(k * r) * (1 + k * k * r * r) - k * r * r, 1e-6, 0.5)
cc = np.sqrt(1 + k * k * r0 * r0)
kappa, tau = r0 * k * k / cc ** 2, k / cc ** 2
Bax = np.array([0.0, eps / r0 * I1(k * r0), 1 - eps * k * I1(k * r0)])
b = np.linalg.norm(Bax)
T = np.array([0, k * r0, 1.0]) / cc; n = np.array([-1.0, 0, 0]); m = np.cross(T, n); g0 = np.array([r0, 0, 0.0])


def chi_exact(x):
    r = np.hypot(x[0], x[1]); phi = np.arctan2(x[1], x[0])
    return (x[2] + eps * I1(k * r) * np.sin(phi - k * x[2])) / b


rng = np.random.default_rng(1)
pts = np.array([0.10 * np.sqrt(rng.uniform()) * np.exp(1j * rng.uniform(0, 2 * np.pi)) for _ in range(500)])
DEG = 10
basis = [(i, dd - i) for dd in range(DEG + 1) for i in range(dd + 1)]
A = np.array([[zz ** i * np.conj(zz) ** j for (i, j) in basis] for zz in pts])
vals = np.array([chi_exact(g0 + zz.real * n + zz.imag * m) for zz in pts])
coef = dict(zip(basis, np.linalg.lstsq(A, vals.astype(complex), rcond=None)[0]))
Q0, C0, O0 = 2 * coef[(0, 2)], 2 * coef[(0, 3)], 2 * coef[(0, 4)]
Kv = kappa + 0j
gv = 1j * tau * kappa + 2 * kappa * Q0                      # g = K' + 2 Kb Q at s = 0
hFv = (1j * tau * gv + 2 * np.conj(gv) * Q0) / Kv           # level 2: g' + 2 gb Q = hF K, g' = i tau g
print("(a) helical: hF = %.8f %+.2e i   (Omega = %.6f)" % (hFv.real, hFv.imag, np.sqrt(-hFv.real)))
assert abs(hFv.imag) < 1e-10 and hFv.real < 0
env = base_env(Kv, gv, [(2j * tau) ** j * Q0 for j in range(6)])
env['hF'] = hFv.real
# level 3: omF, omG from c = Kb^2 C0 ; hFF from C3 = 0
cres = d['c'] - level4.P.const(1) * level4.P.var('cval')
env['cval'] = np.conj(Kv) ** 2 * C0
x, rn, bn, rk = lin_solve([cres], [env], ['omF', 'omG'])
env['omF'], env['omG'] = x
print("    level 3: omF = %.8f omG = %.3e  (residual %.1e)" % (x[0], x[1], rn))
x, rn, bn, rk = lin_solve([d['C3']], [env], ['hFF'])
env['hFF'] = x[0]
print("    level 3: hFF = %.8f (C3 residual %.1e; C3 is real: fits exactly)" % (x[0], rn))
# level 4: lFF, lFG, lGG from O = O0 and w11 = 0 ; hFFF and 3 redundant real equations from e03, e12
ores = d['O'] - level4.P.var('oval')
env['oval'] = O0
x, rn, bn, rk = lin_solve([ores, d['w11'], d['e03'], d['e12']], [env], ['hFFF', 'lFF', 'lFG', 'lGG'])
print("    level 4: (hFFF, lFF, lFG, lGG) =", np.round(x, 6))
print("    level 4: 8 real equations, 4 constants, rank %d: residual %.2e (rhs norm %.2e)" % (rk, rn, bn))
assert rn < 1e-6 * max(1, bn)
print("    helical exact solution satisfies levels 2-4: OK")

# ------------------------------------------------------------------ (b) candidate family Q = 0
Om, al, be = 1.0, 0.7, 0.25 + 0.1j
envs = []
for s in np.linspace(0.1, 2.9, 7):
    Kv = al * np.exp(1j * Om * s) + be * np.exp(-1j * Om * s)
    gv = 1j * Om * (al * np.exp(1j * Om * s) - be * np.exp(-1j * Om * s))
    e = base_env(Kv, gv, [0j] * 6)
    e.update(hF=-Om ** 2, omF=4.0, omG=0.0, hFF=-5 * Om ** 2)
    envs.append(e)
print("\n(b) candidate Q=0, K = al e^{i Om s} + be e^{-i Om s}:")
print("    level 3: max |C3| over samples = %.2e" % max(abs(d['C3'].ev(e)) for e in envs))
x, rn, bn, rk = lin_solve([d['w11'], d['e03'], d['e12']], envs, list(NEW))
print("    level 4: least-squares constants (hFFF, lFF, lFG, lGG) =", np.round(x, 6))
print("    level 4: residual norm %.3e  (rhs norm %.3e, rank %d)" % (rn, bn, rk))
print("    => the candidate family", "PASSES" if rn < 1e-8 * max(1, bn) else "FAILS", "level 4")
# the same with be = 0 (helix, Killing): must pass
envs0 = []
for s in np.linspace(0.1, 2.9, 7):
    Kv = al * np.exp(1j * Om * s); gv = 1j * Om * Kv
    e = base_env(Kv, gv, [0j] * 6); e.update(hF=-Om ** 2, omF=4.0, omG=0.0, hFF=-5 * Om ** 2); envs0.append(e)
x, rn, bn, rk = lin_solve([d['w11'], d['e03'], d['e12']], envs0, list(NEW))
print("    control (be = 0, helix): constants", np.round(x, 6), " residual %.2e" % rn)
