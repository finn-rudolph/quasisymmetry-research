"""
Write the polynomial Phat = 4i P of the statement (statement_P.txt), grouped by the constants.
P := kappa^-6 E1 - c_a0 * J  (w = 1), where E1 is M126's (Prop 7.12(a)), J = 2 aG I + a0 and c_a0 the coefficient of a0 in
kappa^-6 E1; so a0 does not occur.  Variables: p0..p4 = p, p', ..., p'''' with p = kappa'/kappa + i tau; q0..q4 their
complex conjugates; u = kappa^-2; m; constants aF, aG, dFG, dGG, eta, aFF, aFFF.  I is sqrt(-1).
Run: swarm/sw run X59 swarm/X59/brief/statement_poly.py   (after limit_system.py, to_log.py, appendix.py, reduce.py, p1form.py)
"""
import os
import sys
import pickle
from fractions import Fraction as Fr

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', 'M126', 'lane', 'code')))
from dalg import P  # noqa: E402

D = pickle.load(open(os.path.join(HERE, 'p1forms.pkl'), 'rb'))
Pc = P(D['P1Jc']) * P.const(4) * P.var('I')      # statement normalisation: Phat = 4i P
consts = ['aF', 'aG', 'dFG', 'dGG', 'eta', 'aFF', 'aFFF']
assert 'a0' not in Pc.vars()
order = ['u', 'm'] + [f'p{j}' for j in range(6)] + [f'q{j}' for j in range(6)]
rank = {v: i for i, v in enumerate(order)}


def term(cf, mono):
    """cf: Fraction times I^k"""
    fac = '*'.join(v if e == 1 else f'{v}**{e}' for v, e in sorted(mono, key=lambda ve: rank[ve[0]]))
    return cf, fac


def fmt_group(d):
    items = []
    for mono, cf in d.items():
        dd = dict(mono)
        im = dd.pop('I', 0) % 2
        mono2 = tuple(sorted(dd.items()))
        items.append((mono2, Fr(cf), im))
    items.sort(key=lambda t: (sum(e for v, e in t[0] if v[0] in 'pq'), sum(e * (int(v[1:]) + 1) for v, e in t[0] if v[0] in 'pq'),
                              [(rank[v], -e) for v, e in t[0]], t[2]))
    toks = []
    for mono, cf, im in items:
        fac = '*'.join(v if e == 1 else f'{v}**{e}' for v, e in sorted(mono, key=lambda ve: rank[ve[0]]))
        a = abs(cf)
        cs = '' if a == 1 else (f'{a}' if a.denominator == 1 else f'({a})')
        parts = [x for x in (cs, 'I' if im else '', fac) if x]
        body = '*'.join(parts) if parts else '1'
        toks.append(('-' if cf < 0 else '+', body))
    s = ''
    for k, (sg, body) in enumerate(toks):
        s += (('-' if sg == '-' else '') + body) if k == 0 else f' {sg} {body}'
    return s


groups = {}
for mono, cf in Pc.d.items():
    key = tuple((v, e) for v, e in mono if v in consts)
    rest = tuple((v, e) for v, e in mono if v not in consts)
    groups.setdefault(key, {})[rest] = groups.get(key, {}).get(rest, 0) + cf
gorder = sorted(groups, key=lambda k: (sum(e for _, e in k), [consts.index(v) for v, _ in k]))
lines = []
for k in gorder:
    cname = '*'.join(v if e == 1 else f'{v}**{e}' for v, e in k)
    body = fmt_group(groups[k])
    lines.append((cname, body, len(groups[k])))


def wrap(s, ind='      '):
    out, line = [], ''
    for tok in s.split(' '):
        if len(line) + len(tok) + 1 > 112:
            out.append(line)
            line = ind + tok
        else:
            line = (line + ' ' + tok) if line else tok
    out.append(line)
    return '\n'.join(out)


txt = 'Phat = (\n'
for cname, body, n in lines:
    if cname:
        txt += wrap(f'  + {cname}*( {body} )') + '\n'
    else:
        txt += wrap(f'    {body}') + '\n'
txt += ')\n'
open(os.path.join(HERE, 'statement_P.txt'), 'w').write(txt)
print(txt)
print("groups:", [(c, n) for c, _, n in lines], "total terms", Pc.nterms())
