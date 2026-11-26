"""Referee of M102: the triple and pairwise gcds of X38's three section denominators on M69's lines, recomputed from
M69's committed denominator files (swarm/M69/prior/D_<mode>_<line>_<order>.txt; X38 format: a header line, 'P <p>',
coefficients low to high) with the referee's own code (python-flint nmod_poly; no m69util).

For each line: degrees of the three denominators, the pairwise gcds and the triple gcd, fully factored; every
irreducible factor is matched against h, s, g, g - 2h, g + 4h, Fq = 48 g s - (g - 8h)(g + 14h) restricted to the line
(exact divisibility); the share of each denominator that is the triple gcd, and the largest factor degree of each
denominator outside the gcd (to see whether a large common piece could hide).
usage (repository root): swarm/sw run M102 swarm/M102/review/ref_gcd.py
Written 2026-11-26 by the referee of M102 (Claude Opus 5.5).
"""
import sys, time, hashlib
from flint import nmod_poly

t0 = time.time()
LINES = {   # label: (mode, P, (h, g, s) = (b + c t) each), from the headers of M69's logs
    'ctlh3': ('rebind', 2147483647, ((3, 0), (-7, 2), (2, 11))),
    'h1': ('rebind', 2147483647, ((1, 0), (-7, 2), (2, 11))),
    'h5': ('rebind', 2147483647, ((5, 0), (-7, 2), (2, 11))),
    'hline': ('rebind', 2147483647, ((3, 1), (1234, 0), (567, 0))),
    'l3d': ('rebind', 2147483647, ((3, 5), (-7, 2), (2, 11))),
    'fh1': ('fresh', 2147483647, ((1, 0), (5, 3), (-4, 7))),
    'fh1p2': ('fresh', 2147483629, ((1, 0), (5, 3), (-4, 7))),
    'f3dp2': ('fresh', 2147483629, ((3, 5), (-7, 2), (2, 11))),
}
ORD = ('degasc', 'degasc_r7', 'degasc_rev')


def load(fn, P):
    raw = open(fn, 'rb').read()
    L = raw.decode().splitlines()
    i = 0
    while not L[i].startswith('P '):
        i += 1
    assert int(L[i].split()[1]) == P, fn
    return nmod_poly([int(c) for c in L[i + 1].split()], P), hashlib.sha256(raw).hexdigest()[:12]


def cands(line, P):
    h, g, s = (nmod_poly([b % P, c % P], P) for b, c in line)
    return {'h': h, 's': s, 'g': g, 'g-2h': g - 2 * h, 'g+4h': g + 4 * h,
            'Fq': 48 * g * s - (g - 8 * h) * (g + 14 * h)}


def describe(G, line, P):
    if G.degree() <= 0:
        return 'constant'
    _, fs = G.factor()
    C = cands(line, P)
    out = []
    for q, e in sorted(fs, key=lambda x: (x[0].degree(), str(x[0]))):
        hits = [n for n, c in C.items() if c != 0 and c % q == 0] + [n + '(line inside)' for n, c in C.items() if c == 0]
        out.append('%s^%d' % ('/'.join(hits) if hits else 'deg%d:UNRECORDED' % q.degree(), e))
    return ' '.join(out)


ok = True
for lab, (mode, P, line) in LINES.items():
    D, sh = {}, {}
    for o in ORD:
        D[o], sh[o] = load('swarm/M69/prior/D_%s_%s_%s.txt' % (mode, lab, o), P)
    print('line %s (%s, P = %d, (h, g, s) = %s): degrees %s; sha256 %s'
          % (lab, mode, P, ['%d%+dt' % bc for bc in line], [D[o].degree() for o in ORD], [sh[o] for o in ORD]))
    for i in range(3):
        for j in range(i + 1, 3):
            Gp = D[ORD[i]].gcd(D[ORD[j]])
            print('   gcd(%s, %s): degree %d = %s' % (ORD[i], ORD[j], Gp.degree(), describe(Gp, line, P)))
    G3 = D[ORD[0]].gcd(D[ORD[1]]).gcd(D[ORD[2]])
    d3 = G3.degree()
    print('   triple gcd: degree %d = %s; share of each denominator: %s'
          % (d3, describe(G3, line, P), ['%.1f%%' % (100.0 * d3 / D[o].degree()) for o in ORD]))
    for o in ORD:
        R = D[o] // G3 if d3 > 0 else D[o]
        assert R * G3 == D[o] if d3 > 0 else True
        _, fs = R.factor()
        degs = sorted((q.degree() for q, e in fs), reverse=True)
        print('     %s / gcd: degree %d, irreducible factor degrees (largest 6) %s, %d factors'
              % (o, R.degree(), degs[:6], len(degs)), flush=True)
print('done (%.1fs)' % (time.time() - t0))
