"""M132: quadratic 13-adic Newton lift of the p = 13 candidate (brief item 4) on the square system
F = (X^2 Xi_4, X^4 Xi_4, ..., X^16 Xi_4) at the Fix point k = 1, unknowns (gam, bet, rho, hF, hFF, omF, lFF, lGG).
J mod 13^e by finite differences at modulus 13^(2e). Then checks the further even orders j <= JCHK at the final
precision (they are not used by the lift).
Usage: python newton.py [TARGET_EXP=1024] [JCHK=40] [start point 8 ints mod p (default the candidate)]
Environment: NEWTON_P=<prime = 1 mod 4> (default 13); NEWTON_TWIST=1 for a point of the twisted census chart
(gam = sqrt(nu) g, bet = sqrt(nu) b; then the lift is done on the F_p-rational twisted state, see twist_test.py).
Writes lane/lift_p13_<TARGET>.json: {'p':13,'e':TARGET,'x':[...], 'names':[...]}.
"""
import json, sys, time
sys.set_int_max_str_digits(0)
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hz

import os
from sympy import sqrt_mod as _sqm
p = int(os.environ.get('NEWTON_P', '13'))
I0 = int(_sqm(-1, p)); I0 = min(I0, p - I0)
TW = os.environ.get('NEWTON_TWIST') == '1'
NU = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)
args = sys.argv[1:]
TARGET = int(args[0]) if args else 1024
JCHK = int(args[1]) if len(args) > 1 else 40
x = [int(a) for a in args[2:10]] if len(args) >= 10 else [4, 4, 9, 2, 2, 6, 1, 8]
ROWS = list(range(2, 17, 2))
mdl = hz.Model()


def F(xv, e, N=16):
    M = p ** e
    I = hz.sqrt_m1(p, e, I0)
    if not TW:
        xi, _ = mdl.run(hz.fix_state(xv[0], xv[1], xv[2], I, M), xv[3:], N, M, I)
        return xi
    g, b, rho, c = xv[0], xv[1], xv[2], xv[3:]
    nu = NU
    st = [1, nu, nu * I * g % M, -nu * nu * I * g % M, I * b % M, -nu * nu * I * b % M, rho % M, nu * nu * rho % M, 0]
    ct = [nu * c[0] % M, nu * c[1] % M, c[2], c[3], c[4] * pow(nu, -1, M) % M]
    xi, _ = mdl.run(st, ct, N, M, I)
    return xi


def solve_mod(A, b, M):
    """A (n x n) invertible mod p, solve A y = b mod M = p^e."""
    n = len(A)
    T = [row[:] + [bb] for row, bb in zip(A, b)]
    for c in range(n):
        pr = next(i for i in range(c, n) if T[i][c] % p)
        T[c], T[pr] = T[pr], T[c]
        inv = pow(T[c][c], -1, M)
        T[c] = [v * inv % M for v in T[c]]
        for i in range(n):
            if i != c and T[i][c]:
                f = T[i][c]
                T[i] = [(vi - f * vc) % M for vi, vc in zip(T[i], T[c])]
    return [T[i][n] for i in range(n)]


t0 = time.time()
xi = F(x, 1)
assert all(xi[j] == 0 for j in ROWS), xi
e = 1
while e < TARGET:
    e2 = min(2 * e, TARGET)
    M2, Me = p ** e2, p ** e
    Fx = F(x, e2)
    fx = [Fx[j] for j in ROWS]
    assert all(v % Me == 0 for v in fx)
    cols = []
    for i in range(8):
        xi_ = x[:]
        xi_[i] = (xi_[i] + Me) % M2
        Fi = F(xi_, e2)
        cols.append([((Fi[j] - Fx[j]) // Me) % Me for j in ROWS])
    A = [[cols[i][r] for i in range(8)] for r in range(8)]
    if e == 1:
        import flint
        print('rank J mod 13 (rows j = 2..16):', flint.nmod_mat(A, p).rank(), flush=True)
    rhs = [(-(v // Me)) % Me for v in fx]
    y = solve_mod(A, rhs, Me)
    x = [(xv + Me * yv) % M2 for xv, yv in zip(x, y)]
    e = e2
    print('lifted to 13^%d (%.1fs)' % (e, time.time() - t0), flush=True)
# check
Fx = F(x, e, JCHK)
vals = []
for j in range(JCHK + 1):
    v, k = Fx[j] % p ** e, 0
    if v == 0:
        k = e
    else:
        while v % p == 0:
            v //= p; k += 1
    vals.append(k)
print('valuations of X^j Xi_4, j = 0..%d, at precision %d:' % (JCHK, e), vals)
names = ['gam', 'bet', 'rho', 'hF', 'hFF', 'omF', 'lFF', 'lGG']
out = HERE / ('lift_p%d%s_%d.json' % (p, '_tw' if TW else '', e))
out.write_text(json.dumps({'p': p, 'e': e, 'I0': I0, 'twist_nu': NU if TW else 0, 'x': [str(v) for v in x], 'names': names,
                           'valuations': vals}))
print('wrote', out, '(%.1fs)' % (time.time() - t0))
