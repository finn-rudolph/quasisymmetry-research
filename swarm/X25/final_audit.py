"""Inventory and consistency check; every write stays in X25."""
import ast,json
from pathlib import Path
base=Path(__file__).resolve().parent
sources=sorted(base.glob('*.py'))
for p in sources:ast.parse(p.read_text(),filename=str(p))
jsons=sorted((base/'runs').glob('*.json'))
for p in jsons:json.loads(p.read_text())
files=[p for p in base.rglob('*') if p.is_file()]
assert all(p.stat().st_size<=2*1024*1024 for p in files)
rank=json.loads((base/'runs/solovev_rank.json').read_text())
assert len(rank)==2 and {x['prime'] for x in rank}=={40009,40031}
for x in rank:
 assert (x['rank'],x['nullity'])==(673,58) and x['determinant_residue']
 assert len(x['rows'])==len(x['columns'])==673
 assert x['seed_checks']['residual_max']==0
ind=json.loads((base/'runs/independent_solovev_audit.json').read_text())
assert len(ind)==2 and all(x['rank']==673 and x['all_matrix_entries_agree'] and x['entries_checked']==559215 for x in ind)
a=json.loads((base/'runs/invariant_axis_independent_audit.json').read_text())
assert a['shape']==[116,108] and a['quotient_rhs']==1 and a['polynomial_left_null_columns_verified']==108 and a['quotient_left_null_columns_verified']==108
b=json.loads((base/'runs/nonzero_modes_independent_audit.json').read_text())
assert b['shape']==[40,45] and b['total_column_identities_verified']==315 and b['parity_restriction'] is False
c=json.loads((base/'runs/nonzero_elimination_independent_audit.json').read_text())
assert c['resultant_degrees']==[25,31,29] and c['bezout_identities_verified']
assert c['H_at_negative_square_residues']==[2,6,4,4,4,4,6]
for name in ['theorem.md','result.md','NOTES.md','solovev_modes.md','global_corollary.md','solovev_modes_audit.md']:
 assert (base/name).is_file(),name
record={'python_sources_parsed':len(sources),'json_artifacts_parsed':len(jsons),'files_under_2MiB':len(files),'largest_file_bytes':max(p.stat().st_size for p in files),'all_exact_certificate_summaries_consistent':True,'no_new_mathematical_computation':'inventory only; independent replays already completed'}
(base/'runs/final_audit.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record),flush=True)
