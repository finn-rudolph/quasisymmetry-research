"""Referee of M70: entry-level check of (S3) (K45 for Pi) and of the composition (evencore_q.py --compose).

At random points mod a prime p (not a CRT prime of the Q-model; (h, g, s) random, h g s != 0): random values of the
five core unknowns and of the five free coordinates; the eliminated even coordinates from EC9's substitution (in
reverse elimination order); then the RAW odd core N (oddcore_q.pkl, in the 24 even coordinates of levels 3-7, e7_4
included) at the full point, against the COMPOSED N (Ncore_q.pkl, in the 5 core unknowns) times the logged row scales.
Equal entries for two different draws of the free coordinates (e7_4 among them) at the same core values check the
composition and that N on the substitution does not see the free coordinates.
usage: ref_k45.py [p] [npoints]
"""
import sys, os, pickle, random

TMP = os.environ['M70_TMP']
p = int(sys.argv[1]) if len(sys.argv) > 1 else 33554393
npts = int(sys.argv[2]) if len(sys.argv) > 2 else 3
E = pickle.load(open(os.path.join(TMP, 'evencore_q.pkl'), 'rb'))
O = pickle.load(open(os.path.join(TMP, 'oddcore_q.pkl'), 'rb'))
NC = pickle.load(open(os.path.join(TMP, 'Ncore_q.pkl'), 'rb'))
names = E['names']
pidx = [names.index(n) for n in ('ph', 'pg', 'ps')]
CORE = ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4']


def ev(d, vals):
    tot = 0
    for m, c in d.items():
        t = int(c) % p
        for i, e in enumerate(m):
            if e:
                t = t * pow(vals[i], e, p) % p
        tot += t
    return tot % p


rng = random.Random(45)
for k in range(npts):
    hgs = [rng.randrange(1, p) for _ in range(3)]
    core = {n: rng.randrange(p) for n in CORE}
    results = []
    for draw in range(2):
        vals = [0] * len(names)
        for i, x in zip(pidx, hgs):
            vals[i] = x
        for n, x in core.items():
            vals[names.index(n)] = x
        for n in E['free']:
            vals[names.index(n)] = rng.randrange(p)
        for (v, num, cf) in reversed(E['elim']):
            (m0, c0), = cf.items()
            vals[names.index(v)] = ev(num, vals) * pow(ev(cf, vals), -1, p) % p
        raw = [[ev(d, vals) for d in r] for r in O['N']]
        comp = [[ev(d, vals) for d in r] for r in NC['N']]
        # composed row = raw row * (Lint * monomial Lexp) / (removed content cc * monomial mins)
        ok = True
        for a, (Lint, Lexp, (cc, mins)) in enumerate(NC['row_scales']):
            sc = int(Lint) % p
            for i, e in zip(pidx, Lexp):
                sc = sc * pow(vals[i], e, p) % p
            den = int(cc) % p
            for i, e in zip(pidx, mins):
                den = den * pow(vals[i], e, p) % p
            sc = sc * pow(den, -1, p) % p
            ok &= all((raw[a][b] * sc - comp[a][b]) % p == 0 for b in range(6))
        results.append((ok, raw))
    same_raw = results[0][1] == results[1][1]
    print('point %d (h, g, s random mod %d): composed N = raw N x row scale at both draws of the free coordinates: %s; '
          'raw N equal for the two draws (e7_4, e8_* changed): %s' % (k, p, results[0][0] and results[1][0], same_raw))
