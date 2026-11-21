# Last updated 2026-11-21 10:12 by X38 (Codex)
"""Exercise both coprime-mixture branches and reject mixed certificate provenance."""
import json
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
import closure
import probe

root=Path('swarm/X38/work/closure_gate_controls');root.mkdir(parents=True,exist_ok=True)
P=65521;files=[]
for i,roots in enumerate([(1,2),(1,3),(2,4)]):
    d=root/str(i);d.mkdir(exist_ok=True)
    a,b=roots;f=d/'D.npz'
    np.savez_compressed(f,P=P,D=np.array([[a*b],[-a-b],[1]],dtype=np.int64)%P)
    meta=dict(status='GLOBAL_POLYNOMIAL_IDENTITY_PASS',P=P,D_sha=probe.cl.sha256_file(f),
              core_sha='planted-common-ideal',plane='h=3')
    (d/'global_identity.txt').write_text('Last updated %s by X38 (Codex)\n'%probe.stamp()+json.dumps(meta)+'\n')
    files.append(str(f))
a=NS(prime=P,files=files,transpose=False,vertical=[],chunk=7,method='geom',
     save=str(root/'closure'),require_global=True,pair=None,merge=False,fibre_limit=10)
closure.close(a)
print('CONTROL PASS both shared anchored pairs replaced by coprime mixtures',flush=True)
a.merge=True;closure.close(a)
print('CONTROL PASS saved pair archives merge to the same closure',flush=True)
mf=Path(files[1]).parent/'global_identity.txt';meta=json.loads(mf.read_text().split('\n',1)[1])
meta['core_sha']='different-ideal'
mf.write_text('Last updated %s by X38 (Codex)\n'%probe.stamp()+json.dumps(meta)+'\n')
try:closure.close(a)
except AssertionError as exc:
    assert str(exc)=='certificates come from different ideals or planes'
    print('CONTROL PASS mismatched core provenance rejected',flush=True)
else:raise AssertionError('mixed ideal manifests accepted')
print('ALL CLOSURE GATE CONTROLS PASS',flush=True)
