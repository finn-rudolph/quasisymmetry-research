# Last updated 2026-11-19 17:00 by M57 (copy of swarm/M53/mkline_iia.py, unchanged below)
"""Line system (cert_line.py format) of X37's chart B of (AX)(ii-a), stage 10, from the plane file written by
prior/build_q.py (X37 generate.build('plane', 10, 0, 'imag_h') over Q, rows times the lcm of their denominators, guard
h0 g0 (16 h0 + g0) s1v).  Line: (h0, g0) = (h1 + dh t, g1 + dg t).  The guard enters as guard * tt - 1.
usage: mkline_iia.py PLANE.json OUT.json h1 dh g1 dg"""
import sys, json
from fractions import Fraction
from cert_line import poly_to_line, write_system, sha256_file

plane, out = sys.argv[1], sys.argv[2]
h1, dh, g1, dg = (Fraction(x) for x in sys.argv[3:7])
D = json.load(open(plane))
names = D['vars']
def parse(terms):
    return {tuple(int(x) for x in e.split(',')): Fraction(c) for e, c in terms.items()}
line = {'h0': (h1, dh), 'g0': (g1, dg)}
polys, labels = [], []
for r in D['rows']:
    jet, F = poly_to_line(parse(r['terms']), names, line)
    polys.append(F); labels.append(r['label'])
jet, G = poly_to_line(parse(D['guard']), names, line)
jet2 = jet + ['tt']
polys = [{(k, e + (0,)): c for (k, e), c in F.items()} for F in polys]
Gt = {(k, e + (1,)): c for (k, e), c in G.items()}
Gt[(0, (0,) * len(jet2))] = Fraction(-1)
polys.append(Gt); labels.append('guard*tt-1')
sha = write_system(out, 't', jet2, polys, labels, dict(plane=plane, plane_sha256=sha256_file(plane),
                   line='h0 = %s + %s t, g0 = %s + %s t' % (h1, dh, g1, dg)))
print('vars', jet2, 'polys', len(polys), 'terms', [len(F) for F in polys], 'max t-degree',
      max(k for F in polys for (k, e) in F), 'sha256', sha)
