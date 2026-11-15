"""Compare every Laurent-generator coefficient with the audited field model.

Run only through swarm/sw run X30. This checks every terminal sector,
including negative Fourier modes and quadratic means, by exact Laurent
coefficient dictionaries. No division by an exceptional factor occurs.
"""
import argparse
import gzip
import hashlib
import json
import pickle
import time
from pathlib import Path

import sympy as s
from sympy.polys.domains import QQ_I

parser = argparse.ArgumentParser()
parser.add_argument('--field', default='swarm/X30/runs/audit_normalized_mode2_e2_n4.pkl.gz')
parser.add_argument('--laurent', default='swarm/X30/runs/audit_laurent_mode2_e2_n4.pkl.gz')
parser.add_argument('--output', default='swarm/X30/runs/scope_laurent_mode2_comparison.json')
args = parser.parse_args()
assert Path(args.output).is_relative_to(Path('swarm/X30'))
start = time.time()
names = 'y nu p w c20 c2c c31 c33 c40 c42 c44 J Q K k2 T'.split()
symbols = s.symbols(' '.join(names))
symbol_set = set(symbols)


def read(path):
    with gzip.open(path, 'rb') as fp:
        raw = pickle.load(fp)
    return {(n, tuple(key)): c for n, rr in raw['constraints'] for key, c in rr.items() if c != 0}


def laurent_dict(expr):
    result = {}
    for term in s.Add.make_args(s.expand(expr)):
        powers = term.as_powers_dict()
        monomial = tuple(powers.pop(v, s.Integer(0)) for v in symbols)
        assert all(v.is_Integer for v in monomial)
        assert all(v >= 0 for v in monomial[2:]), ('unexpected inverse', term)
        coefficient = s.Mul(*(base ** exponent for base, exponent in powers.items()))
        assert not coefficient.free_symbols, ('unrecognized coefficient symbol', coefficient)
        coefficient = QQ_I.convert(coefficient)
        monomial = tuple(int(v) for v in monomial)
        result[monomial] = result.get(monomial, QQ_I.zero) + coefficient
    return {key: value for key, value in result.items() if value}


field, laurent = read(args.field), read(args.laurent)
assert field.keys() == laurent.keys(), ('terminal sectors differ', sorted(field.keys() ^ laurent.keys()))
records = []
for key in sorted(field):
    left, right = laurent_dict(field[key]), laurent_dict(laurent[key])
    assert left == right, ('coefficient mismatch', key)
    digest = hashlib.sha256(repr(sorted((k, str(v)) for k, v in left.items())).encode()).hexdigest()
    records.append({'order': key[0], 'key': list(key[1]), 'terms': len(left), 'sha256': digest})
    print('PASS', key, 'terms', len(left), 'seconds', round(time.time() - start, 3), flush=True)
out = {'verified': True, 'comparison': 'every exact Laurent coefficient of every terminal sector',
       'field': args.field, 'laurent': args.laurent,
       'source_sha256': {name: hashlib.sha256(Path(name).read_bytes()).hexdigest()
                         for name in (args.field, args.laurent)},
       'variables': names, 'records': records, 'elapsed_seconds': time.time() - start}
Path(args.output).write_text(json.dumps(out, indent=2) + '\n')
print('EXACT FULL COEFFICIENT COMPARISON PASS', len(records), 'sectors', flush=True)
