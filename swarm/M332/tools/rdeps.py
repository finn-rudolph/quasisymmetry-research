"""Reverse import closure of modules in lean-pressure/QS. Usage: rdeps.py Mod [Mod...] [--direct]"""
import re, sys
from pathlib import Path
root = Path(__file__).resolve().parents[3] / 'lean-pressure'
imp = {}
for f in (root / 'QS').rglob('*.lean'):
    m = 'QS.' + '.'.join(f.relative_to(root / 'QS').with_suffix('').parts)
    imp[m] = set(re.findall(r'^(?:public |meta )*import (QS\.\S+)', f.read_text(), re.M))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
direct = '--direct' in sys.argv
rev = {}
for m, s in imp.items():
    for t in s:
        rev.setdefault(t, set()).add(m)
seen, todo = set(args), list(args)
while todo:
    x = todo.pop()
    for y in rev.get(x, ()):
        if y not in seen:
            seen.add(y)
            if not direct:
                todo.append(y)
for m in sorted(seen - set(args)):
    print(m)
