"""Final X22 artifact/summary audit; run only through swarm/sw run X22."""
import ast,json
from pathlib import Path

root=Path('swarm/X22')
files=list(root.rglob('*'))
for path in files:
    if path.is_file():
        assert path.stat().st_size<2_000_000,(path,'artifact exceeds cap')
        if path.suffix=='.py':ast.parse(path.read_text(),filename=str(path))
        if path.suffix=='.json':json.loads(path.read_text())
vacuum=[]
for name in ['pitch','p2']:
    data=json.loads((root/f'runs/constrained_{name}_L11.json').read_text())
    assert list(data['ranks'].values())==[951,970,972,973,974]
    assert data['arithmetic']=='exact Q' and data['verified_saved_linear_solves']
    audits=data['independent_modular_audits']
    assert [a['prime'] for a in audits]==[32009,40009]
    for audit in audits:
        assert audit['all_J_and_two_Hessians_agree']
        assert [c['rank'] for c in audit['certificates']]==[951,970,972,973,974]
        for cert in audit['certificates']:
            assert cert['determinant_residue']%audit['prime']
            assert len(cert['rows'])==len(cert['columns'])==cert['rank']
    vacuum.append(dict(case=name,ranks=list(data['ranks'].values()),full_column_audit_primes=[a['prime'] for a in audits]))
pressure=json.loads((root/'runs/pressure_screw_curvature_Q_L11.json').read_text())
assert pressure['arithmetic']=='exact Q'
assert [pressure[k] for k in ['jacobian_rank','mixed_total_rank','mixed_pure_total_rank','mixed_pure_curvature_total_rank']]==[1173,1195,1196,1197]
for key in ['symmetric_curve_order2_verified','first_mode_correction_verified','all_cubic_terms_included']:assert pressure[key]
assert [a['prime'] for a in pressure['independent_modular_audits']]==[32003,32009]
for audit in pressure['independent_modular_audits']:
    for key in ['seed_and_full_jacobian_match','all_six_polynomial_coefficients_match','all_mixed_hessian_columns_match']:
        assert audit[key]
for name in ['theorem.md','geometry.md','formal_dilation.md','vacuum_profile_first_order.md',
             'vacuum_profile_geometry_audit.md','pressure_geometry.md','pressure_geometry_audit.md',
             'pressure_reduction.md','pressure_reduction_audit.md','pressure_screw_curvature.md',
             'pressure_rotation_surface.md']:
    assert (root/name).is_file(),name
rec=dict(artifact_checks_passed=True,python_sources=sum(p.suffix=='.py' for p in files),
         json_artifacts=sum(p.suffix=='.json' for p in files),vacuum=vacuum,
         pressure_ranks=[1173,1195,1196,1197],pressure_audit_metadata=pressure)
(root/'runs/final_audit.json').write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps({k:v for k,v in rec.items() if k!='pressure_audit_metadata'}))
