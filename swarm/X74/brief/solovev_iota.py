"""X74 brief writer's first test, part 2: rotational transform and G = 0 set of Solov'ev c = 2.

psi = (R^2-1)^2 + 2 R^2 z^2, I = 1 (X25's seed). Safety factor by coarea:
q(s) = (I/2 pi) d/ds int_{psi<s} dR dz / R = (sqrt(2)/(8 pi)) int_{-pi/2}^{pi/2} (1 + sqrt(s) sin t)^(-3/2) dt.
Checks the closed form against direct contour quadrature, prints iota = 1/q on 0 < s < 1, and checks symbolically
that G = B.grad|B|^2 is odd in z (so G = 0 on the whole midplane, which cuts every flux torus).
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 30


def q_closed(s):
    return mp.sqrt(2) / (8 * mp.pi) * mp.quad(lambda t: (1 + mp.sqrt(s) * mp.sin(t)) ** (-1.5), [-mp.pi / 2, mp.pi / 2])


def q_contour(s):
    # (1/2 pi) * contour integral of I/(R |grad psi|) dl, contour R^2 = 1 + sqrt(s) sin t, z = +-sqrt((s-(R^2-1)^2)/2)/R
    def integrand(t):
        R2 = 1 + mp.sqrt(s) * mp.sin(t); R = mp.sqrt(R2)
        z = mp.sqrt(s) * mp.cos(t) / (mp.sqrt(2) * R)
        dR = mp.sqrt(s) * mp.cos(t) / (2 * R)
        dz = mp.diff(lambda tt: mp.sqrt(s) * mp.cos(tt) / (mp.sqrt(2) * mp.sqrt(1 + mp.sqrt(s) * mp.sin(tt))), t)
        psiR = 4 * R * (R2 - 1) + 4 * R * z * z; psiz = 4 * R2 * z
        return mp.sqrt(dR ** 2 + dz ** 2) / (R * mp.sqrt(psiR ** 2 + psiz ** 2))
    return 2 * mp.quad(integrand, [-mp.pi / 2, mp.pi / 2]) / (2 * mp.pi)   # upper and lower halves


print('s      q(s) closed form          q(s) contour              iota = 1/q')
for s in ['0.0001', '0.05', '0.2', '0.4', '0.6', '0.8', '0.95']:
    s = mp.mpf(s); qc = q_closed(s); qq = q_contour(s)
    print(f'{float(s):<6} {mp.nstr(qc, 20):<25} {mp.nstr(qq, 20):<25} {mp.nstr(1 / qc, 12)}')
print('axis limit q(0) = sqrt(2)/8 =', mp.nstr(mp.sqrt(2) / 8, 15), '; iota(0) = 4 sqrt(2) =', mp.nstr(4 * mp.sqrt(2), 15))

R, z = sp.symbols('R z', positive=True)
c = 2
BR, Bphi, Bz = 2 * c * R * z, 1 / R, -4 * (R ** 2 - 1) - 2 * c * z ** 2
F = BR ** 2 + Bphi ** 2 + Bz ** 2
G = sp.simplify(BR * sp.diff(F, R) + Bz * sp.diff(F, z))
print('G(R,z) + G(R,-z) =', sp.simplify(G + G.subs(z, -z)))
print('G factored:', sp.factor(G))
