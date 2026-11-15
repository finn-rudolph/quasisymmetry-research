"""Exact active-core dimension from a completed msolve -g1 monomial ideal.

Run only through swarm/sw run X29. No solver is invoked. Output stays in
X29/runs. The result counts the polynomial ring printed by msolve only;
it never adds unrecorded affine free tails of the original jet problem.
"""
import argparse
from functools import lru_cache
from fractions import Fraction
import json
from pathlib import Path
import re


def minimal_supports(edges):
    """Remove duplicate supports and supports containing another support."""
    out = []
    for edge in sorted(set(edges), key=lambda e: (e.bit_count(), e)):
        if not any(edge & small == small for small in out):
            out.append(edge)
    return tuple(sorted(out))


def minimum_hitting_set(edges):
    """Return a smallest variable set meeting every nonempty support."""
    edges = minimal_supports(edges)
    assert all(edges), 'A unit generator has empty support; handle separately'

    @lru_cache(None)
    def solve(current):
        if not current:
            return 0
        forced = 0
        for e in current:
            if e.bit_count() == 1:
                forced |= e
        if forced:
            rest = minimal_supports(e for e in current if not e & forced)
            return forced | solve(rest)
        branch = min(current, key=lambda e: e.bit_count())
        choices = [1 << j for j in range(branch.bit_length()) if branch & (1 << j)]
        choices.sort(key=lambda bit: -sum(bool(e & bit) for e in current))
        best = None
        for bit in choices:
            rest = minimal_supports(e for e in current if not e & bit)
            candidate = bit | solve(rest)
            if best is None or candidate.bit_count() < best.bit_count():
                best = candidate
            if best.bit_count() == 1:
                break
        return best

    return solve(edges)


def parse_answer(text):
    if '#Leading ideal data' not in text:
        raise ValueError('Requires completed msolve -g1 leading-ideal output')
    var_match = re.search(r'^#variable order:\s*(.*?)\s*$', text, re.M)
    p_match = re.search(r'^#field characteristic:\s*(\d+)\s*$', text, re.M)
    n_match = re.search(r'^#length of basis:\s*(\d+)\s+element', text, re.M)
    if not (var_match and p_match and n_match):
        raise ValueError('Missing msolve leading-ideal metadata')
    names = [v.strip() for v in var_match.group(1).split(',') if v.strip()]
    if len(set(names)) != len(names):
        raise ValueError('Duplicate variable names')
    index = {v: j for j, v in enumerate(names)}
    characteristic = int(p_match.group(1))
    body = '\n'.join(line for line in text.splitlines() if not line.startswith('#')).strip()
    match = re.fullmatch(r'\[(.*)\]\s*:\s*', body, re.S)
    if not match:
        raise ValueError('Leading-ideal output is incomplete or has unexpected format')
    monomials = [v.strip() for v in match.group(1).split(',') if v.strip()]
    if len(monomials) != int(n_match.group(1)):
        raise ValueError('Basis length disagrees with complete output')
    supports = []
    unit = False
    for monomial in monomials:
        support = 0
        coefficient = Fraction(1)
        for factor in re.sub(r'\s+', '', monomial).split('*'):
            if re.fullmatch(r'[+-]?\d+(?:/\d+)?', factor):
                coefficient *= Fraction(factor)
                continue
            variable = re.fullmatch(r'([A-Za-z_]\w*)(?:\^(\d+))?', factor)
            if not variable or variable.group(1) not in index:
                raise ValueError('Not a supported monomial: ' + monomial)
            exponent = int(variable.group(2) or 1)
            if exponent:
                support |= 1 << index[variable.group(1)]
        if characteristic:
            coeff = (coefficient.numerator *
                     pow(coefficient.denominator, -1, characteristic)) % characteristic
        else:
            coeff = coefficient
        if not coeff:
            continue
        if support == 0:
            unit = True
        else:
            supports.append(support)
    return names, characteristic, monomials, supports, unit


def summarize(text):
    names, characteristic, monomials, supports, unit = parse_answer(text)
    cover = 0 if unit else minimum_hitting_set(supports)
    result = dict(characteristic=characteristic, ring_variables=names,
                  ring_variable_count=len(names), basis_generators=len(monomials),
                  unit_ideal=unit, active_core_dimension=(-1 if unit else len(names)-cover.bit_count()),
                  dimension_convention='Empty variety has dimension -1',
                  minimum_support_hitting_set=([names[i] for i in range(len(names)) if cover & (1 << i)]
                                              if not unit else None),
                  maximum_coordinate_subspace_of_initial_ideal=([names[i] for i in range(len(names))
                                                                 if not cover & (1 << i)] if not unit else []),
                  evidence='Exact combinatorics of the reported leading monomial ideal',
                  scope='Printed active-core polynomial ring only; no unrecorded free jet tails added',
                  real_or_rational_existence_inferred=False)
    return result


def self_test():
    examples = [(['x', 'y', 'z'], [], 3), (['x', 'y', 'z'], ['1'], -1),
                (['x', 'y', 'z'], ['0'], 3),
                (['x', 'y', 'z'], ['x^2', 'x*y'], 2),
                (['x', 'y', 'z'], ['x*y', 'x*z', 'y*z'], 1),
                (['x', 'y', 'z'], ['x*y', 'z^2'], 1),
                (['x', 'y', 'z'], ['x^2', 'y^3', 'z'], 0),
                (['x', 'y', 'z', 'w'], ['x*y', 'z*w'], 2)]
    for names, monomials, expected in examples:
        sample = ('#Leading ideal data\n#field characteristic: 32003\n#variable order: ' +
                  ', '.join(names) + '\n#length of basis: ' + str(len(monomials)) +
                  ' elements\n[' + ','.join(monomials) + ']:\n')
        assert summarize(sample)['active_core_dimension'] == expected
    # Independent exhaustive hitting-set enumeration for deterministic small
    # hypergraphs, including redundant supports and non-squarefree ideals.
    tested = 0
    for n in range(1, 7):
        for seed in range(40):
            edges = [e for e in range(1, 1 << n) if (e*17+seed*13) % 11 < 3]
            actual = minimum_hitting_set(edges).bit_count()
            expected = min(mask.bit_count() for mask in range(1 << n)
                           if all(mask & e for e in edges))
            assert actual == expected, (n, seed, actual, expected)
            tested += 1
    return dict(simple_examples=len(examples), exhaustive_comparisons=tested,
                result='PASS')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('answers', nargs='*')
    ap.add_argument('--self-test', action='store_true')
    args = ap.parse_args()
    outdir = Path('swarm/X29/runs')
    outdir.mkdir(exist_ok=True)
    if args.self_test:
        test = self_test()
        (outdir/'basis_dimension_test.json').write_text(json.dumps(test, indent=2))
        print(json.dumps(test), flush=True)
    for answer in args.answers:
        path = Path(answer)
        result = summarize(path.read_text())
        result['source'] = str(path)
        target = outdir/(path.name+'.dimension.json')
        target.write_text(json.dumps(result, indent=2))
        print(json.dumps(result), flush=True)
    if not args.self_test and not args.answers:
        ap.error('provide a leading-ideal answer or --self-test')


if __name__ == '__main__':
    main()
