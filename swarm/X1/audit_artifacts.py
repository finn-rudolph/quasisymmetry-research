"""Final lane-local artifact integrity and certificate-record consistency audit."""
import json,re
from pathlib import Path
from decimal import Decimal,localcontext,ROUND_CEILING
from exact_tower import Tower

root=Path('swarm/X1');files=[p for p in root.rglob('*') if p.is_file()]
largest=max(files,key=lambda p:p.stat().st_size)
assert largest.stat().st_size<2*1024*1024,(str(largest),largest.stat().st_size)
json_files=[p for p in files if p.suffix=='.json']
for path in json_files:json.loads(path.read_text())
report=root/'result_pending.md'
links=re.findall(r'\]\(([^)]+)\)',report.read_text()) if report.exists() else []
for target in links:
    assert '://' not in target,('unexpected external report link',target)
    assert (report.parent/target.split('#')[0]).is_file(),('missing report target',target)
records=[]
for name,rows,fullrows in (
    ('certificate_control_K75.json',268,677),
    ('certificate_control_K75_infl.json',264,666),
    ('certificate_control_N5_K15.json',34,92)):
    cert=json.loads((root/'runs'/name).read_text());assert cert['passed'] and cert['rows']==rows
    source=Path(cert['source']);data=json.loads(source.read_text())
    assert (cert['N'],cert['K'],cert.get('infl',False))==(data['N'],data['K'],data.get('infl',False))
    tw=Tower(data['N'],data['K'],0,True,data.get('infl',False))
    selected=set(cert['selected_full_columns']);assert len(selected)==rows
    with localcontext() as ctx:
        ctx.prec=500;ctx.rounding=ROUND_CEILING
        rho=Decimal(cert['radius']);q=Decimal(cert['contraction_bound'])
        cn=Decimal(cert['preconditioner_norm_bound']);eta=Decimal(cert['point_defect_bound'])
        e=Decimal(cert['jacobian_box_difference_bound']);f=Decimal(cert['scaled_residual_bound'])
        beta=Decimal(cert['newton_displacement_bound']);bound=Decimal(cert['selfmap_bound'])
        assert q>=eta+cn*e and beta>=cn*f and bound>=beta+q*rho
        assert 0<rho and q<1 and bound<rho
        units={('sig2' if tw.infl else 'sig1'):tw.sl['sig'].start+(2 if tw.infl else 1),
            'nu0' if tw.infl else 'kap0':tw.sl['kap'].start,'j1':tw.sl['j1'].start,'P1':tw.sl['P1'].start}
        for unit,i in units.items():
            value=Decimal(data['xf'][i]).copy_abs()
            width=max(Decimal(1),value)*rho if i in selected else Decimal(0)
            assert value>width,(name,unit)
    records.append(dict(certificate=name,source=str(source),retained_planar_rows=rows,
        general_rows_by_reflection=fullrows,passed=True))
result=dict(json_files_parsed=len(json_files),largest_file=str(largest),largest_bytes=largest.stat().st_size,
    report_links_checked=len(links),certificate_records=records,
    stop_flags=[str(p) for p in (root/'runs').glob('STOP*')],passed=True)
(root/'runs'/'artifact_audit.json').write_text(json.dumps(result,indent=2))
print('ARTIFACT AUDIT PASS',json.dumps(result),flush=True)
