"""Modules affected by the M332 changes: the changed modules and their reverse import closure.
--local: only those whose import closure avoids the heavy cluster modules (jets and shapes).
Usage: affected.py [--local] Mod [Mod...]"""
import re, sys
from pathlib import Path
root = Path(__file__).resolve().parents[3] / 'lean-pressure'
imp = {}
for f in (root / 'QS').rglob('*.lean'):
    m = 'QS.' + '.'.join(f.relative_to(root / 'QS').with_suffix('').parts)
    imp[m] = set(re.findall(r'^(?:public |meta )*import (QS\.\S+)', f.read_text(), re.M))
HEAVY = {'QS.Data.FifthShapeHalf', 'QS.Data.FifthShapeFull', 'QS.Data.ThirdSpeedLowerJets',
         'QS.Data.HalfSpeedLowerJets', 'QS.Data.FullSpeedLowerJets'}
def closure(m, seen=None):
    seen = set() if seen is None else seen
    for t in imp.get(m, ()):
        if t not in seen:
            seen.add(t); closure(t, seen)
    return seen
args = [a for a in sys.argv[1:] if not a.startswith('--')]
out = {m for m in imp if m in args or closure(m) & set(args)}
if '--local' in sys.argv:
    out = {m for m in out if not (closure(m) | {m}) & HEAVY}
print(' '.join(sorted(out)))
