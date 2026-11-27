"""M106: independent check that a weighted msolve input is the plain one under a Kummer substitution x -> x^w.
Standard library only, its own parser (no qslib code: K40). Exit 0 iff every polynomial of WEIGHTED equals the
polynomial of PLAIN at the same position with each exponent of v multiplied by w_v (coefficients mod p equal), the
variable lines and characteristics agree, and the polynomial counts agree.
Last updated 2026-11-26 21:22 by the prior-art check of M106 (Claude Opus 5.5)

usage: python3 swarm/M106/kumcheck106.py PLAIN.ms WEIGHTED.ms k3v1=3,k3v3=2,k4v4=4,zg0=16
"""
import hashlib, re, sys

TERM = re.compile(r'([+-]?)([^+-]+)')


def parse(path):
    raw = open(path, 'rb').read()
    txt = raw.decode('ascii')
    lines = txt.split('\n')
    names = lines[0].strip().split(',')
    p = int(lines[1].strip())
    body = ''.join(lines[2:]).replace(' ', '')
    polys = []
    for ptxt in body.split(','):
        if not ptxt:
            continue
        d = {}
        for sign, t in TERM.findall(ptxt):
            fac = t.split('*')
            c = 1
            e = [0] * len(names)
            for f in fac:
                if f.isdigit():
                    c *= int(f)
                else:
                    v, _, k = f.partition('^')
                    e[names.index(v)] += int(k) if k else 1
            c = (-c if sign == '-' else c) % p
            e = tuple(e)
            d[e] = (d.get(e, 0) + c) % p
        polys.append({e: c for e, c in d.items() if c})
    return names, p, polys, hashlib.sha256(raw).hexdigest()


n1, p1, P1, h1 = parse(sys.argv[1])
n2, p2, P2, h2 = parse(sys.argv[2])
W = {}
for item in sys.argv[3].split(','):
    v, k = item.split('='); W[v] = int(k)
print('plain    %s sha256 %s: %d polys, vars %s, p %d' % (sys.argv[1], h1, len(P1), n1, p1))
print('weighted %s sha256 %s: %d polys, vars %s, p %d' % (sys.argv[2], h2, len(P2), n2, p2))
ok = n1 == n2 and p1 == p2 and len(P1) == len(P2)
w = [W.get(v, 1) for v in n1]
nterms = 0
for i, (f, g) in enumerate(zip(P1, P2)):
    fw = {tuple(a * b for a, b in zip(e, w)): c for e, c in f.items()}
    nterms += len(f)
    if fw != g:
        ok = False
        print('MISMATCH in polynomial %d (%d vs %d terms)' % (i, len(fw), len(g)))
print('weights %s; %d terms compared; %s' % (','.join('%s=%d' % (v, k) for v, k in zip(n1, w)), nterms,
                                              'KUMMER OK' if ok else 'KUMMER FAILED'))
sys.exit(0 if ok else 1)
