import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from closure import closure
root = '.'
rows = [l for l in open('STATEMENTS.md') if l.startswith('| `QS/')]
frozen, draft = [], []
for l in rows:
    cells = [c.strip() for c in l.strip().strip('|').split('|')]
    path = cells[0].strip('`')
    status = cells[-2]
    mod = path[:-5].replace('/', '.')
    (frozen if status.startswith('frozen') else draft).append((mod, status))
print('frozen rows', len(frozen), 'draft rows', len(draft))
new = sorted(m for m, s in draft if 'X103' in s)
print('X103 draft rows:', len(new))
fz = [m for m, _ in frozen if os.path.exists(m.replace('.', '/') + '.lean')]
cl = closure(fz)
hit = [m for m in new if m in cl]
print('frozen closure size', len(cl), '; X103 files in it:', hit or 'none')
# importers of the new files across QS/
imp = {}
for dp, _, fs in os.walk('QS'):
    for f in fs:
        if not f.endswith('.lean'): continue
        p = os.path.join(dp, f); mod = p[:-5].replace('/', '.')
        for line in open(p):
            m = re.match(r'\s*(?:public\s+)?(?:meta\s+)?import\s+(\S+)', line)
            if m and m.group(1) in new:
                imp.setdefault(m.group(1), set()).add(mod)
dirs = set()
for k, v in sorted(imp.items()):
    for x in v: dirs.add('.'.join(x.split('.')[:2]))
print('directories of importers:', sorted(dirs))
for k in new:
    print(k, '<-', sorted(imp.get(k, [])))
