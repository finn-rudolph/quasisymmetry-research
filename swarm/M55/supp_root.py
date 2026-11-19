# Last updated 2026-11-19 10:58 by M55 (Claude Opus 5.5)
"""Support enlargement at a root of a non-guard factor of D (M53 result.md, Method step 6): find a 31-bit prime p for
which the factor f (taken from the denominator D of a certificate: the irreducible factor of degree --deg) has a root r
mod p, run Singular's lift of the rhs at t = r mod p (cert_line.support's script), and write the union of the old
support and the new one.  If the rhs is NOT in the ideal at t = r (lift fails), r is an exceptional value mod p of this
line system: reported as such (then the factor is genuine for this system, not an artefact).
usage: supp_root.py SYS SUPP_IN CERT DEG SUPP_OUT [--seconds 600]   (also writes SUPP_OUT with .rootonly.json: the root's
support alone)"""
import sys, os, json, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cert_line as cl
from flint import fmpq_poly, nmod_poly, fmpz
from fractions import Fraction
from singrun import run

sysf, supp_in, certf, deg, supp_out = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
sec = float(sys.argv[sys.argv.index('--seconds') + 1]) if '--seconds' in sys.argv else 600
C, Dq, _ = cl.load_cert(certf)
den = 1
for c in Dq:
    den = den * c.denominator
D = fmpq_poly([int(c * den) for c in Dq])
fac = [f for f, e in D.factor()[1] if f.degree() == deg]
assert len(fac) == 1, 'no unique factor of degree %d' % deg
f = fac[0]
fz = [int(fmpz(x)) for x in f.numer().coeffs()] if hasattr(f, 'numer') else None
fz = [int(x) for x in (f * f.denom()).coeffs()]
S, polys = cl.load_system(sysf)
names = S['vars']
for P in cl.PRIMES[:400]:
    fp = nmod_poly([x % P for x in fz], P)
    if fp.degree() != deg:
        continue
    roots = [g for g, e in fp.factor()[1] if g.degree() == 1]
    if roots:
        g = roots[0]
        r = (-int(g.coeffs()[0])) * pow(int(g.coeffs()[1]), -1, P) % P
        break
else:
    raise SystemExit('no prime with a root found')
print('factor of degree %d has the root t = %d mod %d' % (deg, r, P), flush=True)
rhs = cl.load_rhs(S)
body = ['ring r = %d, (%s), dp;' % (P, ','.join(names)), 'option(redSB);', 'ideal I =']
body.append(',\n'.join(cl.sing_poly(cl.at_point_modp(F, r, P), names) for F in polys) + ';')
body.append('poly RHS = %s;' % cl.sing_poly({e: cl.mod_coef(c, P) for e, c in rhs.items()}, names))
body.append('ideal G = std(I); if (reduce(RHS, G) != 0) { print("NOTMEMBER"); quit; }')
body.append('matrix T = lift(I, ideal(RHS));')
body.append('int i; poly q; poly acc = 0; for (i = 1; i <= nrows(T); i++) { acc = acc + I[i] * T[i, 1]; }')
body.append('print("CHECK " + string(acc - RHS + 1));')
body.append('for (i = 1; i <= nrows(T); i++) { q = T[i, 1]; while (q != 0) { print("SUPP " + string(i) + " "'
            ' + string(leadexp(q))); q = q - lead(q); } }')
body.append('print("END"); quit;')
sing = supp_out + '.root.sing'
out = supp_out + '.root.out'
open(sing, 'w').write('\n'.join(body) + '\n')
rc, el, peak, why = run(sing, out, sec, 2.7)
txt = open(out).read().split('\n')
if 'NOTMEMBER' in txt:
    print('RESULT: the rhs is NOT in the ideal at t = %d mod %d: exceptional value of this system (mod p)' % (r, P))
    sys.exit(2)
assert 'END' in txt and 'CHECK 1' in txt, txt[:5]
sp = json.load(open(supp_in))
supp = [set(tuple(m) for m in s) for s in sp['support']]
only = [set() for s in supp]                                    # the support of the lift at the root alone
for l in txt:
    if l.startswith('SUPP '):
        _, i, e = l.split(None, 2)
        only[int(i) - 1].add(tuple(int(x) for x in e.split(',')))
spo = dict(sp)
spo['support'] = [[list(e) for e in sorted(s, key=lambda e: (-sum(e), [-x for x in e]))] for s in only]
spo['points'] = [dict(t0=r, P=P, note='root only')]
json.dump(spo, open(supp_out.replace('.json', '.rootonly.json'), 'w'))
print('root-only support: %d unknowns' % sum(len(s) for s in only))
n0 = sum(len(s) for s in supp)
for l in txt:
    if l.startswith('SUPP '):
        _, i, e = l.split(None, 2)
        supp[int(i) - 1].add(tuple(int(x) for x in e.split(',')))
spl = [sorted(s, key=lambda e: (-sum(e), [-x for x in e])) for s in supp]
sp['support'] = [[list(e) for e in s] for s in spl]
sp['points'] = sp['points'] + [dict(t0=r, P=P, note='root of the degree-%d factor of D (%s)' % (deg, os.path.basename(certf)),
                                    seconds=round(el, 1), peak_gb=round(peak, 2))]
json.dump(sp, open(supp_out, 'w'))
print('RESULT: support %d -> %d unknowns (lift at the root: %.1f s)' % (n0, sum(len(s) for s in spl), el))
