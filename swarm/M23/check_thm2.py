"""Machine check of the displayed formulas: Theorem 2 (Q2 in quadrupole variables) and Lemma 1 (D1_perp = G x1)."""
from flint import fmpq
from engine2 import Engine2
E = Engine2()
g = E.g
E.setB(); E.first_order()
c2, Q2 = E.level(2)
L, k0, k1, nu = g['L'], g['k0'], g['k1'], g['nu']
P, P1, P2, T, T1, T2 = g['P0'], g['P1'], g['P2'], g['T0'], g['T1'], g['T2']
b20, b11, b02 = g['b20'], g['b11'], g['b02']
R = E.red
w = R(k1 * L); a2 = L * L; a4 = a2 * a2; kap2 = k0 * k0
Th = (P * P + T * T) / 2
Th1 = P * P1 + T * T1
Th2 = P * P2 + P1 * P1 + T * T2 + T1 * T1
f = fmpq
F = (f(8, 3) * Th2 + f(4, 3) * w * (Th1 + 2 * P * Th) - f(20, 3) * P * Th1 - f(8, 3) * P * P * Th
     + (f(16, 3) * nu * nu * a4 + f(4, 3) * nu * nu - 8 * nu * a2 * T) * Th + f(4, 3) * nu * a2 * (P1 * T - P * T1) - 4 * nu * T
     + f(2, 3) * kap2 * (P1 - 2 * P * P + w * P + w * w) - f(1, 3) * nu * nu * kap2 + f(2, 3) * nu * nu * a2
     + b20 * (-f(4, 3) * nu * nu * a2 + f(2, 3) * nu * nu * kap2 - f(4, 3) * kap2 * (w - P) ** 2 + f(16, 3) * nu * T)
     + b02 * (f(2, 3) * nu * nu * a2 - f(4, 3) * nu * nu * kap2 + f(2, 3) * kap2 * (w - P) ** 2 - f(8, 3) * nu * T)
     + b11 * (-4 * nu * a2 * P - 4 * (w - P) * T - 2 * nu * kap2 * (w - P)))
print('Theorem 2 formula == engine Q2:', R(F - Q2).is_zero())
# Lemma 1: D1 = F1 + nu T(V1), normal part = G V1 with G = [[-P,-T],[-T,P]], tangential part -u
D1 = E.D(1)
V1 = E.V[1]
GX = R(-P * V1[0] - T * V1[1]); GY = R(-T * V1[0] + P * V1[1])
print('Lemma 1: D1_n == (G x1)_n:', R(D1[0] - GX).is_zero(), ' D1_b == (G x1)_b:', R(D1[1] - GY).is_zero(),
      ' D1_t == -u:', R(D1[2] + E.u).is_zero())
