"""Artifact health and cross-file certificate inequality checks, after all writers stop."""
from pathlib import Path
import json,math
from flint import arb
root=Path('swarm/X12/runs');n=0
for p in root.glob('*.json'):
    d=json.loads(p.read_text(),parse_constant=lambda s:(_ for _ in ()).throw(ValueError(s)))
    assert p.stat().st_size<2*1024*1024,p
    if isinstance(d,dict) and 'coefficients' in d:
        assert all(math.isfinite(float(x)) for x in d['coefficients']),p
    n+=1
orig=json.loads((root/'row_certificate_centered.json').read_text())
r=next(v for v in orig['results'] if v['radius']=='1e-2');assert r['excludes_extension'] and arb(r['certified_lower_endpoint'])>arb('3.276')
best=json.loads((root/'optimized_row_certificate.json').read_text())
r=next(v for v in best['results'] if v['radius']=='1e-10');assert r['excludes_extension'] and arb(r['certified_lower_endpoint'])>arb('1e-8')
c=json.loads((root/'optimized_certificate.json').read_text());assert arb(c['q'])<arb('2.412e-29') and arb(c['selfmap'])<arb('2.412e-69')
assert not arb(c['G']).contains(0) and any(not arb(v).contains(0) for v in c['cross']) and not arb(c['killing_minor']).contains(0)
m=json.loads((root/'optimized_extension_minimum.json').read_text());assert arb(m['lower_endpoint'])>arb('3.8289e-9') and arb(m['upper_endpoint'])<arb('3.8290e-9')
print('FINAL ARTIFACT CHECK PASSED; strict JSON files:',n)
