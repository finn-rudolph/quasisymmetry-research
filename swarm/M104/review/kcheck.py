"""Referee of M104: an independent check that a weighted msolve input is exactly a plain one under a Kummer
substitution v -> v^k (no qslib, no M104 code: own parser, standard library only).
Last updated 2026-11-26 16:57 by the referee of M104 (Claude Opus 5.5)

usage: python3 swarm/M104/review/kcheck.py PLAIN.ms WEIGHTED.ms v=k[,v=k ...]
Parses both files (line 1 variables, line 2 characteristic, then polynomials separated by commas; terms c*x^a*y^b),
checks: the same variables and characteristic, the same number of polynomials, and polynomial by polynomial that
WEIGHTED = PLAIN with every exponent of v multiplied by k (as sets of monomials with their coefficients mod p).
Prints the variables, counts and, per substituted variable, the exponents seen before and after; exit 0 on equality,
1 on any difference (the first differences are printed).
"""
import hashlib
import re
import sys

TERM = re.compile(r'([+-]?)([^+-]+)')


def parse(path):
    txt = open(path).read()
    lines = txt.split('\n')
    names = [v.strip() for v in lines[0].split(',')]
    p = int(lines[1].strip())
    body = ''.join(lines[2:]).replace(' ', '')
    polys = []
    for ptxt in body.split(','):
        if not ptxt:
            continue
        f = {}
        for sign, t in TERM.findall(ptxt):
            c = 1
            e = [0] * len(names)
            for fac in t.split('*'):
                if re.fullmatch(r'\d+', fac):
                    c *= int(fac)
                else:
                    if '^' in fac:
                        v, k = fac.split('^')
                        k = int(k)
                    else:
                        v, k = fac, 1
                    e[names.index(v)] += k
            if sign == '-':
                c = -c
            key = tuple(e)
            f[key] = (f.get(key, 0) + c) % p
        polys.append({k: c for k, c in f.items() if c})
    return names, p, polys


def main():
    plain, weighted, spec = sys.argv[1], sys.argv[2], sys.argv[3]
    for fn in (plain, weighted):
        print('%s sha256 %s' % (fn.split('/')[-1], hashlib.sha256(open(fn, 'rb').read()).hexdigest()))
    n1, p1, A = parse(plain)
    n2, p2, W = parse(weighted)
    K = {}
    for item in spec.split(','):
        v, k = item.split('=')
        K[n1.index(v)] = int(k)
    ok = True
    if n1 != n2 or p1 != p2 or len(A) != len(W):
        print('DIFFER: variables %s / %s, p %d / %d, polys %d / %d' % (n1, n2, p1, p2, len(A), len(W)))
        sys.exit(1)
    print('variables %s, p %d, %d polynomials, %d / %d terms' % (','.join(n1), p1, len(A), sum(map(len, A)),
                                                                  sum(map(len, W))))
    bad = 0
    for i, (f, g) in enumerate(zip(A, W)):
        fs = {tuple(x * K.get(j, 1) for j, x in enumerate(e)): c for e, c in f.items()}
        if fs != g:
            bad += 1
            if bad <= 3:
                extra = set(g) - set(fs)
                miss = set(fs) - set(g)
                print('poly %d differs: %d terms only in WEIGHTED, %d only in PLAIN^K' % (i, len(extra), len(miss)))
            ok = False
    for j, k in sorted(K.items()):
        before = sorted({e[j] for f in A for e in f})
        after = sorted({e[j] for f in W for e in f})
        print('  %s -> %s^%d: exponents in PLAIN %s, in WEIGHTED %s' % (n1[j], n1[j], k, before, after))
    print('RESULT: %s' % ('WEIGHTED == PLAIN under %s (all %d polynomials)' % (spec, len(A)) if ok else
                          '%d polynomials differ' % bad))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
