# Last updated 2026-11-23 08:51 by M76 (Claude Opus 5.5)
"""Intersect the recorded factor sets of saved eliminations (JSON of uelim.py / uelim2.py in swarm/M76/scratch/):
per target, the irreducible factors common to ALL runs in the given files (Lemma 3 of theorem.md). Every run must
end in e_u (asserted). Prints the common factors with degree and, for degree <= 8, their ascending coefficient
lists (input of rootcheck.py).  usage: combine.py file1.json [file2.json ...]"""
import sys, json, re
from flint import fmpz_poly
def parse(s):
    cs = {}
    for t in s.split(' + '):
        t = t.strip()
        m = re.fullmatch(r'\(?(-?\d+)\)?(?:\*x(?:\^(\d+))?)?', t)
        if m: cs[int(m.group(2) or (1 if 'x' in t else 0))] = int(m.group(1)); continue
        m = re.fullmatch(r'(-?)x(?:\^(\d+))?', t)
        if m: cs[int(m.group(2) or 1)] = -1 if m.group(1) else 1; continue
        raise ValueError(t)
    f = fmpz_poly([cs.get(i, 0) for i in range(max(cs) + 1)])
    assert str(f) == s, (str(f), s)
    return f
sets = {}; nruns = {}
for fn in sys.argv[1:]:
    d = json.load(open(fn))
    for r in d['runs']:
        t = r.get('target', r.get('m'))
        assert r['last_row_e_u'], (fn, r['seed'], t)
        sets.setdefault(t, []).append(set(r['factors']))
        nruns[t] = nruns.get(t, 0) + 1
allc = set()
for t, ss in sets.items():
    com = set.intersection(*ss); allc |= com
    print('%s: %d runs, common factors: %s' % (t, nruns[t], sorted(parse(f).degree() for f in com)))
print('union over targets of the common factors:')
for f in sorted(allc, key=lambda s: parse(s).degree()):
    g = parse(f)
    print('  degree %d: %s' % (g.degree(), (','.join(str(int(c)) for c in g.coeffs())) if g.degree() <= 8 else str(g)[:80] + '...'))
