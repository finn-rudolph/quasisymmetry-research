# Last updated 2026-11-19 16:45 by M59
"""export_check.py (K57): the exact export over Q[h, s] (ax0_q59.py = M53's ax0_q.py, prime 0) reduced mod p against
the mod-p export of M34's original driver (ax0_par59.py = M34's ax0_par.py, output path only; the cluster job AX0M2i's
command), for EVERY polynomial the statement uses:
  (1) the 45 equations: equal as sets of polynomials up to non-zero scalars (each made monic);
  (2) the guard g_M (row T2*gM - 1 of the msolve file): equal up to a non-zero scalar;
  (3) the parameter guards: the exact export's guard list is {h, s}; the msolve file has T3*s - 1, T4*h - 1 and
      T5*(product of the guards) - 1 with that product = h*s.
Own parser for the msolve file (no qslib).  usage: export_check.py EXPORT.json MSFILE"""
import sys, json, re
from fractions import Fraction
from flint import nmod_mpoly_ctx, Ordering

E = json.load(open(sys.argv[1]))
txt = open(sys.argv[2]).read()
lines = txt.split('\n')
vs = lines[0].strip().split(',')
P = int(lines[1].strip())
body = ''.join(lines[2:]).replace(' ', '')
rows = [r for r in body.split(',') if r]
ctx = nmod_mpoly_ctx.get(vs, P, Ordering.degrevlex)


def parse_row(s):
    d = {}
    for term in s.split('+'):
        assert term and '-' not in term, term
        parts = term.split('*')
        if re.fullmatch(r'\d+', parts[0]):
            c, mons = int(parts[0]), parts[1:]
        else:
            c, mons = 1, parts
        e = [0] * len(vs)
        for m in mons:
            v, _, k = m.partition('^')
            e[vs.index(v)] += int(k) if k else 1
        d[tuple(e)] = (d.get(tuple(e), 0) + c) % P
    return ctx.from_dict({k: v for k, v in d.items() if v})


def from_export(terms):
    names = E['names']
    d = {}
    for es, c in terms.items():
        e = [int(x) for x in es.split(',')]
        ee = [0] * len(vs)
        for j, n in enumerate(names):
            if e[j]:
                assert n in vs, 'variable %s of the export is not in the msolve file' % n
                ee[vs.index(n)] = e[j]
        q = Fraction(c)
        assert q.denominator % P, 'denominator divisible by P'
        d[tuple(ee)] = (d.get(tuple(ee), 0) + q.numerator * pow(q.denominator, -1, P)) % P
    return ctx.from_dict({k: v for k, v in d.items() if v})


def monic(f):
    return f * pow(int(f.leading_coefficient()), -1, P)


T = {v: vs.index(v) for v in vs if v.startswith('T')}
base, grow = [], {}
for r in rows:
    f = parse_row(r)
    used = [v for v, j in T.items() if any(m[j] for m in f.monoms())]
    if not used:
        base.append(f)
    else:
        assert len(used) == 1, used
        grow[used[0]] = f
ok = True
A = sorted(str(monic(from_export(t))) for t in E['equations'])
B = sorted(str(monic(f)) for f in base)
r1 = A == B
ok &= r1
print('(1) %d exact equations mod %d vs %d base rows of the msolve file: %s' % (len(A), P, len(B), 'EQUAL' if r1 else 'DIFFERENT'))
# (2) T2 row = T2 * gM_p - 1
g = grow['T2']
one = ctx.from_dict({(0,) * len(vs): 1})
jt = vs.index('T2')
gp = {}
for m, c in zip(g.monoms(), g.coeffs()):
    if m[jt]:
        assert m[jt] == 1
        mm = list(m)
        mm[jt] = 0
        gp[tuple(mm)] = int(c)
    else:
        assert all(x == 0 for x in m) and int(c) == P - 1, 'T2 row: unexpected term'
gM_p = ctx.from_dict(gp)
r2 = monic(from_export(E['gM'])) == monic(gM_p)
ok &= r2
print('(2) gM: exact export mod %d %s the T2 row of the msolve file (up to a scalar); %d terms' % (
    P, 'EQUALS' if r2 else 'DIFFERS FROM', len(gM_p)))
# (3) guards
x = {v: ctx.from_dict({tuple(1 if w == v else 0 for w in vs): 1}) for v in vs}
exp3 = {'T3': x['T3'] * x['s'] - one, 'T4': x['T4'] * x['h'] - one, 'T5': x['T5'] * x['h'] * x['s'] - one}
r3 = sorted(E['guards']) == ['h', 's'] and all(grow.get(k) == v for k, v in exp3.items()) and set(grow) == {'T2', 'T3', 'T4', 'T5'}
ok &= r3
print('(3) guards: exact export %s; msolve rows T3*s-1, T4*h-1, T5*h*s-1 present and nothing else: %s' % (E['guards'], r3))
print('RESULT (K57 export check at %d): %s' % (P, 'ALL EQUAL' if ok else 'MISMATCH'))
sys.exit(0 if ok else 1)
