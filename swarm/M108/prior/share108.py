"""M108 prior-art check: which factors do Cramer circuits share on a line, and which of them are structural?
Last updated 2026-11-27 10:16 by the prior-art check of M108 (Claude Opus 5.5)

usage: swarm/sw run M108 swarm/M108/prior/share108.py JUMPLOG DEN1.json DEN2.json [DEN3.json ...]
JUMPLOG: a log of jump108.py with the line `e2: <E_2(s)>` at the dens' prime (E_2 generates (I : g1^2) cap F_p[s]
on the line, the part every g1^2 circuit must contain). Prints the common part G of all dens, G's factors, and
G = s^a * gcd(G, E_2 / s^b) * (the rest): the rest is shared by these circuits but not forced by the ideal.
"""
import json, re, sys
from flint import nmod_poly

log, dens = sys.argv[1], sys.argv[2:]
ds = [json.load(open(f)) for f in dens]
P = ds[0]['P']
assert all(d['P'] == P for d in ds)
txt = open(log).read()
m = re.search(r'^e2: (.*)$', txt, re.M)
assert m and ('p = %d' % P) in txt, 'the log has no E_2 at this prime'
expr = m.group(1).replace(' ', '')
coef = {}
for sign, c, mon in re.findall(r'([+-]?)(\d*)\*?(s(?:\^\d+)?)?', expr):
    if not c and not mon:
        continue
    e = 0 if not mon else (1 if mon == 's' else int(mon[2:]))
    v = int(c) if c else 1
    coef[e] = (coef.get(e, 0) + (-v if sign == '-' else v)) % P
E2 = nmod_poly([coef.get(i, 0) for i in range(max(coef) + 1)], P)
print('E_2 degree %d, factors %s' % (E2.degree(), [(f.degree(), k) for f, k in E2.factor()[1]]))
polys = [nmod_poly(d['coeffs'], P) for d in ds]
G = polys[0]
for q in polys[1:]:
    G = G.gcd(q)
sv = nmod_poly([0, 1], P)
a = 0
while G.degree() > 0 and int(G.coeffs()[0]) == 0:
    G = G // sv
    a += 1
E2s = E2
while E2s.degree() > 0 and int(E2s.coeffs()[0]) == 0:
    E2s = E2s // sv
S = G.gcd(E2s)
rest = G // S
print('circuits: degrees %s; common part s^%d * (degree %d)' % ([q.degree() for q in polys], a, G.degree()))
print('  structural (divides E_2/s^k): degree %d of E_2/s^k degree %d; factors %s' % (
    S.degree(), E2s.degree(), [(f.degree(), k) for f, k in S.factor()[1]] if S.degree() > 0 else []))
print('  shared but not forced by the ideal: degree %d; factors %s' % (
    rest.degree(), [(f.degree(), k, str(f) if f.degree() <= 1 else '') for f, k in rest.factor()[1]]
    if rest.degree() > 0 else []))
for i, q in enumerate(polys):
    print('  E_2/s^k divides circuit %d: %s' % (i + 1, (q % E2s).degree() < 0))
