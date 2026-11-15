"""Check final X21 audit inventory and expected exact certificate results."""
import json
from pathlib import Path

root=Path(__file__).resolve().parent
runs=root/'runs'
records=[]
for name in ('primary_ranks','extended_ranks','resonance_ranks'):
    records.extend(json.loads((runs/(name+'.json')).read_text()))
index={(r['system'],r['seed'],r['L']):r for r in records}
for seed in ('simple','translation','generic'):
    for L,rank in ((9,553),(10,736),(11,954)):
        assert index['vacuum',seed,L]['J']['rank']==rank
for seed in ('rotation','screw','generic_screw','scaled'):
    for L,rank in ((9,673),(10,901),(11,1174)):
        assert index['MHS_cleared',seed,L]['J']['rank']==rank
for system,seed,L,triple in (
    ('vacuum','gaussian',10,(735,749,750)),
    ('vacuum','resonance',11,(953,973,974)),
    ('MHS_cleared','exception_rotation',10,(900,916,917)),
    ('MHS_cleared','exception_translation',10,(900,916,917))):
    r=index[system,seed,L]
    assert tuple(r[k]['rank'] for k in ('J','J_mixed','J_mixed_pure'))==triple
for seed in ('exception_rotation','exception_translation'):
    assert index['MHS_cleared',seed,9]['J']['rank']==672
assert all(r['seed_residual_zero'] for r in records)
minor_count=0
for r in records:
    for v in r.values():
        if isinstance(v,dict) and 'det_mod_p' in v:
            assert v['det_mod_p']%r['prime']
            assert len(v['rows'])==len(v['columns'])==v['rank']
            minor_count+=1
rr=json.loads((runs/'original_rotation_ranks.json').read_text())
assert [rr[k]['rank'] for k in ('J','J_mixed_union','J_mixed_union_six_pure')]==[951,974,980]
assert rr['stacked_mixed_quotient_rank']==20
for name,inc in [('generic',20),('log',19),('P2',19),('zero_base_strain',18)]:
    d=rr['directions'][name]
    assert d['J_mixed']['rank']==951+inc
    assert d['J_mixed_pure']['rank']==952+inc
for f in root.rglob('*'):
    if f.is_file():assert f.stat().st_size<=2_000_000,str(f)
assert json.loads((runs/'derivative_check.json').read_text())['exact_value_interpolation_matches_dual_derivative']
out=dict(passed=True,stage_seed_records=len(records),regular_stage_seed_records=21,
         principal_nonzero_minors=minor_count,
         original_rotation_rank_and_four_direction_checks=True,
         derivative_interpolation_check=True,all_artifacts_below_2MB=True,
         explanation='Inventory/rank assertion check; the preceding exact runs generated each minor and mathematical companion audits justify characteristic-zero conclusions.')
(runs/'final_inventory.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
