"""Exact scalar-block pivots for a configurable normalized mode model.

This only computes minors; no branch division or existence claim occurs.
Run through swarm/sw run X30, with a slot from the lane parent.
"""
import argparse
import itertools
import json
import time
from pathlib import Path

import sympy as s

parser = argparse.ArgumentParser()
parser.add_argument('--source', required=True)
parser.add_argument('--output', required=True)
args = parser.parse_args()
assert Path(args.output).is_relative_to(Path('swarm/X30'))
data = json.loads(Path(args.source).read_text())
start = time.time()
symbols = {name: s.Symbol(name) for name in data['variables']}
blocks = {2: 'c20 c2c', 3: 'c31 c33 J K', 4: 'c40 c42 c44 Q'}
result = {}
for n, names in blocks.items():
    variables = tuple(symbols[name] for name in names.split())
    records = [rec for rec in data['equations'] if rec['order'] == n and rec['key'][3] <= 1]
    rows = [s.sympify(rec['equation'], locals=symbols) for rec in records]
    matrix, rhs = s.linear_eq_to_matrix(rows, variables)
    minors = []
    for ids in itertools.combinations(range(len(rows)), len(variables)):
        determinant = s.factor(matrix[list(ids), :].det(method='domain-ge'))
        minors.append({'rows': list(ids), 'determinant': str(determinant)})
        print('order', n, 'rows', ids, 'determinant', determinant, flush=True)
    result[str(n)] = {'variables': names.split(), 'keys': [rec['key'] for rec in records],
                      'matrix': [[str(c) for c in row] for row in matrix.tolist()], 'minors': minors}
out = {'source': args.source, 'exact': True, 'blocks': result, 'seconds': time.time() - start}
Path(args.output).write_text(json.dumps(out, indent=2) + '\n')
print('EXACT PIVOTS COMPLETE seconds', round(time.time() - start, 3), flush=True)
