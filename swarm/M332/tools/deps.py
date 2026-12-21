"""Forward import closure of modules in lean-pressure/QS, with local cache status.
Usage: deps.py Mod [Mod...]"""
import re, sys
from pathlib import Path
root = Path(__file__).resolve().parents[3] / 'lean-pressure'
def imports(m):
    f = root / (m.replace('.', '/') + '.lean')
    return set(re.findall(r'^(?:public |meta )*import (QS\.\S+)', f.read_text(), re.M)) if f.exists() else set()
seen, todo = set(), list(sys.argv[1:])
while todo:
    x = todo.pop()
    if x in seen: continue
    seen.add(x); todo.extend(imports(x))
for m in sorted(seen):
    o = root / '.lake/build/lib/lean' / (m.replace('.', '/') + '.olean')
    if not o.exists(): print('MISSING', m)
print(len(seen), 'modules')
