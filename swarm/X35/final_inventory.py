"""Lightweight handoff integrity check. Run only through sw run X35."""
import hashlib, json
from pathlib import Path

root=Path('swarm/X35')
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
manifest=json.loads((root/'cluster/cert_sources.json').read_text())
jobs=[]
for path in sorted((root/'cluster').glob('*.job.json')):
    d=json.loads(path.read_text())
    assert sha(d['source'])==d['source_sha256']
    assert sha(d['script'])==d['script_sha256']
    assert not d['Q_unit_ideal_certified']
    assert ':w ' in Path(d['script']).read_text()
    jobs.append(str(path))
assert (root/'cluster/cert_generic_h.ms').read_bytes()==Path('swarm/X30/runs/generic_h.ms').read_bytes()
assert (root/'cluster/cert_toric_generic.ms').read_bytes()==(root/'toric_generic_Q.ms').read_bytes()
assert (root/'cluster/cert_generic_reduced.ms').read_bytes()==Path('swarm/X30/runs/resume_generic_reduced.ms').read_bytes()
assert json.loads((root/'toric_audit.json').read_text())['verified']
assert json.loads((root/'source_audit/runs/source_module_audit.json').read_text())['verified']
checks={}
for stem in ['module_p32003','module_toric_p32003','toric_msolve_p32003','toric_Q_lift','rank2_mod32003','toric_guard2_Q_direct']:
    d=json.loads((root/'runs'/f'{stem}.status.json').read_text())
    assert not d.get('Q_unit_ideal_certified',False)
    checks[stem]={k:d[k] for k in ['rc','returncode','wrapper_exit_code','seconds','completed'] if k in d}
assert '[1]:' in (root/'runs/toric_msolve_p32003.answer.txt').read_text()
files=[p for p in root.rglob('*') if p.is_file()]
large=[str(p) for p in files if p.stat().st_size>2000000]
assert not large,large
for path in root.rglob('*.py'):
    compile(path.read_bytes(),str(path),'exec')
out={'verified':True,'certificate_jobs':len(jobs),'files_checked':len(files),
     'max_file_bytes':max(p.stat().st_size for p in files),'target_Q_unit_certified':False,
     'run_outcomes':checks,'source_copies_and_job_hashes_checked':True,
     'note':'Synthetic smoke identities are not certificates for the generic target.'}
(root/'runs/final_inventory.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2),flush=True)
