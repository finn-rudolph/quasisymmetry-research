"""Referee check of X63 (3)-(4), (1), (2), (6) and the derivative identity behind (11).

Independent of the lane's check.py: no frame rotation at an evaluation point. Every quantity is written globally
in the parallel (Bishop) frame of polys/README.md as a rational function of K, g, Q_j and conjugates, and
differentiated with the level-2 derivation of polys/ring.py. Then C3 (polys/C3.txt) is compared with
kappa^4 (Lambda' + 2 u q Im(conj(sigma) sigma') - P).

Run from the repository root:
    taskset -c 16-19 ~/Code/lanes/.venv/bin/python -B swarm/X63/review/check_balance.py
"""
from pathlib import Path
import sys

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "attach" / "polys"))
from ring import V, d, load  # noqa: E402

I = sp.I
K, Kb, g, gb, u0, ub0 = (V[n] for n in ("K0", "Kb0", "g0", "gb0", "u0", "ub0"))
Q, Qb = V["Q0"], V["Qb0"]
h, hFF, omF, omG = (V[n] for n in ("hF", "hFF", "omF", "omG"))
P = load()


def real(z, zc):
    return (z + zc) / 2


def imag(z, zc):
    return (z - zc) / (2 * I)


def lau(e):
    """Replace u0, ub0 by 1/K, 1/Kb and bring to a canonical rational form."""
    return sp.cancel(sp.together(sp.expand(e).subs({u0: 1 / K, ub0: 1 / Kb})))


def zero(e, tag):
    r = lau(e)
    assert r == 0, (tag, r)
    print(f"ok  {tag}")


# Frenet-frame quantities as global functions on the jet (Bishop frame).
u = u0 * ub0                      # kappa^-2
pq, pqb = g * u0, gb * ub0        # p + i q = g / K (weight 0)
p, q = real(pq, pqb), imag(pq, pqb)
sig, sigb = 2 * Q * Kb * u0, 2 * Qb * K * ub0   # sigma = 2 Q conj(K)/K, Frenet component of M e
ell, n = real(sig, sigb), imag(sig, sigb)
R = sig * sigb
c = imag(Kb * g, K * gb)         # omega_0 = W_0 / 4 = Im(conj(K) g)

# (1): kinematics of level 2
x = p - ell
tau = q - n
zero(d(K) * u0 - (x + I * tau), "(1) K'/K = x + i tau with x = p - ell, tau = q - n")
zero(d(p) - (h - p**2 + q**2 - 2 * q * n), "(1) p' = h - p^2 + q^2 - 2 q n")
zero(d(q) - (-2 * q * (p - ell)), "(1) q' = -2 q (p - ell)")
zero(d(c), "omega_0 constant")
zero(q - c * u, "q = omega_0 u")

# (2): sigma = -i (zeta' - K(zeta)) / (2u), zeta = p/c + i u, K(zeta) = h/c - c zeta^2
zeta = p / c + I * u
Kil = h / c - c * zeta**2
zero(sig - (-I) * (d(zeta) - Kil) / (2 * u), "(2) sigma = -i (zeta' - K(zeta)) / (2u)")
E = R + 1 / (4 * u)
zero(2 * u * d(E) - (2 * u * d(R) + x), "2 u E' = 2 u R' + x")

# (3)-(4): the level-3 balance against C3
Lam = 2 * u * d(R) + x + 5 * u * p * R
area_rate = imag(sigb * d(sig), sig * d(sigb))          # Im(conj(sigma) sigma')
U = p**2 + q**2 - 4 * q * n
Vf = 2 * h * p - 4 * p * q * n + 4 * q**2 * ell
src = (hFF + omF * U + omG * Vf
       - u * R * (-6 * h + 15 * p**2 - q**2 - 12 * p * ell + 4 * q * n)
       - 4 * h - 5 * p**2 - 3 * q**2 + 3 * p * ell + 16 * q * n)
kap4 = (K * Kb) ** 2
zero(P["C3"] - kap4 * (d(Lam) + 2 * u * q * area_rate - src), "(3)-(4) C3 = kappa^4 (Lambda' + 2uq Im(conj(s) s') - P)")

# X60 (9) in the lane's variables: U = U_0, V = V_0
zero(U - (p**2 - 3 * q**2 + 4 * q * tau), "U = X60's U_0")
zero(Vf - (2 * h * p + 4 * p * q * tau + 2 * q * d(q)), "V = X60's V_0")

# (6): along a path, 2 u q Im(conj(sigma) sigma') = (c/2) Im(conj(b) b'), b = zeta' - K(zeta)
b = d(zeta) - Kil
bc = -2 * I * u * sigb            # conj(b) = conj(2 i u sigma)
zero(b - 2 * I * u * sig, "b = zeta' - K = 2 i u sigma")
zero(2 * u * q * area_rate - (c / 2) * imag(bc * d(b), b * d(bc)), "(6) work along a path = (c/2) Im(conj(b) b')")

# Derivative identity behind (11). S = M/r, in the parallel frame S v = s conj(v), s = Q/|Q|.
# <S v, v> = Re(s conj(v)^2). With T = g (x) g - h k (x) k and C = 2r Id - nabla S:
#   d/ds <S, T> = -<C, T>.
rho = sp.Symbol("rho", positive=True)        # rho = |Q|, r = 2 rho
def dd(e):
    """Level-2 derivation extended to rho with rho' = (Q' Qb + Q Qb')/(2 rho)."""
    return d(e) + sp.diff(e, rho) * (V["Q1"] * Qb + Q * V["Qb1"]) / (2 * rho)
s, sb = Q / rho, Qb / rho
def form(a, ab, v, vb):
    """<A v, v> for A v = a conj(v): Re(conj(v) a conj(v))."""
    return real(a * vb**2, ab * v**2)
lhs = dd(form(s, sb, g, gb) - h * form(s, sb, K, Kb))
r = 2 * rho
ds, dsb = dd(s), dd(sb)
def Cform(v, vb):
    return 2 * r * v * vb - form(ds, dsb, v, vb)
rhs = -(Cform(g, gb) - h * Cform(K, Kb))
res = sp.expand(lhs - rhs)
res = sp.simplify(res.subs(Q * Qb, rho**2).subs(Qb, rho**2 / Q))
assert res == 0, res
print("ok  (11) d/ds <S, g(x)g - h k(x)k> = -<2r Id - nabla S, g(x)g - h k(x)k>")

print("all identities hold")
