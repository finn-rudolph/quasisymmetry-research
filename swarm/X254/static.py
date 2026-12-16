"""Only the sources of companion 23. No project build or global check."""
from pathlib import Path
import re
import sys
import hashlib

lp = Path('lean-pressure')
sys.path.insert(0,str(lp))
import check

sources = sorted(lp.glob('QS/*/QuarticRigidity*.lean'))
files = [str(p.relative_to(lp)) for p in sources]
rows, errors = check.read_register(lp)
assert not errors, errors
data = [p for p in sources if p.parent.name == 'Data']
assert {str(p.relative_to(lp)) for p in data} == {f for f in rows if f.startswith('QS/Data/QuarticRigidity')}
for p in data:
    row = rows[str(p.relative_to(lp))]
    assert row['state']=='draft' and row['sha']==hashlib.sha256(p.read_bytes()).hexdigest(),p
calc = (lp/'CALCULATIONS.md').read_text().split('## 23.')[1].split('## 13.')[0]
links = re.findall(r'\]\(([^)#]+)(?:#L(\d+))?\)',calc)
for target, line in links:
    p = lp/target
    assert p.is_file(), p
    if line:
        assert p.read_text().splitlines()[int(line)-1].startswith('theorem '), (target,line)
print('Index links',len(links),'registered data',len(data),'sources',len(files),flush=True)
hits = check.forbidden(lp,files)
assert not hits, hits[:40]
print('No forbidden constructs in the quartic family')
