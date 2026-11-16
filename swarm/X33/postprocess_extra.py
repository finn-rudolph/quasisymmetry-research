"""Constant row combinations eliminate the last two zero-branch affine tails.

Run only through swarm/sw run X33. Every row identity and pivot is checked
in the stated finite field. No solver is launched and no guard is added.
"""
import argparse
import hashlib
import json
from flint import nmod_mat
from postprocess_pressure import HERE, load_completed_zero
from export_solver import main as solver_export


def eliminate(model, name):
    index = model.names.index(name)
    coefficients = []
    for equation in model.eqs:
        assert equation.degrees()[index] <= 1
        coefficients.append(equation.derivative(index))
    dictionaries = [poly.to_dict() for poly in coefficients]
    monomials = sorted(set().union(*(set(poly) for poly in dictionaries)) | {(0,)*len(model.names)})
    count = len(model.eqs)
    rows = [[int(poly.get(monomial, 0)) for poly in dictionaries] + [int(not any(monomial))]
            for monomial in monomials]
    matrix, rank = nmod_mat(rows, model.prime).rref()
    multipliers = [0]*count
    for row in range(len(rows)):
        pivot = next((j for j in range(count) if matrix[row, j]), None)
        if pivot is None:
            assert not matrix[row, count], 'No constant row combination exists; do not add a new guard'
        else:
            multipliers[pivot] = int(matrix[row, count])
    one = model.C.constant(1)
    assert sum((coefficient*value for coefficient, value in zip(coefficients, multipliers)),
               model.C.constant(0)) == one
    combination = sum((equation*value for equation, value in zip(model.eqs, multipliers)),
                      model.C.constant(0))
    assert combination.derivative(index) == one
    rhs = -(combination-model.C.gen(index))
    assert rhs.degrees()[index] <= 0
    assert not model.substitute_one(combination, index, rhs)
    # Replacing this row by the combination is invertible: its multiplier
    # is a nonzero scalar. Once its pivot is solved, the row can be removed.
    dropped = next(j for j, value in enumerate(multipliers) if value)
    dropped_multiplier = multipliers[dropped]
    del model.eqs[dropped]
    model.apply_one(index, rhs)
    model.eqs = [equation for equation in model.eqs if equation]
    assert all(equation.degrees()[index] <= 0 for equation in model.eqs)
    report = {'variable': name, 'row_multipliers': multipliers,
              'dropped_row': dropped, 'dropped_multiplier': dropped_multiplier,
              'constant_coefficient_identity_verified': True,
              'substituted_combination_zero_verified': True,
              'remaining_equations': len(model.eqs)}
    print('EXTRA_CONSTANT_ROW_ELIMINATION_PASS', json.dumps(report), flush=True)
    return report


def process(prime):
    source = HERE / 'runs' / f'reduced_zero_pressure_p{prime}_L10.json'
    model, data, files = load_completed_zero(source)
    assert data['prime'] == prime and len(model.eqs) == 29
    records = [eliminate(model, name) for name in ('k6_5', 'k7_5')]
    assert len(model.eqs) <= 27
    tag = f'reduced_zero_low_p{prime}'
    model.export(tag+'_L10')
    target = HERE / 'runs' / (tag+'_L10.json')
    updated = json.loads(target.read_text())
    updated['extra_third_transfer_eliminations'] = records
    updated['extra_postprocess_provenance'] = {
        'source': str(source.relative_to(HERE)),
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'equation_source_parts': files,
        'meaning': 'Two invertible constant row operations and affine unit pivots; no new guard.'}
    assert updated['physical_variable_count'] <= 23
    target.write_text(json.dumps(updated, indent=2)+'\n')
    solver_export([str(target), '--tag', tag, '--output-dir',
                   str(HERE / 'cluster' / 'generated_reduced')])
    print('LOW_CORE_POSTPROCESS_PASS', prime, len(model.eqs), updated['physical_variable_count'], flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--primes', default='32003,32009')
    args = parser.parse_args()
    for prime in map(int, args.primes.split(',')):
        process(prime)
