"""Reversible constant-affine compaction of an exported final jet model.

Run only through swarm/sw run X29. No solver is invoked. Every division
is by a nonzero scalar in Q or F_p; no variable is assumed invertible
unless its original inverse equation already imposes that condition.
All writes stay in X29/runs, including chunked models and certificates.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import sys

from flint import fmpq, fmpq_mpoly, fmpq_mpoly_ctx, nmod_mpoly, nmod_mpoly_ctx

sys.path.insert(0, 'swarm/X13')
from artifacts import equations, read_json


def compact(data, specializations=()):
    prime = data.get('prime', 0)
    names = data['variables']
    C = (nmod_mpoly_ctx.get(names, prime, ordering='degrevlex') if prime
         else fmpq_mpoly_ctx.get(names, ordering='degrevlex'))
    Poly = nmod_mpoly if prime else fmpq_mpoly
    source_strings = equations(data)
    original_strings = list(source_strings)
    specialization_records = []
    for name, requested in specializations:
        if name not in names:
            raise ValueError('Specialization variable is absent from this model ring: '+name)
        value = Fraction(requested)
        scalar = (value.numerator*pow(value.denominator, -1, prime) % prime if prime
                  else fmpq(value.numerator, value.denominator))
        equation = C.gen(names.index(name))-C.constant(scalar)
        specialization_records.append(dict(variable=name, requested_rational_value=str(value),
                                           value_in_coefficient_field=str(scalar),
                                           added_equation=str(equation),
                                           augmented_equation_index=len(original_strings)))
        original_strings.append(str(equation))
    original = [Poly(e, C) for e in original_strings]
    working = [(i, f) for i, f in enumerate(original) if f]
    reconstruction = list(C.gens())
    pivots = []
    eliminated = set()
    while True:
        best = None
        for position, (origin, f) in enumerate(working):
            terms = f.to_dict()
            candidates, bad = {}, set()
            for monomial, coefficient in terms.items():
                support = [j for j, exponent in enumerate(monomial) if exponent]
                if len(support) == 1 and monomial[support[0]] == 1:
                    candidates[support[0]] = coefficient
                else:
                    bad.update(support)
            for j, coefficient in candidates.items():
                if j in bad or not coefficient:
                    continue
                key = (len(terms), -j)
                if best is None or key < best[0]:
                    best = (key, position, origin, j, coefficient)
        if best is None:
            break
        _, position, origin, j, coefficient = best
        _, pivot = working.pop(position)
        rhs = -(pivot-coefficient*C.gen(j))/coefficient
        assert rhs.degrees()[j] <= 0
        assert pivot == coefficient*(C.gen(j)-rhs)
        pivots.append(dict(input_equation_index=origin, variable=names[j],
                           origin_kind=('original_equation' if origin < len(source_strings)
                                        else 'added_specialization_equation'),
                           coefficient=str(coefficient), reciprocal=str(C.constant(1)/coefficient),
                           equation_before_substitution=str(pivot), rhs_at_step=str(rhs)))
        subst = list(C.gens())
        subst[j] = rhs
        next_working = []
        for origin, f in working:
            g = f.compose(*subst) if f.degrees()[j] > 0 else f
            if g:
                next_working.append((origin, g))
        working = next_working
        reconstruction = [f.compose(*subst) if f.degrees()[j] > 0 else f
                          for f in reconstruction]
        eliminated.add(j)

    # Independent identity check against every original input equation,
    # including inverse relations. The selected original rows become zero;
    # every surviving row is literally the original row after reconstruction.
    by_origin = dict(working)
    for i, f in enumerate(original):
        pulled_back = f.compose(*reconstruction)
        assert pulled_back == by_origin.get(i, C.constant(0)), i
    for f in reconstruction:
        assert not any(f.degrees()[j] > 0 for j in eliminated)

    eq_active = {j for _, f in working for j, degree in enumerate(f.degrees()) if degree > 0}
    ranktwo = Poly(data.get('ranktwo', '0'), C).compose(*reconstruction)
    rank_active = {j for j, degree in enumerate(ranktwo.degrees()) if degree > 0}
    active = sorted(eq_active | rank_active)
    dropped_free = [names[j] for j in range(len(names)) if j not in eliminated and j not in active]
    output_names = [names[j] for j in active]
    output_equations = [str(f) for _, f in working]
    dummy = None
    if not output_names:
        dummy = 'compact_dummy'
        while dummy in names:
            dummy += '_x'
        output_names = [dummy]
        # Fix the artificial variable to zero, so the solver ring has
        # dimension zero rather than one when the true core is a point.
        output_equations.append(dummy)

    result = {k: v for k, v in data.items() if k not in
              ('variables', 'equations', 'equation_files', 'long_equations', 'ranktwo')}
    result.update(variables=output_names, equations=output_equations, ranktwo=str(ranktwo))
    if specialization_records:
        result['specialization_history'] = list(data.get('specialization_history', [])) + [dict(
            kind='true algebraic fiber: added constraints, not an equivalent rewrite of the unspecialized ideal',
            values=specialization_records,
            scope='Any result applies only where all recorded specialization equations hold.')]
    result['compaction'] = dict(
        kind='exact constant-affine substitutions over the stated coefficient field',
        original_variables=names, eliminated_variables=[names[j] for j in sorted(eliminated)],
        equation_active_variables=[names[j] for j in sorted(eq_active)],
        variables_retained_only_for_ranktwo=[names[j] for j in sorted(rank_active-eq_active)],
        dropped_unconstrained_variables=dropped_free, artificial_dummy_fixed_zero=dummy,
        pivots=pivots, reconstruction={name: str(f) for name, f in zip(names, reconstruction)},
        surviving_original_equation_indices=[i for i, _ in working],
        all_original_equation_pullbacks_verified=True,
        all_added_specialization_equation_pullbacks_verified=True,
        specializations=specialization_records,
        specialization_scope=('Equivalent to the specified algebraic fiber ONLY; constraints were added to the source ideal.'
                              if specialization_records else 'Equivalent to the unspecialized input model.'),
        original_equation_sha256=hashlib.sha256(json.dumps(source_strings).encode()).hexdigest(),
        augmented_equation_sha256=hashlib.sha256(json.dumps(original_strings).encode()).hexdigest(),
        source_input_equations=len(source_strings), input_equations=len(original),
        added_specialization_equations=len(specialization_records), output_equations=len(output_equations),
        output_ring_variables=len(output_names),
        projection_note='Original parameter coordinates are recovered from reconstruction; read these before interpreting the projected locus.',
        dimension_note='For a nonempty variety, original exported-ring dimension equals this core dimension plus the number of dropped_unconstrained_variables. No earlier omitted jet tails are included.')
    return result


def write_model(data, stem):
    """Keep each JSON artifact below the swarm's two-megabyte limit."""
    lines = data['equations']
    if len(json.dumps(data)) < 1700000:
        Path(str(stem)+'.json').write_text(json.dumps(data, indent=2))
        return
    data = dict(data)
    data.pop('equations')
    data['equation_files'] = []
    chunk = []
    size = 0
    for line in lines:
        if len(line) > 1500000:
            data.setdefault('long_equations', [])
            pieces = []
            for offset in range(0, len(line), 1400000):
                target = f'{stem}.long_{len(data["long_equations"])}_{len(pieces)}.json'
                Path(target).write_text(json.dumps(line[offset:offset+1400000]))
                pieces.append(target)
            data['long_equations'].append(pieces)
            continue
        if size+len(line) > 1500000:
            target = f'{stem}.equations_{len(data["equation_files"])}.json'
            Path(target).write_text(json.dumps(chunk))
            data['equation_files'].append(target)
            chunk, size = [], 0
        chunk.append(line)
        size += len(line)
    if chunk:
        target = f'{stem}.equations_{len(data["equation_files"])}.json'
        Path(target).write_text(json.dumps(chunk))
        data['equation_files'].append(target)
    text = json.dumps(data, indent=2)
    if len(text) > 1900000:
        # Very large reconstruction certificates are separate read-only
        # metadata, never silently discarded from the model provenance.
        compaction = data.pop('compaction')
        chunks = []
        text_certificate = json.dumps(compaction)
        for offset in range(0, len(text_certificate), 1400000):
            target = f'{stem}.compaction_{len(chunks)}.json'
            Path(target).write_text(json.dumps(text_certificate[offset:offset+1400000]))
            chunks.append(target)
        data['compaction_files'] = chunks
        data['compaction_note'] = 'Concatenate the decoded JSON strings and parse JSON to recover exact metadata.'
    Path(str(stem)+'.json').write_text(json.dumps(data, indent=2))


