# M75: rational reconstruction (mod 65521) of the parameter loci printed by cones.py; candidates only (one prime).
import sys, re
sys.path.insert(0, '.')
from qslib import exact
p = 65521
for line in open(sys.argv[1]):
    if not line.startswith('HIT'): continue
    w = re.search(r'w=\(([^)]*)\)', line).group(1)
    m = re.search(r"elimination ideal in \(z, r\): \[(.*?)\] \[", line)
    gens = re.findall(r"'([^']*)'", m.group(1)) if m else []
    out = []
    for g in gens[:2]:
        terms = re.findall(r'([+-]?\d+)((?:\*[a-z]\^\d+)*)', g)
        if len(terms) > 14: out.append('(%d terms)' % len(terms)); continue
        s = []
        for c, mon in terms:
            q = exact.rational_reconstruction(int(c) % p, p)
            s.append('(%s)%s' % (q, mon.replace('^1', '')))
        out.append(' + '.join(s))
    print('w=(%s): %s' % (w, out if gens else 'solutions over every (r, z) (no elimination ideal)'))
