# Last updated 2026-11-21 18:56 by X38 (Codex)
"""Read-only index audit through swarm/sw run X38; never invokes a git command."""
from pathlib import Path
import struct

b=Path('.git/index').read_bytes()
magic,version,count=struct.unpack('!4sII',b[:12])
assert magic==b'DIRC' and version in (2,3,4)
pos=12;previous=b'';tracked=set()
for _ in range(count):
    start=pos;flags=struct.unpack('!H',b[pos+60:pos+62])[0];pos+=62
    if flags&0x4000:pos+=2
    if version==4:
        c=b[pos];pos+=1;remove=c&127
        while c&128:
            c=b[pos];pos+=1;remove=((remove+1)<<7)+(c&127)
        end=b.index(0,pos)
        path=(previous[:-remove] if remove else previous)+b[pos:end]
        previous=path;pos=end+1
    else:
        end=b.index(0,pos);path=b[pos:end]
        pos=start+((end-start+1+7)//8)*8
    tracked.add(path.decode())
paths=[]
for f in Path('swarm/X38').rglob('*'):
    if not f.is_file() or 'work' in f.parts:continue
    if f.name=='record_check.txt':continue  # this output is created by this audit
    if f.suffix in ('.md','.py','.sh','.txt','.sing','.gz','.json'):paths.append(f.as_posix())
missing=[p for p in paths if p not in tracked]
oversize=[p for p in paths if Path(p).stat().st_size>2*1024*1024]
print('INDEX VERSION',version,'X38 source/evidence files checked',len(paths))
print('MISSING',missing,'OVERSIZE',oversize)
assert not missing and not oversize
assert 'swarm/X38/work/.gitignore' in tracked
print('RECORD CHECK PASS; no git subprocess used')
