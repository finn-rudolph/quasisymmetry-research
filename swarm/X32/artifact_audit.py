"""Final provenance/size audit; no solver, network, or outside-lane writes."""
import hashlib,json
from pathlib import Path
ROOT=Path('swarm/X32')
def h(blob):return hashlib.sha256(blob).hexdigest()
def check_part(record):
    p=Path(record['path']);assert p.resolve().is_relative_to(ROOT.resolve())
    b=p.read_bytes();assert h(b)==record['sha256'],p
    assert len(b)==record['bytes'],p

sizes=[]
for p in ROOT.rglob('*'):
    if p.is_file():
        size=p.stat().st_size
        assert size<2000000,(str(p),size)
        sizes.append(size)
records=[]
for p in sorted((ROOT/'runs').glob('*.status.json')):
    d=json.loads(p.read_text())
    if 'prepared_input_sha256' not in d:continue
    model=Path(d['model']);blob=model.read_bytes();description_update=False
    if h(blob)!=d['model_sha256']:
        # The only post-run source change was a descriptive clarification
        # that final saved X contains guard data, not a zero high jet.
        parsed=json.loads(blob)
        assert parsed.pop('jet_snapshot_scope',None) is not None,model
        old=(json.dumps(parsed,indent=2)+'\n').encode()
        assert h(old)==d['model_sha256'],('unexpected metadata change',model)
        description_update=True
    for part in d['source_input_parts']+d.get('source_jet_parts',[]):check_part(part)
    for key,expected in [('input_parts','prepared_input_sha256'),('answer_parts','answer_sha256'),('diagnostic_parts','diagnostic_sha256')]:
        digest=hashlib.sha256()
        for name in d[key]:
            path=Path(name);assert path.resolve().is_relative_to(ROOT.resolve())
            digest.update(path.read_bytes())
        assert digest.hexdigest()==d[expected],(p,key)
    assert d['literal_input_reparse_passed']
    if d['solver_characteristic']:assert d['modular_coefficients_canonical']
    records.append(dict(status=str(p),outcome=d['outcome'],prime=d['solver_characteristic'],
                        input_and_output_hashes_verified=True,
                        source_metadata_description_only_update=description_update))
out=dict(all_files_under_2MB=True,files=len(sizes),total_bytes=sum(sizes),maximum_file_bytes=max(sizes),
         solver_records=records,all_provenance_checks_pass=True)
(ROOT/'runs/artifact_audit.json').write_text(json.dumps(out,indent=2)+'\n')
print('ARTIFACT_AUDIT_PASS',json.dumps(dict(files=len(sizes),maximum_file_bytes=max(sizes),solver_records=len(records))),flush=True)
