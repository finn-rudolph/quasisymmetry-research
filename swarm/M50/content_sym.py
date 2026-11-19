"""M50: parameter content (gcd over Q[h0,g0,s0] of the coefficients in the jets) of every symbolic raw condition,
e50 (runs/line_sym.json.out) and qexp (swarm/M31/runs/i3_L10.json); prints the non-monomial contents."""
import os, json
from fractions import Fraction
import flint
from flint import Ordering
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
PARS = ['h0', 'g0', 's0']
pctx = flint.fmpq_mpoly_ctx.get(PARS, ordering=Ordering.degrevlex)
def contents(names, polys):
    ip = [names.index(p) for p in PARS]
    out = []
    for p in polys:
        by = {}
        for ek, cs in p.items():
            ex = [int(e) for e in ek.split(',')]
            jm = tuple(e for i, e in enumerate(ex) if i not in ip)
            c = Fraction(cs)
            by.setdefault(jm, {})[tuple(ex[i] for i in ip)] = flint.fmpq(c.numerator, c.denominator)
        g = None
        for v in by.values():
            f = pctx.from_dict(v)
            g = f if g is None else g.gcd(f)
        out.append(g)
    return out
E = json.load(open(os.path.join(HERE, 'runs', 'line_sym.json.out')))
Q = json.load(open(os.path.join(ROOT, 'swarm', 'M31', 'runs', 'i3_L10.json')))
for tag, names, labs, sts, polys in (('e50', E['names'], E['labels'], E['stages'], E['polys']),
                                     ('qexp', Q['names'], [c[1] for c in Q['conds']], [c[0] for c in Q['conds']], [c[2] for c in Q['conds']])):
    cs = contents(names, polys)
    nonmono = [(st, lab, str(c.factor())) for st, lab, c in zip(sts, labs, cs) if c is not None and len(c) > 1]
    print(tag, 'rows with non-monomial parameter content:', nonmono)
    print(tag, 'rows with monomial content != 1:', [(st, lab, str(c)) for st, lab, c in zip(sts, labs, cs) if c is not None and len(c) == 1 and not c.is_constant()])
