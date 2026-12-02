"""M132: the Killing conditions and simple state quantities at the 13-adic lift (lift_p13_512.json).
Prints 13-adic valuations (512 = zero to working precision)."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hz
L = json.loads((HERE / 'lift_p13_512.json').read_text())
e = L['e']; M = 13 ** e
x = [int(v) for v in L['x']]
gam, bet, rho = x[:3]; c = x[3:]
I = hz.sqrt_m1(13, e, 5)
mdl = hz.Model()
xi, A = mdl.run(hz.fix_state(gam, bet, rho, I, M), c, 4, M, I)
def v(a):
    a %= M
    if a == 0: return e
    k = 0
    while a % 13 == 0: a //= 13; k += 1
    return k
K, Kb, g, gb, Q, Qb, Q1, Qb1, J = A[:9]
hF = c[0]
print('KC1 = hF + gam^2 - 4 bet gam:', v(hF + gam * gam - 4 * bet * gam))
print('KC2 = rho + 2 bet gam - 4 bet^2:', v(rho + 2 * bet * gam - 4 * bet * bet))
print("KC3 = Q Q'' - Q'^2:", v(Q[0] * Q[2] - Q[1] ** 2))
print("KC4 = J':", v(J[1]))
print("derivatives of J (orders 0..4):", [v(a) for a in J[:5]])
print("K' :", v(K[1]), " g':", v(g[1]), " Q'':", v(Q[2]), " K K-bar derivs:", [v(a) for a in
      [sum(__import__('math').comb(n, j) * K[j] * Kb[n - j] for j in range(n + 1)) for n in range(5)]])
