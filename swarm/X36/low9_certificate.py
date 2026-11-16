"""Exact Q certificate for the fixed non-Killing cubic branch at stage9."""
import hashlib
import json
from pathlib import Path
import subprocess
import time
from flint import fmpq_mpoly,fmpq_mpoly_ctx

ROOT=Path('swarm/X36/runs');stem=ROOT/'low9_free4'
meta=json.loads(Path(str(stem)+'.json').read_text())
source=''.join(Path(p).read_text() for p in meta['input_parts'])
names,field,body=source.split('\n',2);assert field=='0'
eqtexts=body.strip().split(',\n');assert len(eqtexts)==5
script='ring r=0,('+names+'),dp;\noption(redSB);\nideal I='+','.join(eqtexts)+';\n'
script+='ideal G=std(I); print("BASIS"); print(string(G));\n'
script+='if(size(G)==1 && G[1]==1){matrix T=lift(I,ideal(1)); print("CERTIFICATE"); int j; for(j=1;j<=size(I);j++){print(string(T[j,1]));}}\nquit;\n'
sin=ROOT/'low9_certificate.sing';sin.write_text(script)
ts=time.monotonic()
out=ROOT/'low9_certificate.singular.txt'
with out.open('w') as stream:
    run=subprocess.run(['timeout','60','Singular','-q',str(sin)],stdout=stream,stderr=subprocess.STDOUT)
answer=out.read_text();assert len(answer)<1900000
result=dict(returncode=run.returncode,seconds=time.monotonic()-ts,
            source_sha256=hashlib.sha256(source.encode()).hexdigest(),
            singular_sha256=hashlib.sha256(answer.encode()).hexdigest())
if run.returncode==0 and 'CERTIFICATE\n' in answer:
    cert=answer.split('CERTIFICATE\n',1)[1].strip().splitlines()
    assert len(cert)==5,cert
    C=fmpq_mpoly_ctx.get(names.split(','),ordering='degrevlex')
    fs=[fmpq_mpoly(s,C) for s in eqtexts]
    multipliers=[fmpq_mpoly(s,C) for s in cert]
    identity=sum((a*b for a,b in zip(fs,multipliers)),C.constant(0))
    assert identity==C.constant(1),identity
    result.update(unit=True,exact_identity_verified=True,
                  multiplier_terms=[len(f) for f in multipliers])
else:result.update(unit=False,exact_identity_verified=False)
(ROOT/'low9_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result),flush=True)
