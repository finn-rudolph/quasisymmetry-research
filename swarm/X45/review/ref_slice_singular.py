# Last updated 2026-11-27 02:37 by the referee of X45 (Claude Opus 5.5)
"""Referee: a second engine (Singular) on a slice of the two cluster units.

Reads the plain (Kummer exponent 1, guard weight 1) inputs that the lane's generators write (wall.py --case PK ->
PK1.ms; double.py KU2nd -> KU2ndW1.ms), substitutes (ph, ps) = (H, S), and runs Singular std over F_65521 with the
guard rows kept (Rabinowitsch variables). Expected: the unit ideal (consistent with the plane units 9c1d5fda,
247de1fd). Usage: swarm/sw run X45 swarm/X45/review/ref_slice_singular.py FILE.ms H S
"""
import sys
from qslib import weights, singular

path, H, S = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
a, sha = weights.read_input(path)
P = a.char
vs = list(a.variables)
keep = [v for v in vs if v not in ('ph', 'ps')]
ih, is_ = vs.index('ph'), vs.index('ps')
polys = []
for f in a.polys:
    out = {}
    for m, c in f.items():
        c = int(c) * pow(H, m[ih], P) * pow(S, m[is_], P) % P
        if c:
            mm = tuple(e for i, e in enumerate(m) if i not in (ih, is_))
            out[mm] = (out.get(mm, 0) + c) % P
    out = {m: c for m, c in out.items() if c}
    if out:
        polys.append(out)
script = singular.ring(P, keep) + '\n' + singular.ideal(polys, keep, char=P) + '\n'
script += 'option(redSB); ideal G = std(I);\n'
script += singular.emit('size', 'size(G)') + singular.emit('dim', 'dim(G)') + singular.emit('unit', 'G[1] == 1')
r = singular.run(script, timeout=1500, max_rss_gb=2.5)
print('input', path.split('/')[-1], 'sha256', sha, 'slice (ph, ps) =', (H, S))
print(r.summary())
print('values', r.values)
sys.exit(0 if r.ok else 3)