def self_test():
    tests = []
    for prime in (0, 32003, 32009):
        for names, eqs, label in [
            (['W', 'ivW', 'x', 'y'], ['W+4', 'W*ivW-1', 'x^2+y^2-1'], 'constant_guard'),
            (['x', 'y', 'z'], ['x-y^2', 'y-z-1'], 'affine_chain'),
            (['x'], ['2*x+1', '3*x+2'], 'inconsistent_affine'),
            (['x', 'y'], ['x*y-1', 'x+y'], 'quadratic_core')]:
            d = dict(prime=prime, variables=names, equations=eqs,
                     ranktwo='W' if label == 'constant_guard' else '0')
            out = compact(d)
            meta = out['compaction']
            assert meta['all_original_equation_pullbacks_verified']
            if label == 'constant_guard':
                assert set(out['variables']) == {'x', 'y'}
                assert len(meta['eliminated_variables']) == 2
            if label == 'affine_chain':
                assert len(meta['dropped_unconstrained_variables']) == 1
                assert meta['artificial_dummy_fixed_zero']
            tests.append(dict(prime=prime, case=label, verified=True))
        for specialize in ([('s', '3/2')], [('rankW', '-2')]):
            data = dict(prime=prime, variables=['s', 'rankW', 'iv_rankW', 'x'],
                        equations=['s*rankW+3', 'rankW*iv_rankW-1', 'x^2+s-1'],
                        ranktwo='rankW')
            out = compact(data, specialize)
            meta = out['compaction']
            assert out['variables'] == ['x']
            assert meta['source_input_equations'] == 3 and meta['input_equations'] == 4
            assert len(meta['specializations']) == 1
            assert out['specialization_history'][-1]['values'][0]['variable'] == specialize[0][0]
            assert meta['all_original_equation_pullbacks_verified']
            assert meta['all_added_specialization_equation_pullbacks_verified']
            tests.append(dict(prime=prime, case='true_fiber_'+specialize[0][0], verified=True))
    return dict(checks=tests, result='PASS')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('model', nargs='?')
    ap.add_argument('--tag')
    ap.add_argument('--specialize', action='append', default=[],
                    help='Add true-fiber equations, e.g. s=3/2 or s=3/2,rankW=-2. May repeat.')
    ap.add_argument('--self-test', action='store_true')
    args = ap.parse_args()
    outdir = Path('swarm/X29/runs')
    outdir.mkdir(exist_ok=True)
    if args.self_test:
        result = self_test()
        (outdir/'compact_model_test.json').write_text(json.dumps(result, indent=2))
        print(json.dumps(result), flush=True)
    if args.model:
        tag = args.tag or Path(args.model).stem+'_compact'
        assert re.fullmatch(r'[A-Za-z0-9_.-]+', tag), 'tag must be a basename'
        data = read_json(args.model)
        specializations = []
        for group in args.specialize:
            for assignment in group.split(','):
                match = re.fullmatch(r'\s*([A-Za-z_]\w*)\s*=\s*([+-]?\d+(?:/\d+)?)\s*', assignment)
                if not match:
                    ap.error('specialization must be variable=integer/rational')
                specializations.append((match.group(1), match.group(2)))
        result = compact(data, specializations)
        result['compaction']['input_model'] = args.model
        stem = outdir/tag
        write_model(result, stem)
        print(json.dumps(dict(output=str(stem)+'.json',
                              variables=result['variables'], equations=len(result['equations']),
                              eliminated=result['compaction']['eliminated_variables'],
                              dropped_free=result['compaction']['dropped_unconstrained_variables'],
                              specializations=result['compaction']['specializations'],
                              verified=True)), flush=True)
    if not args.self_test and not args.model:
        ap.error('provide a model or --self-test')


if __name__ == '__main__':
    main()
