"""Known points in the unknowns z = (k, gam, bet, rho, hF, hFF, omF, lFF, lGG): the vacuum conic's symmetry point at
maximal curvature (brief/conic_shoot.py, constants from swarm/M277/review/m126_conic.txt) and P* (M132
exact_point.json, both real square-root signs).  Scaling weights and the k = 1 normalisation."""
import json
import os
from fractions import Fraction

import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
# weights under s -> s/lam (K -> lam K): found by validate.py from the homogeneity of the polynomials
WT = dict(k=1, gam=2, bet=1, rho=2, hF=2, hFF=None, omF=None, lFF=None, lGG=None)


def conic(dps=30):
    mp.mp.dps = dps + 10
    A = mp.mpf('3.7481243052488845431594708')
    n = mp.mpf('1.0245819880420186258')
    om = mp.mpf('1.1116947849158417111')
    Jc = (om - n) * A
    e = mp.sqrt(A**2 - 1)
    om0 = -n
    k = mp.sqrt(A + e)
    tau = Jc - om / (A + e)
    bet = (om0 / (A + e) - tau) / 2          # Q = i bet at the symmetry point (kappa' = 0)
    gam = k * tau + 2 * k * bet              # g = K' + 2 Kb Q = i k tau + 2 k i bet
    # rho = Re Q'(0): from Q = Qt exp(2 i Theta), Qt = -(kappa'/kappa + om0 a)/2 + i (om0/kappa^2 - tau)/2
    kap2 = lambda s: A + e * mp.cos(2*om*s)
    kap = lambda s: mp.sqrt(kap2(s))
    tauf = lambda s: Jc - om / kap2(s)
    a = lambda s: mp.diff(kap, s) / (om * kap(s))
    Qt = lambda s: (-(mp.diff(kap, s)/kap(s) + om0*a(s))/2 + 1j*(om0/kap2(s) - tauf(s))/2)
    Qf = lambda s: Qt(s) * mp.exp(2j*mp.quad(tauf, [0, s]))
    rho = mp.re(mp.diff(Qf, mp.mpf(0), 1))
    z = [k, gam, bet, rho, -n**2, mp.mpf('-5.404339557141555039441736'), mp.mpf('4.106941986243369298173582'),
         mp.mpf('-4.133318170409706785746476'), mp.mpf('0.02423658463139731204055301')]
    return z, dict(A=A, n=n, om=om, J=Jc, e=e, T=mp.pi / (2*om))


def pstar(sign=+1, sg=+1, dps=30):
    """P* in the chart k = 1; sign = sign of sqrt(D) (the real embedding sigma+ is sign = +1); sg = sign of gam."""
    mp.mp.dps = dps + 10
    d = json.load(open(os.path.join(REPO, 'swarm/M132/lane/exact_point.json')))
    rt = sign * mp.sqrt(d['D'])

    def val(name):
        a, b = d['coords'][name][:2]
        fa, fb = Fraction(a), Fraction(b)
        return mp.mpf(fa.numerator) / fa.denominator + mp.mpf(fb.numerator) / fb.denominator * rt
    g2, b2, gb = val('gam*gam'), val('bet*bet'), val('gam*bet')
    gam = sg * mp.sqrt(g2)
    bet = gb / gam
    assert abs(bet**2 - b2) < mp.mpf(10)**(-dps)
    return [mp.mpf(1), gam, bet, val('rho'), val('hF'), val('hFF'), val('omF'), val('lFF'), val('lGG')]
