# M75: structure of X41's reduced residual (runs/reduced_L11.json.gz): rows x (s0, s1v, nr2, nr3), degrees in the a's.
import gzip, json, sys
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from fractions import Fraction
import re
d = json.loads(gzip.open('swarm/X41/runs/reduced_L11.json.gz').read())
par = d['par']
ctx = fmpq_mpoly_ctx.get(par, ordering=Ordering.lex)
TERM = re.compile(r'([+-]?)\s*([^+-]+)')
def parse(s):
    out = {}
    s = s.replace(' ', '')
    for sign, body in TERM.findall(s):
        co = Fraction(-1 if sign == '-' else 1); mon = [0] * len(par)
        for fac in body.split('*'):
            if '^' in fac: nm, pw = fac.split('^'); pw = int(pw)
            else: nm, pw = fac, 1
            if nm in par: mon[par.index(nm)] += pw
            else: co *= Fraction(nm)
        out[tuple(mon)] = out.get(tuple(mon), 0) + co
    return ctx.from_dict({k: fmpq(v.numerator, v.denominator) for k, v in out.items() if v})
Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
for i, r in enumerate(d['residual']):
    if r['st'] > Lmax: break
    print(i, r['st'], r['lab'], end=' ')
    for c in ['s0', 's1v', 'nr2', 'nr3']:
        f = parse(r['r'][c]); print(c, len(f), 'deg', list(f.degrees()), 'tot', f.total_degree(), end=' | ')
    print()
