"""Exact all-eta normalization of raw near-circle necessary equations.

Read-only source; all products written under swarm/X30/runs/scope_*.
Run only with swarm/sw run X30, after permission for lane's heavy slot.
No solver is launched. The source generator's 17 necessary sectors are
normalized with only eta*nu != 0, retaining all exceptional divisors.
"""
import argparse
import gzip
import json
import math
import pickle
from pathlib import Path
import time

import sympy as s

parser = argparse.ArgumentParser()
parser.add_argument('--source', default='swarm/X30/runs/eta_mode2_etaNuP_e2_n4.pkl.gz')
parser.add_argument('--prefix', default='swarm/X30/runs/scope_eta_mode2_raw')
args = parser.parse_args()
assert Path(args.prefix).is_relative_to(Path('swarm/X30'))
start = time.time()
opener = gzip.open if args.source.endswith('.gz') else open
with opener(args.source, 'rb') as f:
    raw = pickle.load(f)

direct = 'y' in raw
old_names = ('y nu p w c20 c2c c31 c33 c40 c42 c44 J Q K k2 T'.split() if direct else
             'eta nu P z b20 b2c b31 b33 b40 b42 b44 j P2 I4 k2 t2'.split())
old = tuple(s.Symbol(name) for name in old_names)
eta, nu = old[:2]
new_names = 'sat T K2 Q c44 c42 c40 K J c33 c31 c2c c20 p w x y'.split()
new = tuple(s.Symbol(name) for name in new_names)
new_index = {name: i for i, name in enumerate(new_names)}
weights = {
    'eta': (1, 0, None), 'nu': (0, 1, None),
    'P': (2, 0, 'p'), 'z': (-2, 1, 'w'),
    'b20': (2, 0, 'c20'), 'b2c': (2, 0, 'c2c'),
    'b31': (3, 0, 'c31'), 'b33': (3, 0, 'c33'),
    'b40': (4, 0, 'c40'), 'b42': (4, 0, 'c42'), 'b44': (4, 0, 'c44'),
    'j': (2, 1, 'J'), 'P2': (4, 0, 'Q'), 'I4': (0, 1, 'K'),
    'k2': (0, 0, 'K2'), 't2': (-2, 1, 'T'),
}
if direct:
    weights={name:(0,0, 'K2' if name=='k2' else name) for name in old_names}
    weights['nu']=(0,1,None)

