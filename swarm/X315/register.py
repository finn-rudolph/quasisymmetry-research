"""Refresh draft register hashes for X315's transverse generator, after generation."""
from pathlib import Path
import hashlib,re
root = Path('lean-pressure')
path = root/'STATEMENTS.md'
lines = path.read_text().splitlines()
entry = '| `QS/Data/TransverseInvEquations.lean` | `QS.RankTransverse.V.Jet.Q` … `Jet.N` | `swarm/sw run X315 lean-pressure/gen/transverse.py --out lean-pressure/QS` | none (generated for 13) | draft X315 | '
if not any(x.startswith(entry) for x in lines):
    lines.insert(next(i for i,x in enumerate(lines) if x.startswith('| `QS/Data/TransverseInvIsotropic.lean`')), entry + '0'*64 + ' |')
for i,line in enumerate(lines):
    if 'lean-pressure/gen/transverse.py --out lean-pressure/QS' not in line:
        continue
    f = line.split('`')[1]
    h = hashlib.sha256((root/f).read_bytes()).hexdigest()
    if h in line:
        continue
    print(f,h)
    assert 'draft X261' in line or 'draft X315' in line
    line = re.sub(r'[0-9a-f]{64}', h, line.replace('X261', 'X315'))
    if f.endswith('InvCorrections.lean'):
        line = line.replace('V.Jet.Q`', 'V.Flow.identity_Q`')
    elif f.endswith('InvN.lean'):
        line = line.replace('V.Jet.N`', 'V.Jet.coN`')
    lines[i] = line
path.write_text('\n'.join(lines)+'\n')
