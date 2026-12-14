"""Exact (sympy) check of the algebra of Proposition 8 (proof.md, section 8).

phi = sum a_{p-q} w^p wbar^q/(p! q!) solves d dbar phi = phi (k = 2). a_0 = 0 (zero of phi at the origin).
b_m stands for conj(a_m). Q_{m,n} = a_m b_n - a_{-n} b_{-m}.
E_{pq} = d^p dbar^q (N_2 + 2 N_1 - N_{-2} - 2 N_{-1})(0), N_n = |phi_n|^2, from the Leibniz rule.

1. The equations E_pq = 0, p + q <= 4, written through Q (polynomial identities in a, b).
2. With c = Q11, kappa = Q21, rho = Q31 they give the Gram entries of the proof.
3. Any three vectors V_n = (a_n, b_{-n}) in C^2 have a singular Gram matrix (identity in a, b).
4. The two determinants with the entries of step 2, and the elimination.
"""
import sympy as sp
from math import comb

D = 6
a = {m: sp.Symbol(f"a{m}" if m >= 0 else f"am{-m}") for m in range(-D, D + 1)}
b = {m: sp.Symbol(f"b{m}" if m >= 0 else f"bm{-m}") for m in range(-D, D + 1)}
a[0] = sp.Integer(0)
b[0] = sp.Integer(0)


def Q(m, n):
    return a[m] * b[n] - a[-n] * b[-m]


def E(p, q):
    tot = 0
    for n, wt in ((2, 1), (1, 2), (-2, -1), (-1, -2)):
        for i in range(p + 1):
            for j in range(q + 1):
                tot += wt * comb(p, i) * comb(q, j) * a[n + i - j] * b[n + (q - j) - (p - i)]
    return sp.expand(tot)


ids = {
    "E00 = Q22 + 2 Q11": E(0, 0) - (Q(2, 2) + 2 * Q(1, 1)),
    "E10 = Q32 + 3 Q21": E(1, 0) - (Q(3, 2) + 3 * Q(2, 1)),
    "E11 = Q33 + 4 Q22 + 5 Q11": E(1, 1) - (Q(3, 3) + 4 * Q(2, 2) + 5 * Q(1, 1)),
    "E20 = Q42 + 4 Q31": E(2, 0) - (Q(4, 2) + 4 * Q(3, 1)),
    "E21 = Q43 + 5 Q32 + 9 Q21": E(2, 1) - (Q(4, 3) + 5 * Q(3, 2) + 9 * Q(2, 1)),
    "E22 = Q44 + 6 Q33 + 14 Q22 + 14 Q11": E(2, 2) - (Q(4, 4) + 6 * Q(3, 3) + 14 * Q(2, 2) + 14 * Q(1, 1)),
}
print("1. equations through Q (difference must be 0):")
for k, v in ids.items():
    print(f"   {k}:  {sp.expand(v)}")

print("2. solved: Q22 = -2c, Q32 = -3 kappa, Q33 = 3c, Q42 = -4 rho, Q43 = 6 kappa, Q44 = -4c")
c, kr, ki, rr, ri = sp.symbols("c kr ki rr ri", real=True)
kap = kr + sp.I * ki
rho = rr + sp.I * ri
Q22 = -2 * c
Q32 = -3 * kap
Q33 = sp.expand(-4 * Q22 - 5 * c)
Q42 = -4 * rho
Q43 = sp.expand(-5 * Q32 - 9 * kap)
Q44 = sp.expand(-6 * Q33 - 14 * Q22 - 14 * c)
print(f"   Q33 = {Q33}, Q43 = {sp.factor(Q43)}, Q44 = {Q44}")


def gram3(idx):
    V = [sp.Matrix([a[n], b[-n]]) for n in idx]
    Vc = [sp.Matrix([b[n], a[-n]]) for n in idx]  # conjugates
    G = sp.Matrix(3, 3, lambda i, j: V[i][0] * Vc[j][0] - V[i][1] * Vc[j][1])
    ok = all(sp.expand(G[i, j] - Q(idx[i], idx[j])) == 0 for i in range(3) for j in range(3))
    return ok, sp.expand(G.det())


print("3. Gram matrices of V_n = (a_n, conj a_{-n}): entries equal Q, determinant identically 0:")
for idx in ((1, 2, 3), (2, 3, 4)):
    ok, d = gram3(idx)
    print(f"   indices {idx}: entries are Q: {ok}; det = {d}")

G1 = sp.Matrix([[c, sp.conjugate(kap), sp.conjugate(rho)], [kap, Q22, sp.conjugate(Q32)], [rho, Q32, Q33]])
G2 = sp.Matrix([[Q22, sp.conjugate(Q32), sp.conjugate(Q42)], [Q32, Q33, sp.conjugate(Q43)], [Q42, Q43, Q44]])
d1 = sp.expand(G1.det())
d2 = sp.expand(G2.det())
print("4. determinants with the entries of step 2:")
print(f"   det1 = {d1}")
print(f"   det2 = {d2}")
comb_ = sp.factor(sp.expand(d2 + 24 * d1))
print(f"   det2 + 24 det1 = {comb_}")
print(f"   imaginary parts: {sp.im(d1)}, {sp.im(d2)}")
print("   so det1 = det2 = 0 forces c (2 c^2 + 3 |kappa|^2) = 0, that is c = 0")
# sharper form: with Q44 free, det2 = 0 and det1 = 0 give Q44 = -24 c
q = sp.Symbol("q", real=True)
G2q = sp.Matrix([[Q22, sp.conjugate(Q32), sp.conjugate(Q42)], [Q32, Q33, sp.conjugate(Q43)], [Q42, Q43, q]])
sol = sp.solve(sp.expand(G2q.det() + 24 * d1), q)
print(f"   with Q44 free: det2 + 24 det1 = 0 gives Q44 = {[sp.factor(s) for s in sol]}")
