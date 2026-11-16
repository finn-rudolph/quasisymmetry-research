"""Independent exact point checks for an X33 export and reconstruction.

Run only through swarm/sw run X33. This does NOT call random jets solutions.
It checks reconstruction/chart evaluation, independent X24 cleared circuits,
M19 original residuals, Model.residual, and the Model.symbol transformation.
Only writes its requested report inside swarm/X33/runs/.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import gzip
import json
from pathlib import Path
import random
import re
import sys
import time

import numpy as np
from flint import nmod_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from model import Model
sys.path.insert(0, 'swarm/M19')
from cart import Cart


def scalar(value, prime):
    q = Fraction(str(value))
    return q.numerator * pow(q.denominator, -1, prime) % prime


def parse_polynomial(s, names, prime):
    """Read expanded FLINT text without eval or FLINT's expression parser."""
    index = {name: i for i, name in enumerate(names)}
    ans = []
    for token in re.findall(r'[+-]?[^+-]+', s.replace(' ', '')):
        sign = -1 if token.startswith('-') else 1
        token = token.lstrip('+-')
        coef = sign
        powers = []
        for factor in token.split('*'):
            if '^' in factor:
                name, power = factor.split('^')
                powers.append((index[name], int(power)))
            elif factor in index:
                powers.append((index[factor], 1))
            else:
                coef = coef * scalar(factor, prime) % prime
        if coef % prime:
            ans.append((coef % prime, powers))
    return ans


def evaluate(pol, values, prime):
    value = 0
    for coef, powers in pol:
        term = coef
        for i, n in powers:
            term = term * pow(values[i], n, prime) % prime
        value = (value + term) % prime
    return value


def evaluate_terms(terms, values, prime):
    ans = 0
    for exponents, coefficient in terms:
        term = scalar(coefficient, prime)
        for i, n in enumerate(exponents):
            if n:
                term = term * pow(values[i], n, prime) % prime
        ans = (ans + term) % prime
    return ans


