"""The c = d sub-branch: C3|_{c=d} = c2(t,e) r^2 + c1(e) r + c0(t,e) (coefficients printed by curv_cd_branch.py).
It vanishes identically in r only where c1 = c2 = 0 (one value of e^2, then t); check c0 there (mod 65537)."""
p = 65537


def chk(label, c0, c1, c2):
    A, B = c1
    C, D, E = c2
    F, G, H, I, J = c0
    s0 = -B * pow(A, -1, p) % p
    den = (C * s0 + D) % p
    assert den
    t = -E * pow(den, -1, p) % p
    r0 = (F * t * s0 * s0 + G * t * s0 + H * t + I * s0 + J) % p
    print(label, ': c1 = c2 = 0 at e^2 =', s0, ', t =', t, '; c0 there =', r0,
          '(nonzero: C3|_{c=d} is never identically zero in r)' if r0 else '(ZERO)')


chk('seed-64', (64513, 34331, 2448, 64750, 36672), (49705, 43480), (57345, 21875, 12591))
chk('control', (64513, 52430, 7867, 37274, 42994), (42599, 23593), (57345, 13113, 58985))
