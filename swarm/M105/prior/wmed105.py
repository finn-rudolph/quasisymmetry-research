"""M105 prior-art check: read off the weights of an msolve input, detect its guard (Rabinowitsch) rows, and print the
median unknown weight (the heuristic guard weight of K70).
Last updated 2026-11-26 18:44 by the prior-art check of M105 (Claude Opus 5.5)

usage: swarm/sw run M105 swarm/M105/prior/wmed105.py IN.ms --par P1[,P2,...] [IN2.ms --par ...] ...
  For each input: each variable's weight read off as the gcd of its exponents over all terms (as cal104.py does);
  guard variables detected by shape: a variable that occurs in exactly one polynomial, there always with the same
  exponent d >= 1, the polynomial being z^d * G - c with a non-zero constant c and no other z-free term (d is then
  the guard's present weight); unknowns = the other variables except the named parameters; the median (low) of the
  unknowns' weights, as cal104.py's wmedian at scale 1. Reads only; decides nothing.
"""
import os, statistics, sys
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', '..')))
from qslib import msolve


def guards(P):
    names = list(P.variables)
    occ = {j: [i for i, f in enumerate(P.polys) if any(e[j] for e in f)] for j in range(len(names))}
    out = []
    for j, rows in occ.items():
        if len(rows) != 1:
            continue
        f = P.polys[rows[0]]
        zexp = {e[j] for e in f if e[j]}
        free = [e for e in f if not e[j]]
        if len(zexp) == 1 and len(free) == 1 and not any(free[0]):
            out.append((names[j], rows[0], zexp.pop()))
    return out


def main(argv):
    i = 0
    while i < len(argv):
        path, par = argv[i], argv[i + 2].split(',') if i + 2 < len(argv) and argv[i + 1] == '--par' else []
        i += 3 if par else 1
        P = msolve.parse_input(open(path).read(), path)
        assert P.report.ok, P.report.summary()
        names = list(P.variables)
        w = {}
        for j, v in enumerate(names):
            g = 0
            for f in P.polys:
                for e in f:
                    g = gcd(g, e[j])
            w[v] = g or 1
        gd = guards(P)
        gnames = {g for g, _, _ in gd}
        unk = [v for v in names if v not in gnames and v not in par]
        uw = sorted(w[v] for v in unk)
        print('%s: %d polys, %d variables; parameters %s; guards (name, row, weight) %s'
              % (os.path.basename(path), len(P.polys), len(names), par, gd))
        print('  unknown weights %s; median_low %d, median %.1f, max %d'
              % (' '.join('%s:%d' % (v, w[v]) for v in unk), statistics.median_low(uw), statistics.median(uw),
                 max(uw)))


if __name__ == '__main__':
    main(sys.argv[1:])
