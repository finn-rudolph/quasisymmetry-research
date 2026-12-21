from upoly import *
import numpy as np
F = Fr
def solve_p4(red):
    """red: rref rows (MP) with monomials I2^4..I2, I4, b30 (+ const).  Returns residual polys in I2 and gcd."""
    E = {}
    for r in red:
        for k in (1, 2, 3, 4):
            key = (("I2", k),)
            if r.d.get(key) == 1 and all(not (kk and kk[0][0] == "I2" and kk != key) for kk in r.d):
                E[k] = (r.d.get((), F(0)), r.d.get((("I4", 1),), F(0)), r.d.get((("b30", 1),), F(0)))
    assert set(E) == {1, 2, 3, 4}, E.keys()
    c4, p4, q4 = E[4]; c3, p3, q3 = E[3]
    det = p4 * q3 - p3 * q4
    r4 = [-c4, 0, 0, 0, F(-1)]; r3 = [-c3, 0, 0, F(-1)]
    I4 = pscale(padd(pscale(r4, q3), pscale(r3, -q4)), 1 / det)
    b30 = pscale(padd(pscale(r3, p4), pscale(r4, -p3)), 1 / det)
    res = []
    for k in (1, 2):
        c, p, q = E[k]
        mono = [F(0)] * k + [F(1)]
        res.append(padd(padd([c], mono), padd(pscale(I4, p), pscale(b30, q))))
    g = pgcd(res[0], res[1])
    return E, I4, b30, res, g
