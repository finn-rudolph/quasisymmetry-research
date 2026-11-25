"""M92 review: exact structure of M56's Q-model at s = 0 (claim 4 of the prior-art check).
For each free-coordinate candidate (e7_0, e7_4) and the 28 raw even invariant conditions: the number of terms that
contain the coordinate, and how many of them carry no factor ps (they survive at s = 0). If every e7_0-term of every
condition carries ps, the conditions do not depend on e7_0 on s = 0 (exact), so the 28 x 28 Jacobian in M56's
non-free coordinates (which include e7_0) has a zero column there. Also: the odd matrix entries containing e7_0 and e7_4
without ps (does M depend on them at s = 0).
usage: s0_e70.py"""
import os, pickle
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
Q = pickle.load(open(os.path.join(ROOT, 'swarm', 'M56', 'runs', 'qmodel.pkl'), 'rb'))
names = Q['names']; ips = names.index('ps')
e8 = [names.index(n) for n in ('e8_0', 'e8_2', 'e8_5', 'e8_6')]
for v in ('e7_0', 'e7_4'):
    iv = names.index(v)
    tot = surv = 0; rows = set()
    for lab in Q['inv_labels']:
        for m in Q['inv'][lab]:
            if m[iv]:
                tot += 1
                if not m[ips] and not any(m[i] for i in e8):
                    surv += 1; rows.add(lab)
    otot = osurv = 0
    for key, d in Q['odd'].items():
        for m in d:
            if m[iv]:
                otot += 1
                if not m[ips] and not any(m[i] for i in e8):
                    osurv += 1
    print('%s: even conditions: %d terms contain it, %d of them without ps (and e8_* = 0) in %d conditions; '
          'odd matrix: %d terms, %d without ps' % (v, tot, surv, len(rows), otot, osurv))
