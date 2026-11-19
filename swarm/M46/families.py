"""M46: the boundary components of V(B-tops) in P(B), B = (2,4,1,3,2), as explicit families over the parameters
p = (h0, g0, s0), in the chart nr2 = 1 (S1 = s1/nr2^2, S2 = s2/nr2^4, N3 = nr3/nr2^3, I2 = ni2/nr2^2), parameter t.
Fitted at h0 = 1 (fit.py) and homogenised with the joint homogeneity (degrees of S1, S2, N3, I2 in p: -1, -3, -2, -1).
C1 = {nr2 = nr3 = 0, s1 = -ni2} lies in the chart ni2 != 0 (Y1 = -1, Y3 = Y4 = 0, Y2 = t).
The PROOF that these are common zeros of all 19 B-tops for all p is persist.py (flint) and persist_sing.py (Singular)."""
import sympy as sp

h0, g0, s0, t = sp.symbols('h0 g0 s0 t')
DEG = (-1, -3, -2, -1)


def hom(expr, d):
    """h0 = 1 expression in (g0, s0, t) -> homogeneous of degree d in (h0, g0, s0)"""
    return sp.factor(sp.cancel(h0**d * expr.subs({g0: g0 / h0, s0: s0 / h0}, simultaneous=True)))


def families():
    R = sp.Rational
    F = {}
    # C5 (M42 2.2(b)): N3 = 0, S1 = -I2, S2 = (3 g0 I2^2 - 96 I2)/(4 g0 s0)   (already homogeneous)
    F['C5'] = (-t, (3 * g0 * t**2 - 96 * t) / (4 * g0 * s0), sp.Integer(0), t)
    # C6: N3 = 0, S1 = A + c I2, S2 = D + E I2 + G I2^2
    den = 48 * s0 - g0 - 16
    A = -32 / den
    c = -2 * (24 * s0 - g0 - 8) / den
    D = 102400 / (g0 * den**2)
    E = -128 * (41 * g0 + 432 * s0 - 144) / (g0 * den**2)
    G = 64 * (g0 + 27 * s0 - 9) / den**2
    F['C6'] = tuple(hom(e, d) for e, d in zip((A + c * t, D + E * t + G * t**2, sp.Integer(0), t), DEG))
    # the I2 = t parameter has degree -1: substitute t -> h0 t first so that t has degree 0
    F['C6'] = tuple(hom(e.subs(t, t), d) for e, d in zip((A + c * t, D + E * t + G * t**2, sp.Integer(0), t), DEG))
    # C2: cuspidal cubic, cusp z5 at t = 0, O* at t = 1
    I2 = -2 + 2 * (g0 + 16) * t**2 / g0
    N3 = R(4, 3) - 4 * t**2 + R(8, 3) * t**3
    A2 = 32 / (g0 + 16)
    c2 = -2 * (g0 + 8) / (g0 + 16)
    D2 = -2048 * (3 * g0 + 16) / (g0 * (g0 + 16)**2)
    E2 = 24 * (g0 + 4) / g0
    F2 = 128 * (3 * g0 + 16) / (g0 + 16)**2
    G2 = -2 * g0 * (3 * g0 + 16) / (g0 + 16)**2
    F['C2'] = tuple(hom(sp.cancel(e), d) for e, d in zip((A2 + c2 * I2, D2 + E2 * N3 + F2 * I2 + G2 * I2**2, N3, I2), DEG))
    # C3 (prior-art check): z5 with h0 -> s0 ; isolated orbit
    F['C3'] = (4 / s0, 8 / s0**3, R(4, 3) / s0**2, -2 / s0)
    # C4: isolated orbit
    F['C4'] = tuple(hom(e, d) for e, d in zip((-8 * (5 * g0 + 8 * s0 - 10) / (g0 - 2)**2,
                                               64 * (15 * g0 + 32 * s0 - 30) / (g0 - 2)**4,
                                               R(16, 3) / (g0 - 2)**2,
                                               4 * (9 * g0 + 16 * s0 - 18) / (g0 - 2)**2), DEG))
    # special points
    F['z5'] = (4 / h0, 8 / h0**3, R(4, 3) / h0**2, -2 / h0)
    F['Ostar'] = (-32 / g0, sp.Integer(0), sp.Integer(0), 32 / g0)
    return F


if __name__ == '__main__':
    F = families()
    for k, v in F.items():
        print(k, [str(x) for x in v])
    P0 = {h0: 1, g0: -2, s0: sp.Rational(3, 2)}
    print('C2(t=0) - z5:', [sp.simplify(a - b) for a, b in zip([e.subs(t, 0) for e in F['C2']], F['z5'])])
    print('C2(t=1) - O*:', [sp.simplify(a - b) for a, b in zip([e.subs(t, 1) for e in F['C2']], F['Ostar'])])
    print('C6(I2 = 32/g0) - O*:', [sp.simplify(a - b) for a, b in zip([e.subs(t, 32 / g0) for e in F['C6']], F['Ostar'])])
    print('C5(I2 = 32/g0) - O*:', [sp.simplify(a - b) for a, b in zip([e.subs(t, 32 / g0) for e in F['C5']], F['Ostar'])])
    print('C4 - C3 at (1,-2,2):', [sp.simplify((a - b).subs({h0: 1, g0: -2, s0: 2})) for a, b in zip(F['C4'], F['C3'])])
    print('C4(p0):', [x.subs(P0) for x in F['C4']], 'C3(p0):', [x.subs(P0) for x in F['C3']])
    # where do C3 and C4 collide in general?  resultant-free: C4 - C3 = 0 componentwise
    d = [sp.factor(sp.together(a - b)) for a, b in zip(F['C4'], F['C3'])]
    print('C4 - C3:', d)
