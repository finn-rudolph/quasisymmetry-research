"""
Exploration for Section 8.3, item 2(b) of result.md (not used in any proof; floating point).

The linearisation of levels <= 4 at a circle with constant data (an axisymmetric, hyperbolic Killing jet:
K = 1, Q = Q0 = c1/2 + i W/8, g = 2 Q0, hF = 4|Q0|^2, constants solved from the level-3 and level-4 equations) is a
constant-coefficient system; at the frequency nu it is a 6 x 2 complex matrix M(nu) (rows: C3, w11, e03, conj(e03), e12,
conj(e12); columns: the amplitudes of dQ and of conj(dQ) at exp(i nu s); dK, dg from the linearised (L2)).
code/nbhd_symbol.py, item (4), predicts a degeneracy at top order at nu = +-1/W when c1 = 0.  The program scans real nu
and prints the smallest values of sigma_2(M)/nu^4 (second singular value):
  * for c1 = 0 there is a sharp dip near nu = 0.97/W (about 9e-5 for W = 0.1 and 3e-5 for W = 0.05, against 4e-2..9e-2
    for sigma_1), but the rank does not drop at real nu for the constants tried;
  * for c1 = 0.02 or for W = 0.3 there is no dip.
So at circles with W != 0 the linearised system is nearly degenerate at the frequencies +-kappa^2/W: this is why
Theorem 13(b) has a logarithmic condition.
Run: python3 code/resonance_scan.py        (about 2 minutes)
"""
import numpy as np
import dalg
from dalg import P
import level4
from fractions import Fraction as Fr

d4 = level4.compute(3, verbose=False)
polys = {'C3': d4['C3'], 'w11': d4['w11'], 'e03': d4['e03'], 'e12': d4['e12']}
dalg.INV_PAIRS[:] = [('K0', 'u0'), ('Kb0', 'ub0')]

def pdiff(p, v):
    out = P()
    k = 1
    while True:
        cf = p.coeff(v, k)
        if cf.is_zero() and k > p.degree_in(v):
            break
        if not cf.is_zero():
            out = out + cf * P.const(Fr(k)) * (P.var(v) ** (k - 1) if k > 1 else P.const(Fr(1)))
        k += 1
    return out

def conjP(p):
    class CM(dict):
        pairs = {'K0': 'Kb0', 'Kb0': 'K0', 'u0': 'ub0', 'ub0': 'u0', 'g0': 'gb0', 'gb0': 'g0'}
        def get(self, v, default=None):
            if v in self.pairs: return self.pairs[v]
            if v[:2] == 'Qb' and v[2:].isdigit(): return 'Q' + v[2:]
            if v[0] == 'Q' and v[1:].isdigit(): return 'Qb' + v[1:]
            return v
    return p.conj(CM())

eqs = {'C3': polys['C3'], 'w11': polys['w11'], 'e03': polys['e03'], 'e03c': conjP(polys['e03']), 'e12': polys['e12'], 'e12c': conjP(polys['e12'])}
fieldvars = ['K0', 'Kb0', 'u0', 'ub0', 'g0', 'gb0'] + ['Q%d' % j for j in range(6)] + ['Qb%d' % j for j in range(6)]
derivs = {nm: {v: pdiff(p, v) for v in fieldvars if v in p.vars()} for nm, p in eqs.items()}
print("derivatives ready", flush=True)

def background(Q0, omF, omG, seed=0):
    rng = np.random.default_rng(seed)
    env = {'I': 1j, 'K0': 1.0, 'Kb0': 1.0, 'u0': 1.0, 'ub0': 1.0, 'g0': 2 * Q0, 'gb0': 2 * np.conj(Q0),
           'hF': 4 * abs(Q0) ** 2, 'omF': omF, 'omG': omG}
    for j in range(6):
        env['Q%d' % j] = Q0 if j == 0 else 0.0
        env['Qb%d' % j] = np.conj(Q0) if j == 0 else 0.0
    # hFF from C3 = 0 (affine)
    e0 = dict(env, hFF=0.0, hFFF=0.0, lFF=0.0, lFG=0.0, lGG=0.0)
    c0 = polys['C3'].ev(e0)
    c1 = polys['C3'].ev(dict(e0, hFF=1.0)) - c0
    env['hFF'] = float(np.real(-c0 / c1))
    # level 4: 5 real equations affine in (hFFF, lFF, lFG, lGG)
    names = ['hFFF', 'lFF', 'lFG', 'lGG']
    def vec(en):
        w = polys['w11'].ev(en); a = polys['e03'].ev(en); b = polys['e12'].ev(en)
        return np.array([np.real(w), np.imag(w), np.real(a), np.imag(a), np.real(b), np.imag(b)])
    base = dict(env, hFFF=0.0, lFF=0.0, lFG=0.0, lGG=0.0)
    v0 = vec(base)
    A = np.array([vec(dict(base, **{n: 1.0})) - v0 for n in names]).T
    sol, res, rk, sv = np.linalg.lstsq(A, -v0, rcond=None)
    ns = np.linalg.svd(A)[2][rk:]                 # null space
    sol = sol + sum(rng.normal() * n for n in ns)
    for n, x in zip(names, sol): env[n] = float(x)
    r = vec(env)
    return env, np.max(np.abs(r)), rk, abs(polys['C3'].ev(env))

