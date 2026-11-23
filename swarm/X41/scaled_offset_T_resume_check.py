# Last updated 2026-11-22 21:05 by X41 (Codex), moving-family assistant
"""Exercise resumed-target chunk verification and a deliberately bad hash."""
import hashlib,json,subprocess
from pathlib import Path
from scaled_offset_T_actualnorm import load_target
HERE=Path(__file__).resolve().parent
tag='scaled_offset_T_actualnorm4_target';target,artifact=load_target(tag)
assert len(target['norm_target'])>1000000
manifest=json.loads((HERE/'runs'/(tag+'.manifest.json')).read_text())
manifest['updated']=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)'
manifest['assembled_sha256']='0'*64
faulttag='scaled_offset_T_resume_fault'
(HERE/'runs'/(faulttag+'.manifest.json')).write_text(json.dumps(manifest,separators=(',',':'))+'\n')
try:load_target(faulttag)
except AssertionError:print('CHECKED valid target/source hashes; deliberately bad assembled hash REJECTED',flush=True)
else:raise AssertionError('fault control escaped hash verification')
print('VALID assembled_sha256',artifact['assembled_sha256'],flush=True)
