"""Light exact audit of the concrete a0 stage-ten exclusion chain.

No Groebner basis, matrix rank, determinant, or large LA product is run.
The separate dual_certificate --verify-only performs those final checks.
"""
import hashlib
import json
from pathlib import Path
import time
from flint import fmpq, fmpq_mpoly, fmpq_mpoly_ctx

from dual_certificate import expanded_record, input_columns, load_basis, free_rows, normalized_check
from artifacts import equations, read_json

OUT = Path('swarm/X29/runs')
started = time.time()
source_path = OUT/'a0_s_Q_L10.json'
core_path = OUT/'a0_alt_Q_L10.json'
dual_path = OUT/'a0_alt_dual.json'
source, core = read_json(source_path), read_json(core_path)
dual = json.loads(dual_path.read_text())
assert source['prime'] == core['prime'] == 0
assert source['stage'] == core['stage'] == 10
assert source['stats'][-1]['level'] == 10
assert source['stats'][-1]['compatibility_only'] is False
chart = source['invariant_chart']
assert chart['a_zero_covered'] and chart['low_parameter_names'] == ['s']
assert chart['fixed_parameters'] == {'a': '0', 'h': '1', 'k': '1'}
assert chart['affine_coordinate_relations'] == {'omega': '2 - s'}
assert set(chart['localized_units']) == {'s', 'rankW'}
C = fmpq_mpoly_ctx.get(source['variables'], ordering='degrevlex')
fixed = {'s': fmpq(3, 2), 'iv_s': fmpq(2, 3), 'rankW': fmpq(-4), 'iv_rankW': fmpq(-1, 4)}
substitution = [C.constant(fixed[name]) if name in fixed else C.gen(j)
                for j, name in enumerate(source['variables'])]
physical = {}
for name, expression in chart['physical_low_map'].items():
    value = fmpq_mpoly(expression, C).compose(*substitution)
    assert value.is_constant()
    physical[name] = str(value)
assert physical == {'a': '0', 'h': '1', 'k': '1', 'r': '2', 't': '1'}
for pivot in chart['pivot_records']:
    coefficient = fmpq_mpoly(pivot['coefficient'], C).compose(*substitution)
    inverse = fmpq_mpoly(pivot['inverse'], C).compose(*substitution)
    assert coefficient.is_constant() and coefficient and coefficient*inverse == C.constant(1)
for denominators in chart['symbol_denominators'].values():
    assert all(fmpq(value) != 0 for value in denominators)

meta = core['compaction']
assert meta['input_model'] == str(source_path)
assert meta['original_variables'] == source['variables']
assert meta['specializations'][0]['requested_rational_value'] == '3/2'
assert meta['specializations'][0]['variable'] == 's'
assert meta['source_input_equations'] == 13 and meta['input_equations'] == 14
assert meta['output_equations'] == 10 and not meta['dropped_unconstrained_variables']
source_equations = equations(source)
assert hashlib.sha256(json.dumps(source_equations).encode()).hexdigest() == meta['original_equation_sha256']
augmented = source_equations + [item['added_equation'] for item in meta['specializations']]
assert hashlib.sha256(json.dumps(augmented).encode()).hexdigest() == meta['augmented_equation_sha256']
reconstruction = [fmpq_mpoly(meta['reconstruction'][name], C) for name in source['variables']]
core_equations = equations(core)
survivors = dict(zip(meta['surviving_original_equation_indices'],
                     [fmpq_mpoly(e, C) for e in core_equations]))
assert len(survivors) == 10
for i, expression in enumerate(augmented):
    assert fmpq_mpoly(expression, C).compose(*reconstruction) == survivors.get(i, C.constant(0))
assert core['ranktwo'] == '-4'
hash_core = hashlib.sha256(json.dumps(core_equations).encode()).hexdigest()
assert hash_core == dual['input_sha256']
assert dual['source_Q_model'] == str(core_path)
assert dual['verified_characteristic_zero'] and dual['Q_unit_ideal_certified']

base_path = dual['base_rank_certificate']
base = expanded_record(base_path)
assert base['input_sha256'] == hash_core and base['source_Q_model'] == str(core_path)
assert base['rows'] == 2765 and base['column_count'] == 3457
assert base['rank_mod_prime'] == base['minor_size'] == 2614
assert base['prime'] == 32003 and base['determinant_mod_prime'] == 5180
# This rebuilds only sparse rational column entries and performs the new
# metadata guards. It does not run RREF, a determinant, or LA products.
columns = input_columns(base)
assert sum(map(len, columns)) == 349518
assert base['row_monomials'][base['constant_rhs_row']] == [0]*5
basis = load_basis(dual['rational_basis_files'], True)
free = free_rows(base)
assert len(basis) == len(free) == 151
assert free == dual['normalized_free_rows']
assert base['pivot_row_indices'] == dual['fixed_pivot_rows']
assert base['pivot_column_indices'] == dual['fixed_pivot_columns']
normalized_check(basis, free, base['constant_rhs_row'])
assert all(0 <= row < base['rows'] for vector in basis for row in vector)

report = dict(result='PASS', physical_second_jet=physical, stage=10,
              stage10_source_has_full_symbol_solution=True,
              source_line='a=0,h=k=1,omega=2-s; equivalently r=2,t=2s-2',
              specialized_s='3/2', strain_s='3/2', forced_W='-4',
              localized_units_nonzero=True, exact_source_pivots_checked=len(chart['pivot_records']),
              original_source_equations=13, added_true_fiber_equations=1,
              every_compaction_pullback_verified=True, final_equations=10, final_variables=core['variables'],
              core_equation_sha256=hash_core,
              support_rows=2765, support_columns=3457, sparse_entries=349518,
              constant_rhs_row_is_zero_monomial=True,
              unique_nonnegative_row_and_multiplier_monomials=True,
              valid_source_polynomial_indices=True, all_row_supports_exactly_accounted_for=True,
              complete_rational_basis_vectors=151, normalized_identity_block=True,
              rational_Lb_zero=True,
              full_LA_and_minor_recheck='Performed separately in a0_alt_dual_verify.txt; not duplicated in this light audit',
              seconds=time.time()-started)
(OUT/'rational_exclusion_audit.json').write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=2), flush=True)
