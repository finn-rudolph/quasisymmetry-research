"""Independent raw-row stage-six audit of selected-parameter charts.

Run only via swarm/sw run X29. This script performs no external solver
calls and writes only compact X29 audit records.
"""
import argparse
import json
from pathlib import Path
from parametric_model import ParametricModel
from model import assemble, laurent_reduce

ap = argparse.ArgumentParser()
ap.add_argument('--cases', default='s,hs,a')
ap.add_argument('--prime', type=int, default=0)
args = ap.parse_args()
choices = {
    's': (['s'], ['s']),
    'hs': (['h', 's'], ['h', 's']),
    'a': (['a'], []),
    'a0s': (['s'], ['s']),
    'a0hs': (['h', 's'], ['h', 's']),
    'a0sw': (['s', 'w'], ['s', 'w']),
}
for case in args.cases.split(','):
    free, units = choices[case]
    print('CASE', case, 'arithmetic', args.prime or 'Q', flush=True)
    a0 = case.startswith('a0')
    pars = ['0', '1', '1', '2', '1'] if a0 else ['1'] * 5
    relations = {'omega': '2-s'} if a0 else None
    if case == 'a0sw':
        relations['h'] = '2+w'
    M = ParametricModel(6, pars, free, prime=args.prime, localize=units, relations=relations)
    M.span = True
    for lev in (1, 2):
        assert not any(M.residual(lev))
    for lev in range(3, 7):
        M.step(lev)
        if lev == 3:
            M.use_rank_chart()
    sub = list(M.ctx.gens())
    if a0:
        expected_W = (4 * M.ctx.gen(M.names.index('w')) if 'w' in free else
                      4 * M.ctx.gen(M.names.index('h')) - 8 if 'h' in free else
                      M.ctx.constant(M.scalar(-4)))
        assert M.ranktwo() == expected_W
        sub[M.names.index('rankW')] = expected_W
        if case == 'a0s':
            sub[M.names.index('iv_rankW')] = M.ctx.constant(M.scalar('-1/4'))
        elif case == 'a0sw':
            sub[M.names.index('iv_rankW')] = M.scalar('1/4') * M.ctx.gen(M.names.index('iv_w'))
    red = lambda e: laurent_reduce(e.compose(*sub), M.pairs, M.ctx)
    assert not any(red(e) for e in M.eqs), [str(e) for e in M.eqs]
    # Assemble the full, unfiltered original system anew; do not use the
    # invariant row mask or the model's filtered equation dictionary.
    S, terms, linear = assemble(6)
    assert S.cols == M.S.cols and S.rows == M.S.rows
    residual = [M.ctx.constant(0) for _ in S.rows]
    for (row, cc, uc), value in terms.items():
        residual[row] += M.scalar(value) * M.X[cc] * M.X[uc]
    for row, cc, value in linear:
        residual[row] += M.scalar(value) * M.X[cc]
    row = S.rows.index(('dot', 1, 0, S.R.idx[(0, 0, 0)]))
    residual[row] -= 1
    bad = [i for i, e in enumerate(residual) if red(e)]
    assert not bad, [(i, S.rows[i]) for i in bad[:10]]
    assert not any(v['variable'] in free for v in M.pivot_records)
    rec = dict(case=case, prime=args.prime, stage=6, raw_row_count=len(residual),
               all_original_rows_zero=True, remaining_equations_after_rank_relation=0,
               retained_rank_relations=[str(e) for e in M.eqs],
               selected_parameters=free, fixed_parameters=M.fixed_parameters,
               physical_low_map=M.physical_low_map,
               affine_coordinate_relations=M.coordinate_relations,
               inverse_relations=[f'{M.names[j]}*{M.names[k]}=1' for j, k in M.pairs],
               low_parameters_never_substituted=True,
               symbol_denominators=M.symbol_denominators,
               pivot_records=M.pivot_records, statistics=M.stats)
    Path('swarm/X29/runs').mkdir(exist_ok=True)
    path = Path(f'swarm/X29/runs/parametric_check_{case}_p{args.prime}.json')
    path.write_text(json.dumps(rec, indent=2))
    print('PASSED', case, len(residual), 'full original rows exactly zero', flush=True)
