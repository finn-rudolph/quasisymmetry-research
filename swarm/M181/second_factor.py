"""M181: second factor of the degree-21 coefficient at an isodynamic join with A != 0.

Run from the repository root:  swarm/sw run M181 swarm/M181/second_factor.py

Part A. X155 determinant.md (20) for general A: the slow system in (Z0, Z1, w, r), dot = T/I',
    Z0' = Z1 + G w + (pi - F mu) Z0,   Z1' = G r - F mu Z1,
    w'  = r + bs Z0 + (pi - F bs) w,   r'  = -mu Z1 + F mu r,
with F = F_*, G = calG, mu = A m/I', pi = p_u/I', bs = b_s/I'.  Output Z0.  With F = eps*phi, G = eps*Gam
(independent functions of I; this covers every order j' >= j of calG) the observability determinant is
    eps^2 * ( 3 Gam'^2 - 2 Gam Gam'' - (2 pi' + pi^2) Gam^2 ) + O(eps^3).
Part B. Exact criterion: the determinant vanishes identically iff a Riccati identity holds (necessary and sufficient
for a one-dimensional unobservable subbundle when G != 0); checked as a polynomial identity
    det = -G^2 * ( 2 Lam' - Lam^2 + 2 Lam nu + 4 mu G ),  Lam = G'/G + nu + 2 F mu,  nu = pi - F (bs + mu).
Part C. Degenerate leading term: with gam = |Gam|^(-1/2), 3 Gam'^2 - 2 Gam Gam'' = 4 gam'' / gam^5, and with
pi = (log b^2)' the equation 4 gam'' = (2 pi' + pi^2) gam has the solutions gam = b (c1 + c2 int b^-2 dI).
Part D. Join identities: on an isodynamic join g = eta t, hence p_u = 2 eta t = T log b^2 and
S^ = S + eta q/(1+eta) = -2 t (1+eta).
Exit 3 if a check fails.
"""
import sys
import sympy as sp

I, eps = sp.symbols('I eps')
fn = lambda name: sp.Function(name)(I)
phi, Gam, mu, pi, bs = fn('phi'), fn('Gam'), fn('mu'), fn('pi'), fn('bs')
ok = True


def obs_det(F, G):
    Mx = sp.Matrix([[pi - F * mu, 1, G, 0],
                    [0, -F * mu, 0, G],
                    [bs, 0, pi - F * bs, 1],
                    [0, -mu, 0, F * mu]])
    rows = [sp.Matrix([[1, 0, 0, 0]])]
    for _ in range(3):
        c = rows[-1]
        rows.append(sp.diff(c, I) + c * Mx)
    return sp.Matrix.vstack(*rows).det(method='berkowitz')


# Part A
det = sp.expand(obs_det(eps * phi, eps * Gam))
lead = sp.expand(det.coeff(eps, 2))
expect = 3 * sp.diff(Gam, I)**2 - 2 * Gam * sp.diff(Gam, I, 2) - (2 * sp.diff(pi, I) + pi**2) * Gam**2
a_ok = sp.expand(det.coeff(eps, 0)) == 0 and sp.expand(det.coeff(eps, 1)) == 0 and sp.expand(lead - expect) == 0
print("A: det = eps^2 (3 G'^2 - 2 G G'' - (2 pi' + pi^2) G^2) + O(eps^3):", a_ok)
ok &= a_ok

# Part B
F, G = fn('F'), fn('G')
det_exact = obs_det(F, G)
nu = pi - F * (bs + mu)
Lam = sp.diff(G, I) / G + nu + 2 * F * mu
ric = 2 * sp.diff(Lam, I) - Lam**2 + 2 * Lam * nu + 4 * mu * G
b_ok = sp.simplify(sp.expand(det_exact + G**2 * ric)) == 0
print("B: det = -G^2 (2 Lam' - Lam^2 + 2 Lam nu + 4 mu G):", b_ok)
ok &= b_ok

# Part C
gam, b = fn('gam'), fn('b')
Gg = gam**-2
c1 = sp.simplify(3 * sp.diff(Gg, I)**2 - 2 * Gg * sp.diff(Gg, I, 2) - 4 * sp.diff(gam, I, 2) / gam**5) == 0
pib = sp.diff(sp.log(b**2), I)
tau = fn('tau')                       # tau' = b^-2
k1, k2 = sp.symbols('k1 k2')
sol = b * (k1 + k2 * tau)
res = 4 * sp.diff(sol, I, 2) - (2 * sp.diff(pib, I) + pib**2) * sol
res = res.subs(sp.Derivative(tau, (I, 2)), sp.diff(b**-2, I)).subs(sp.Derivative(tau, I), b**-2)
c2 = sp.simplify(res) == 0
print("C: 3G'^2-2GG'' = 4 gam''/gam^5:", c1, "; gam = b(k1 + k2 int b^-2) solves 4 gam'' = (2pi'+pi^2) gam:", c2)
ok &= c1 and c2

# Part D
eta, t = sp.symbols('eta t')
g = eta * t
q = -g - t
S = q - t
Shat = S + eta * q / (1 + eta)
d_ok = sp.simplify(Shat + 2 * t * (1 + eta)) == 0
print("D: on an isodynamic join S^ = -2 t (1+eta):", d_ok)
ok &= d_ok
if not ok:
    print("a check failed"); sys.exit(3)
print("all checks passed")
