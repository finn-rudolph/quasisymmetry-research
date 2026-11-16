"""Artifact integrity audit; run via swarm/sw run X36."""
import hashlib
import json
from pathlib import Path
import re

root=Path('swarm/X36')
oversized=[]
for p in root.rglob('*'):
    if p.is_file() and p.stat().st_size>2000000:oversized.append(str(p))
assert not oversized,oversized
inputs=[]
for p in sorted((root/'runs').glob('*.input.json')):
    m=json.loads(p.read_text())
    content=''.join(Path(f).read_text() for f in m['parts'])
    assert len(content.encode())==m['bytes'],str(p)
    lines=content.splitlines();assert lines[0].split(',')==m['variables'],str(p)
    assert int(lines[1])==m['prime'],str(p)
    body='\n'.join(lines[2:])
    if m['prime']:
        # Early exploratory inputs used -1 in saturation equations. This
        # was corrected before the handoff; record them, do not disguise it.
        negative='-' in body
        if not negative:
            for term in re.split(r'[+,\n]',body):
                if term.strip():assert 0<=int(term.strip().split('*')[0])<m['prime'],str(p)
    else:negative=False
    answer=p.with_name(p.name.replace('.input.json','.answer'))
    text=answer.read_text() if answer.exists() else ''
    inputs.append(dict(manifest=str(p),sha256=hashlib.sha256(content.encode()).hexdigest(),
                       bytes=m['bytes'],prime=m['prime'],legacy_literal_minus_one=negative,
                       answer_present=bool(text),unit_answer=bool(re.search(r'\[\s*1\s*\]\s*:\s*$',text))))
certs={}
for name in ('Bbasic_Q_L8_counterexample.json','RQ_L14_counterexample.json','low9_certificate.json'):
    p=root/'runs'/name;m=json.loads(p.read_text())
    if name.startswith('low9'):assert m['unit'] and m['exact_identity_verified']
    else:assert m['original_rows_all_zero']
    certs[name]=dict(sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                     stage=m.get('stage'),rows=m.get('original_rows'))
data=dict(files_under_2MB=True,input_manifests=inputs,certificates=certs,
          scope='Artifact/hash audit only. Original-row and Bezout checks are in their separate exact verification scripts.')
(root/'runs/final_audit.json').write_text(json.dumps(data,indent=2)+'\n')
print('ARTIFACT_AUDIT_PASS',len(inputs),'inputs',len(certs),'exact certificate records')