def coordinate_key(kind, level, component, monomial):
    return (kind, level, component, tuple(monomial))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('manifest')
    ap.add_argument('--trials', type=int, default=3)
    ap.add_argument('--seed', type=int, default=330033)
    ap.add_argument('--report', default='validation.json')
    ap.add_argument('--prime', type=int, default=None, help='Reduce an exact-Q artifact at this prime')
    args = ap.parse_args()
    started = time.time()
    path = Path(args.manifest)
    data = json.loads(path.read_text())
    prime, stage = int(data['prime']), int(data['stage'])
    if args.prime is not None:
        assert prime in (0,args.prime),'Cannot reinterpret a different modular artifact'
        prime=args.prime
    assert prime > 11, 'This validator is for modular exports.'
    reconstruction_path = path.with_suffix('.reconstruction.json')
    if reconstruction_path.exists():
        reconstruction = json.loads(reconstruction_path.read_text())
    else:
        with gzip.open(str(reconstruction_path) + '.gz', 'rt') as f:
            reconstruction = json.load(f)
    names = reconstruction['all_variables']
    assert names == data['all_variables']
    jet_strings = []
    for filename in reconstruction['jet_files']:
        jp=path.parent / filename
        if not jp.exists() and Path(str(jp)+'.gz').exists():jp=Path(str(jp)+'.gz')
        raw=gzip.decompress(jp.read_bytes()).decode() if jp.suffix=='.gz' else jp.read_text()
        jet_strings.extend(json.loads(raw))
    assert [i for i, _ in jet_strings] == list(range(len(jet_strings)))
    jet = [parse_polynomial(s, names, prime) for _, s in jet_strings]
    chart_map = [parse_polynomial(s, names, prime) for s in reconstruction['chart_map']]
    W = parse_polynomial(data['ranktwo'], names, prime)
    chart = json.loads(Path('swarm/X24/runs/chart29_generic.json').read_text())
    sources = []
    for max_stage in range(stage, 12):
        S = Cart(max_stage, prime)
        if S.nunk == len(jet):
            break
    else:
        raise AssertionError('Unknown reconstruction column ordering/length')
    circuit_stage = 10 if max_stage <= 10 else 11
    refpath = Path(f'swarm/X24/runs/core_stage{circuit_stage}_generic.json')
    ref = json.loads(refpath.read_text())
    nodes = []
    # X24's manifest records chunks in its nodes member; reject guessed layouts.
    spec = ref['nodes']
    chunks = spec['chunks'] if isinstance(spec, dict) else spec
    for chunk in chunks:
        filename = chunk['file'] if isinstance(chunk, dict) else chunk
        with gzip.open(refpath.parent / filename, 'rt') as f:
            nodes.extend(json.load(f))
    by_column = {}
    for i, (kind, lev, comp, mi) in enumerate(S.cols):
        mon = S.R.mons[mi] if kind in ('p', 'B') else (mi,)
        by_column[coordinate_key(kind, lev, comp, mon)] = i
    ref_columns = [by_column.get(coordinate_key(v['kind'], v['level'], v['component'], v['monomial']))
                   for v in ref['variables']]
    by_row = {}
    for i, (kind, lev, comp, mi) in enumerate(S.rows):
        by_row[coordinate_key(kind, lev, comp, S.R.mons[mi])] = i
    root_rows = []
    for row in ref['equations']:
        if row['level'] <= stage:
            key = coordinate_key(row['kind'], row['level'], row['component'], row['monomial'])
            root_rows.append((row['node'], by_row[key], row))
    C = nmod_mpoly_ctx.get(['audit_dummy'], prime, ordering='degrevlex')
    proxy = Model.__new__(Model)
    proxy.C, proxy.S, proxy.prime = C, S, prime
    proxy.stage = max_stage
    rng = random.Random(args.seed)
    records = []
    for trial in range(args.trials):
        point = [rng.randrange(prime) for _ in names]
        values = [evaluate(pol, point, prime) for pol in jet]
        old_chart_point = [evaluate(pol, point, prime) for pol in chart_map]
        for record in chart['coefficients']:
            expected = evaluate_terms(record['terms'], old_chart_point, prime)
            assert values[record['column']] == expected, ('low-chart mismatch', trial, record['column'])
        expectedW = evaluate_terms(chart['ranktwo_W'], old_chart_point, prime)
        assert evaluate(W, point, prime) == expectedW, ('chart W mismatch', trial)
        inputs = [values[j] if j is not None else 0 for j in ref_columns]
        cv = []
        for node in nodes:
            op = node[0]
            if op == 'c': value = node[1]
            elif op == 'v': value = inputs[node[1]]
            elif op == '+': value = cv[node[1]] + cv[node[2]]
            elif op == '*': value = cv[node[1]] * cv[node[2]]
            else: raise AssertionError(('unknown circuit operation', op))
            cv.append(int(value) % prime)
        assert cv[ref['ranktwo_guard']['node']] == expectedW, ('X24 circuit W mismatch', trial)
        X = np.array(values, dtype=np.int64)
        fields = S.fields(X)
        original = S.residual(X, fields)
        # Independent M19 inverse-series expressions, multiplied back by F.
        cleared = original.copy()
        for kind in ('E1', 'Q'):
            for comp in (range(3) if kind == 'E1' else range(1)):
                series = fields[kind][comp] if kind == 'E1' else fields[kind]
                product = S.R.mul(fields['F'], series)
                for i, row in enumerate(S.rows):
                    if row[0] == kind and row[2] == comp:
                        cleared[i] = product[row[3]]
        assert all(int(cleared[row]) == cv[root] for root, row, _ in root_rows), ('M19/X24 residual mismatch', trial)
        proxy.X = [C.constant(v) for v in values]
        for lev in range(2, stage + 1):
            direct = [int(v.coefficient(0)) if v else 0 for v in proxy.residual(lev)]
            rr = S.level_rows(lev)
            assert direct == cleared[rr].tolist(), ('Model/X24 cleared residual mismatch', trial, lev)
        # A directional test of every selected symbol row operation, without
        # importing Model's symbolic matrix assembly into the reference engine.
        symbol_levels = sorted(set([6, stage]))
        symbol_checked = []
        for lev in symbol_levels:
            M, piv, cc = proxy.symbol(lev)
            rr = S.level_rows(lev)
            direction = np.array([rng.randrange(prime) for _ in cc], dtype=np.int64)
            Y = X.copy()
            Y[cc] = (Y[cc] + direction) % prime
            change = (S.residual(Y)[rr] - original[rr]) % prime
            nc, nr = len(cc), len(rr)
            left = np.array([[int(M[i, j]) for j in range(nc)] for i in range(nr)], dtype=np.int64)
            transform = np.array([[int(M[i, nc+j]) for j in range(nr)] for i in range(nr)], dtype=np.int64)
            assert np.array_equal(left @ direction % prime, transform @ change % prime), ('symbol mismatch', trial, lev)
            symbol_checked.append(lev)
        records.append({'trial': trial, 'W': expectedW,
                        'low_chart_coefficients_equal': len(chart['coefficients']),
                        'cleared_rows_agree_all_three_engines': len(root_rows),
                        'symbol_levels_directionally_checked': symbol_checked,
                        'raw_original_residual_nonzeros': int(np.count_nonzero(original[S.rowlev <= stage])),
                        'point_is_not_claimed_to_be_a_solution': True})
        print(json.dumps(records[-1]), flush=True)
    report = {'format': 'X33 independent modular validation v1', 'manifest': str(path),
              'prime': prime, 'stage': stage, 'trials': records,
              'reference_circuit': str(refpath),
              'seconds': round(time.time() - started, 3),
              'scope': 'Exact finite-field point checks of representations and symbol. Not an ideal-equivalence certificate or existence claim.'}
    filename = args.report
    assert '/' not in filename and '..' not in filename
    (HERE / 'runs' / filename).write_text(json.dumps(report, indent=2) + '\n')
    print('VALIDATED', str(HERE / 'runs' / filename), flush=True)


if __name__ == '__main__':
    main()
