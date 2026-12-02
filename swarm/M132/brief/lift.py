"""M132 brief writer: does the p = 13 census candidate lift 13-adically (Hensel), or is it a mod-13 artifact?

Conditions F_j = X^j Xi_4 (j = 2, 4, ..., JMAX) at the Fix point k = 1 by Hurwitz series (hurwitz.py) computed mod
13^e. Step: given x with F(x) = 0 mod 13^e, the lifts x + 13^e y satisfy F = 0 mod 13^(e+1) iff
F(x)/13^e + J(x) y = 0 mod 13, with J(x) mod 13 from F(x + 13^e e_i) - F(x) (first order; valid since e >= 1).
Prints rank J and whether the linear system is consistent; continues with one solution while it is.
Usage: python lift.py GAM BET RHO hF hFF omF lFF lGG [--jmax 30] [--steps 3]
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hurwitz

args = sys.argv[1:]
jmax, steps = 30, 3
if '--jmax' in args:
    i = args.index('--jmax'); jmax = int(args[i + 1]); args = args[:i] + args[i + 2:]
if '--steps' in args:
    i = args.index('--steps'); steps = int(args[i + 1]); args = args[:i] + args[i + 2:]
x = [int(a) for a in args]
p = 13
I = 5                      # census choice: min(sqrt(-1) mod 13) = 5
assert (I * I + 1) % p == 0


def sqrt_m1(mod):
    r = I
    q = p
    while q < mod:
        q *= p
        # Newton: r <- r - (r^2 + 1)/(2r)
        r = (r - (r * r + 1) * pow(2 * r, -1, q)) % q
    return r % mod


def F(xv, mod):
    fld = hurwitz.Field(mod, sqrt_m1(mod))
    H = hurwitz.conditions(fld, xv[0], xv[1], xv[2], xv[3:], jmax)
    return [H[j] % mod for j in range(2, jmax + 1, 2)], [H[j] % mod for j in range(1, jmax + 1, 2)]


def rank_solve(A, b, q):
    """Solve A y = b over F_q (q prime) by Gaussian elimination; return (rank, solution or None)."""
    m, n = len(A), len(A[0])
    M = [row[:] + [bb] for row, bb in zip(A, b)]
    piv, r = [], 0
    for c in range(n):
        pr = next((i for i in range(r, m) if M[i][c] % q), None)
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = pow(M[r][c], -1, q)
        M[r] = [v * inv % q for v in M[r]]
        for i in range(m):
            if i != r and M[i][c] % q:
                f = M[i][c]
                M[i] = [(vi - f * vr) % q for vi, vr in zip(M[i], M[r])]
        piv.append(c); r += 1
    consistent = all(M[i][n] % q == 0 for i in range(r, m))
    if not consistent:
        return r, None
    y = [0] * n
    for i, c in enumerate(piv):
        y[c] = M[i][n]
    return r, y


mod = p
F0, odd = F(x, mod)
print('mod 13: even conditions j = 2..%d: %s; odd: all zero %s' % (jmax, F0, all(v == 0 for v in odd)))
assert all(v == 0 for v in F0)
for e in range(1, steps + 1):
    mod_next = mod * p
    Fx, _ = F(x, mod_next)
    cols = []
    for i in range(8):
        xi = x[:]
        xi[i] = (xi[i] + mod) % mod_next
        Fi, _ = F(xi, mod_next)
        cols.append([((a - b) // mod) % p for a, b in zip(Fi, Fx)])
    A = [[cols[i][r] for i in range(8)] for r in range(len(Fx))]
    rhs = [(-(v // mod)) % p for v in Fx]
    rk, y = rank_solve(A, rhs, p)
    print('step %d (13^%d -> 13^%d): rank J = %d of 8 (rows %d); F(x)/13^%d = %s; consistent: %s'
          % (e, e, e + 1, rk, len(A), e, [v // mod for v in Fx], y is not None), flush=True)
    if y is None:
        print('NO LIFT to 13^%d: the point is not the reduction of a 13-adic solution of the conditions j <= %d'
              % (e + 1, jmax))
        break
    x = [(xv + mod * yv) % mod_next for xv, yv in zip(x, y)]
    mod = mod_next
    print('  lifted point mod 13^%d: %s' % (e + 1, x))


def ratrec(a, m):
    """Rational reconstruction: a = r/s mod m with |r|, |s| <= sqrt(m/2), or None."""
    import math
    bound = math.isqrt(m // 2)
    r0, r1, s0, s1 = m, a % m, 0, 1
    while r1 > bound:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
    if s1 == 0 or abs(s1) > bound or math.gcd(r1, abs(s1)) != 1:
        return None
    return (r1, s1) if s1 > 0 else (-r1, -s1)


names = ('gam', 'bet', 'rho', 'hF', 'hFF', 'omF', 'lFF', 'lGG')
print('rational reconstruction mod 13^%d:' % (round(__import__("math").log(mod, 13))))
for nm, v in zip(names, x):
    print('  %s = %s' % (nm, ratrec(v, mod)))
