# Last updated 2026-11-23 02:06 by M75 (Claude Fable 5.2)
"""M75 route 2 helpers: X41's scaled normalized resonance rows (v_s0 = 1) in (S, R2, R3, A, B; r, z), stage 10 (17
rows) or 11 (44 rows), from swarm/X41/runs/scaled_affine<L>.json.gz; initial forms for a weight vector on the unknowns."""
import gzip, json, re
from fractions import Fraction
from flint import fmpq_mpoly_ctx, Ordering, fmpq
NAMES = ['S', 'R2', 'R3', 'A', 'B', 'r', 'z']
TERM = re.compile(r'([+-]?)\s*([^+-]+)')
def parse(s):
    out = {}
    s = s.replace(' ', '')
    for sign, body in TERM.findall(s):
        co = Fraction(-1 if sign == '-' else 1); mon = [0] * 7
        for fac in body.split('*'):
            if '^' in fac: nm, pw = fac.split('^'); pw = int(pw)
            else: nm, pw = fac, 1
            if nm in NAMES: mon[NAMES.index(nm)] += pw
            else: co *= Fraction(nm)
        out[tuple(mon)] = out.get(tuple(mon), 0) + co
    return {k: v for k, v in out.items() if v}
def load(L):
    d = json.loads(gzip.open('swarm/X41/runs/scaled_affine%d.json.gz' % L).read())
    assert d['names'] == NAMES, d['names']
    return [(r['labels'], parse(r['polynomial'])) for r in d['rows']]
def initial(f, w):
    """initial form of the dict polynomial f for the weight w on the first 5 variables (maximal weight)."""
    top = max(sum(a * b for a, b in zip(m[:5], w)) for m in f)
    return top, {m: c for m, c in f.items() if sum(a * b for a, b in zip(m[:5], w)) == top}
def ctx():
    return fmpq_mpoly_ctx.get(NAMES, ordering=Ordering.degrevlex)
def to_flint(c, f):
    return c.from_dict({k: fmpq(v.numerator, v.denominator) for k, v in f.items()})