def primitive(items):
    """Clear only nonzero rational content, retaining every polynomial factor."""
    common = s.ilcm(*(c.q for c in items.values())) if len(items) > 1 else next(iter(items.values())).q
    ints = {m: int(c * common) for m, c in items.items()}
    g = math.gcd(*(abs(c) for c in ints.values()))
    if ints[max(ints)] < 0:
        g = -g
    return {m: c // g for m, c in ints.items()}, s.Rational(g, common)

records = []
for n, rr in raw['constraints']:
    for key, c in sorted(rr.items()):
        i, l, m, ep = key
        if (ep, m) not in ((0, 0), (1, 1), (2, 2)) or c == 0:
            continue
        num, den = s.fraction(s.cancel(c))
        dp = s.Poly(den, *old, domain=s.QQ_I)
        assert len(dp.terms()) == 1, ('nonmonomial denominator', n, key, den)
        dexp, dc = dp.terms()[0]
        assert all(v == 0 for v in dexp[2:]), ('additional denominator factor', n, key, den)
        pp = s.Poly(num, *old, domain=s.QQ_I)
        terms = pp.terms()
        if all(s.im(co) == 0 for _, co in terms):
            phase = s.Integer(1)
        else:
            assert all(s.re(co) == 0 for _, co in terms), ('mixed phase', n, key)
            phase = s.I
        transformed = {}
        for powers, coefficient in terms:
            ee = vv = 0
            mm = [0] * len(new_names)
            for name, power in zip(old_names, powers):
                a, b, target = weights[name]
                ee += a * power
                vv += b * power
                if target is not None:
                    mm[new_index[target]] += power
            kk = (ee, vv, tuple(mm))
            transformed[kk] = transformed.get(kk, s.Integer(0)) + s.Rational(coefficient / phase)
        transformed = {k: c for k, c in transformed.items() if c}
        emin = min(k[0] for k in transformed)
        vmin = min(k[1] for k in transformed)
        collected = {}
        for (ee, vv, mm), coefficient in transformed.items():
            assert (ee - emin) % 4 == 0, ('eta parity failure', n, key, ee, emin)
            assert (vv - vmin) % 2 == 0, ('nu parity failure', n, key, vv, vmin)
            mm = list(mm)
            mm[new_index['y']] += (ee - emin) // 4
            mm[new_index['x']] += (vv - vmin) // 2
            mm = tuple(mm)
            collected[mm] = collected.get(mm, s.Integer(0)) + coefficient
        collected = {k: c for k, c in collected.items() if c}
        collected, content = primitive(collected)
        poly = s.Poly.from_dict(collected, new, domain=s.ZZ).as_expr()
        rec = {'order': n, 'key': list(key), 'source_denominator': str(den),
               'phase': str(phase), 'removed_eta_power': emin,
               'removed_nu_power': vmin, 'rational_content': str(content),
               'equation': str(poly),
               'terms': [[int(co), [int(power) for power in mo]]
                         for mo, co in sorted(collected.items(), reverse=True)]}
        records.append(rec)
        print('normalized', n, key, 'terms', len(collected), 'eta_power', emin,
              'nu_power', vmin, 'elapsed', round(time.time()-start, 3), flush=True)

expected=17 if any(key[3]==2 for _,rr in raw['constraints'] for key in rr) else 11
assert len(records) == expected, ('unexpected sector count', len(records),expected)
eqs = [s.sympify(rec['equation'], locals=dict(zip(new_names, new))) for rec in records]
guard = s.Symbol('sat') * s.Symbol('x') * s.Symbol('y') - 1
eqs.append(guard)
metadata = {'source': args.source, 'source_type':'direct normalized' if direct else 'original eta', 'variables': new_names,
    'substitutions': {'P': 'eta^2*p', 'z': 'nu*w/eta^2',
        'b20': 'eta^2*c20', 'b2c': 'eta^2*c2c', 'b31': 'eta^3*c31',
        'b33': 'eta^3*c33', 'b40': 'eta^4*c40', 'b42': 'eta^4*c42',
        'b44': 'eta^4*c44', 'j': 'eta^2*nu*J', 'I4': 'nu*K',
        'P2': 'eta^4*Q', 'k2': 'K2', 't2': 'nu*T/eta^2'},
    'parameter_identifications': {'x': 'nu^2', 'y': 'eta^4'},
    'guard': str(guard), 'equations': records,
    'evidence': 'exact rational polynomial normalization; no solve asserted'}
metadata['term_format'] = '[integer coefficient, powers in variable order]'
encoded = json.dumps(metadata, separators=(',', ':'))
assert len(encoded.encode()) < 2_000_000
Path(args.prefix+'.json').write_text(encoded)
rendered = [str(s.expand(e)).replace('**', '^') for e in eqs]
# msolve does not parse parentheses: fully expanded polynomials only.
assert all('(' not in e and ')' not in e for e in rendered)
Path(args.prefix+'.ms').write_text(','.join(new_names)+'\n0\n'+',\n'.join(rendered)+'\n')
Path(args.prefix+'.sing').write_text(
    'ring r=0,('+','.join(new_names)+'),dp;\nideal I=\n'+',\n'.join(rendered)+
    ';\nideal G=std(I);\nG;\nquit;\n')
print('EXACT NORMALIZATION PASS:',expected,'equations; guard eta*nu != 0 only', flush=True)
print('REAL INTERPRETATION: x>0, y>0, all remaining variables real', flush=True)
print('w=0 and exceptional triangular divisors retained', flush=True)
print('complete elapsed', round(time.time()-start, 3), flush=True)
