# Last updated 2026-11-22 18:18 by X41 (Codex)
"""Planted exact replay of positive and negative continuation chunks."""
import subprocess
from pathlib import Path
from affine_gb import input_parts,ref
from singular_log_audit import fatal_messages
H=Path(__file__).resolve().parent
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
base=H/'runs'/'input_emitter_check'
polys=['x^3+x^2+x+1','-x^4+x^3-x^2+x-1']
parts=input_parts(base,polys,stamp,expression_limit=5)
for p in parts:assert '+(+' not in p.read_text() and '+()' not in p.read_text()
script=Path(str(base)+'.sing')
lines=['// Last updated '+stamp+' by X41 (Codex)','ring R=0,(x),dp;ideal I;']
lines+=['execute(read("'+ref(p)+'"));' for p in parts]
lines+=['if(I[1]!=(x^3+x^2+x+1)){ERROR("POSITIVE_CHUNK_FAILED");}',
        'if(I[2]!=(-x^4+x^3-x^2+x-1)){ERROR("SIGNED_CHUNK_FAILED");}',
        'print("INPUT_CHUNK_REPLAY_OK");quit;']
script.write_text('\n'.join(lines)+'\n')
run=subprocess.run(['Singular','-q',str(script)],capture_output=True,text=True,timeout=30)
Path(str(base)+'.solver.txt').write_text(run.stdout+run.stderr)
assert run.returncode==0 and not fatal_messages(run.stdout+run.stderr)
assert 'INPUT_CHUNK_REPLAY_OK' in run.stdout
print('POSITIVE_AND_NEGATIVE_CONTINUATION_CHUNKS_VERIFIED')
