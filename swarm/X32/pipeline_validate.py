"""Independent scalar audits for X32; run only through swarm/sw run X32."""
import gzip
import json
from pathlib import Path
import random
import sys
import time

import numpy as np
from flint import fmpq_mpoly, fmpq_mpoly_ctx

sys.path.insert(0, 'swarm/M19')
from cart import Cart
sys.path.insert(0, 'swarm/X32')
from mhs_model import MHSModel
from symbol import invariant_masks, invariant_symbol


ROOT = Path('swarm/X32')
PARS = ['1', '2', '1', '1', '2', '1', '3']


def residue(c, prime):
    return int(c.numerator) * pow(int(c.denominator), -1, prime) % prime


def random_fields(stage, prime):
    rng = random.Random(stage * 100000 + prime)
    model = MHSModel(stage, PARS, prime)
    S = Cart(stage, p=prime)
    X = np.zeros(S.nunk, dtype=np.int64)
    for j, descriptor in enumerate(S.cols):
        if descriptor[1] <= 2:
            value = int(model.X[j].to_dict().get((0,)*len(model.names), 0))
        else:
            value = rng.randrange(prime) if model.cm[j] else 0
        X[j] = value
        model.X[j] = model.ctx.constant(value)
    _, fields = model.fields(stage)
    ref = S.fields(X)
    expected = dict(E1=[S.R.mul(ref['F'], e) for e in ref['E1']],
                    E2=ref['E2'], E3=ref['E3'], Q=S.R.mul(ref['F'], ref['Q']))
    count = 0
    for kind, lev, component, index in S.rows:
        got_field = fields[kind][component] if kind == 'E1' else fields[kind]
        got = got_field.get(S.R.mons[index], model.ctx.constant(0))
        assert got.is_constant()
        expected_field = expected[kind][component] if kind == 'E1' else expected[kind]
        assert int(got.to_dict().get((0,)*len(model.names), 0)) == int(expected_field[index]), (
            'cleared row mismatch', stage, prime, kind, lev, component, S.R.mons[index])
        count += 1
    return dict(stage=stage, prime=prime, all_original_rows=count, matched=True)


def symbols(stage, prime):
    S = Cart(stage, p=prime)
    ri, ci, A, M, piv = invariant_symbol(S, stage, 1)
    X = np.zeros(S.nunk, dtype=np.int64)
    for j, (kind, lev, comp, index) in enumerate(S.cols):
        if lev == 1:
            if kind == 'p': X[j] = int(S.R.mons[index] == (1,0,0))
            elif kind == 'B': X[j] = int(comp == 2)
            elif kind == 'c': X[j] = 1
    base = S.residual(X)
    for k, j in enumerate(ci):
        X[j] = 1
        delta = (S.residual(X)[ri] - base[ri]) % prime
        X[j] = 0
        want = np.array([residue(A[i,k], prime) for i in range(len(ri))], dtype=np.int64)
        assert np.array_equal(delta, want), ('symbol mismatch', stage, prime, S.cols[j])
    return dict(stage=stage, prime=prime, rows=len(ri), columns=len(ci),
                rank=len(piv), kernel=len(ci)-len(piv), all_columns_matched=True)


def chart_specializations(prime, trials=3):
    path = ROOT/'runs/generic_p0_L6.jet0.json.gz'
    with gzip.open(path, 'rt') as stream:
        data = json.load(stream)
    ctx = fmpq_mpoly_ctx.get(data['names'], ordering='degrevlex')
    polynomials = [fmpq_mpoly(text, ctx).to_dict() for text in data['X']]
    assert not data['equations']
    S = Cart(6, p=prime)
    rng = random.Random(prime + 600)
    for trial in range(trials):
        values = [rng.randrange(prime) for _ in data['names']]
        X = np.zeros(S.nunk, dtype=np.int64)
        for j, polynomial in enumerate(polynomials):
            total = 0
            for monomial, coefficient in polynomial.items():
                term = residue(coefficient, prime)
                for value, power in zip(values, monomial):
                    if power: term = term * pow(value, power, prime) % prime
                total = (total + term) % prime
            X[j] = total
        residual = S.residual(X)
        assert not residual.any(), ('exact-Q chart specialization failed', prime, trial,
                                    [S.rows[j] for j in np.flatnonzero(residual)[:5]])
    return dict(prime=prime, trials=trials, chart_parameters=len(data['names']),
                all_original_rows=S.neq, exact_Q_chart_modular_specializations_match=True)


def main():
    start = time.time()
    results = dict(cleared_fields=[], symbols=[], rational_chart=[])
    for prime in (32003, 32009):
        for stage in (3, 6, 12):
            record = random_fields(stage, prime)
            results['cleared_fields'].append(record)
            print('FIELDS', json.dumps(record), flush=True)
        for stage in (3, 6, 12):
            record = symbols(stage, prime)
            results['symbols'].append(record)
            print('SYMBOL', json.dumps(record), flush=True)
        record = chart_specializations(prime)
        results['rational_chart'].append(record)
        print('CHART', json.dumps(record), flush=True)
    results['seconds'] = time.time() - start
    results['counts_reconciled'] = '24 at fixed second jet + 6 second-jet coordinates + 1 C0 = M19 31'
    (ROOT/'runs/pipeline_validate.json').write_text(json.dumps(results, indent=2)+'\n')
    print('ALL_PIPELINE_AUDITS_PASS', results['seconds'], flush=True)


if __name__ == '__main__':
    main()