def Mmat(env, nu):
    Q0 = env['Q0']; hF = env['hF']; g0 = env['g0']
    # (L2) linearised: unknown amplitudes at exp(i nu s): a (dK), ab (dKb), ga (dg), gab (dgb); forcing qp (dQ), p (dQb)
    # i nu a = ga - 2 Q0 ab - 2 qp ;  i nu ab = gab - 2 conj(Q0) a - 2 p
    # i nu ga = hF a - 2 Q0 gab - 2 conj(g0) qp ;  i nu gab = hF ab - 2 conj(Q0) ga - 2 g0 p
    A4 = np.array([[1j * nu, 2 * Q0, -1, 0],
                   [2 * np.conj(Q0), 1j * nu, 0, -1],
                   [-hF, 0, 1j * nu, 2 * Q0],
                   [0, -hF, 2 * np.conj(Q0), 1j * nu]])
    rhs = np.array([[-2, 0], [0, -2], [-2 * np.conj(g0), 0], [0, -2 * g0]])
    sol = np.linalg.solve(A4, rhs)             # columns: response to qp, p
    rows = []
    for nm in ('C3', 'w11', 'e03', 'e03c', 'e12', 'e12c'):
        row = np.zeros(2, dtype=complex)
        for v, dp in derivs[nm].items():
            val = dp.ev(env)
            if v == 'K0': row += val * sol[0]
            elif v == 'Kb0': row += val * sol[1]
            elif v == 'u0': row += -val * sol[0]          # d(1/K) = -dK at K = 1
            elif v == 'ub0': row += -val * sol[1]
            elif v == 'g0': row += val * sol[2]
            elif v == 'gb0': row += val * sol[3]
            elif v[:2] == 'Qb': row += val * (1j * nu) ** int(v[2:]) * np.array([0, 1])
            else: row += val * (1j * nu) ** int(v[1:]) * np.array([1, 0])
        rows.append(row)
    return np.array(rows), np.linalg.det(A4)

for (c1, W) in ((0.0, 0.1), (0.0, 0.05), (0.02, 0.1), (0.0, 0.3)):
    Q0 = c1 / 2 + 1j * W / 8
    env, res, rk, rc3 = background(Q0, omF=0.7, omG=-0.4, seed=1)
    print("c1 = %.2f, W = %.2f: background residuals %.1e, %.1e (rank of level-4 system %d);  predicted top-order resonance at nu = +-%.1f" % (c1, W, res, rc3, rk, 1 / W))
    best = []
    for nu in np.concatenate([np.arange(2, 60) * 1.0, -np.arange(2, 60) * 1.0, np.linspace(1 / W - 2, 1 / W + 2, 81), -np.linspace(1 / W - 2, 1 / W + 2, 81)]):
        M, dt = Mmat(env, nu)
        sv = np.linalg.svd(M, compute_uv=False)
        best.append((sv[1] / (1 + abs(nu)) ** 4, nu, sv[0] / (1 + abs(nu)) ** 4))
    best.sort()
    print("   smallest normalised second singular values (sigma_2/nu^4, nu, sigma_1/nu^4):", ["(%.2e, %.2f, %.2e)" % b for b in best[:4]])

print("--- fine scan near the dip (c1 = 0, W = 0.1), different sextupole/octupole constants")
for (omF, omG, seed) in ((0.7, -0.4, 1), (0.7, -0.4, 2), (-1.3, 0.9, 3), (0.0, 0.0, 4)):
    env, res, rk, rc3 = background(1j * 0.1 / 8, omF=omF, omG=omG, seed=seed)
    nus = np.linspace(9.0, 10.5, 3001)
    s2 = []
    for nu in nus:
        M, dt = Mmat(env, nu)
        sv = np.linalg.svd(M, compute_uv=False)
        s2.append(sv[1] / nu ** 4)
    s2 = np.array(s2)
    i = int(np.argmin(s2))
    # locate a complex root of a 2x2 minor near the dip by Newton on det of the two largest rows
    def minor(z):
        M, dt = Mmat(env, z)
        return [np.linalg.det(M[[a, b]]) for a in range(6) for b in range(a + 1, 6)]
    print("  omF=%.1f omG=%.1f seed=%d: min sigma_2/nu^4 = %.3e at nu = %.4f (neighbours %.3e, %.3e); max |2x2 minor|/nu^8 there = %.2e" % (
        omF, omG, seed, s2[i], nus[i], s2[max(i - 1, 0)], s2[min(i + 1, len(nus) - 1)], max(abs(m) for m in minor(nus[i])) / nus[i] ** 8))
