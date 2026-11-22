"""Referee of M69: the shared factor of the orders degasc and degasc_r7, recomputed from M69's stored denominators
(D_<mode>_<line>_<order>.txt, X38 format: 'P p' then coefficients low->high) with own code (not m69util): strip the
recorded linear loci h, g, s, g - 2h, g + 4h from gcd(degasc, degasc_r7); compare the rest with the restriction of
Fq = 48 g s - (g - 8h)(g + 14h), of the cubic Fc = 16 h g s - (g - 8h)(g + 14h) and of a control quadric cone
Fx = 48 g s - (g - 8h)(g + 13h) (one coefficient changed); check that gcd(degasc, degasc_rev) has no factor beyond
the linear loci.  Also prints each denominator's degree (the certificates' degree in the line parameter).
usage: python ref_gcd.py DIR [LABEL P H G S ...]  (H, G, S as b,c: value b + c t)"""
import sys, os
from flint import nmod_poly
D = sys.argv[1]
args = sys.argv[2:]
for k in range(0, len(args), 5):
    lab, P = args[k], int(args[k + 1])
    line = [tuple(int(x) for x in a.split(',')) for a in args[k + 2:k + 5]]
    h, g, s = (nmod_poly([b % P, c % P], P) for b, c in line)
    def load(order):
        L = [l for l in open(os.path.join(D, 'D_%s_%s.txt' % (lab, order))).read().splitlines() if not l.startswith('Last')]
        assert L[0] == 'P %d' % P
        return nmod_poly([int(x) for x in L[1].split()], P)
    dens = {o: load(o) for o in ('degasc', 'degasc_r7', 'degasc_rev')}
    lins = {'h': h, 'g': g, 's': s, 'g-2h': g - 2 * h, 'g+4h': g + 4 * h}
    def strip(G):
        mult = {}
        for n, f in lins.items():
            if f.degree() < 1:
                continue
            f = f * pow(int(f.coeffs()[-1]), P - 2, P)   # monic
            e = 0
            while G.degree() > 0 and (G % f).is_zero():
                G = G // f; e += 1
            if e:
                mult[n] = e
        return G, mult
    def monic(f):
        return f * pow(int(f.coeffs()[-1]), P - 2, P) if f.degree() >= 0 and not f.is_zero() else f
    Fq = 48 * g * s - (g - 8 * h) * (g + 14 * h)
    Fc = 16 * h * g * s - (g - 8 * h) * (g + 14 * h)
    Fx = 48 * g * s - (g - 8 * h) * (g + 13 * h)
    print('== %s P %d line %s: degrees degasc %d, degasc_r7 %d, degasc_rev %d' % (
        lab, P, line, *(dens[o].degree() for o in ('degasc', 'degasc_r7', 'degasc_rev'))))
    for a, b in (('degasc', 'degasc_r7'), ('degasc', 'degasc_rev'), ('degasc_r7', 'degasc_rev')):
        R, mult = strip(dens[a].gcd(dens[b]))
        R = monic(R)
        tests = []
        for n, F in (('Fq', Fq), ('Fc', Fc), ('Fx (control)', Fx)):
            F = monic(F)
            tests.append('%s %s' % (n, 'equal' if R == F else ('divides' if R.degree() > 0 and F.degree() > 0 and (F % R).is_zero() else 'no')))
        print('   gcd(%s, %s): linear loci %s; rest degree %d: %s' % (a, b, mult, R.degree(), '; '.join(tests)))
