"""Audit the registered data hashes, the changed Lean sources, and M164's packed literals.

    swarm/sw run X134 swarm/X134/cluster/audit.py

Use cluster/lint_packed.py for the Mathlib eval% series and C1 proposals.
"""
from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

repo = Path(__file__).resolve().parents[3]
lean = repo / 'lean'
sys.path.insert(0, str(lean))
import check


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


rows, problems = check.read_register(str(lean))
assert not problems, problems
frozen = [path for path, row in rows.items() if row['state'] == 'frozen']
for path in frozen:
    assert digest(lean / path) == rows[path]['sha'], path

draft = []
for line in (lean / 'STATEMENTS.md').read_text().splitlines():
    if ' | draft X134 | ' not in line:
        continue
    path = line.split('`')[1]
    expected = re.search(r'output sha256 ([a-f0-9]{64})', line)[1]
    assert digest(lean / path) == expected, path
    draft.append(path)

files = subprocess.check_output(['git', 'diff', '--name-only', '720f75b', '--', 'lean/QS'], cwd=repo, text=True)
changed = [f.removeprefix('lean/') for f in files.splitlines() if f.endswith('.lean')]
assert not (set(frozen) & set(changed)), 'a frozen source differs from the lane start'
hits = check.forbidden(str(lean), changed)
assert not hits, hits
codes = set()
for source in (lean / 'QS/Data').glob('M164*Columns*.lean'):
    codes.update(map(int, re.findall(r'nat_lit (\d+)', source.read_text())))
low = Counter(n % 2**64 for n in codes)
print(f'{len(frozen)} frozen files and {len(draft)} draft sources match their hashes; '
      f'{len(changed)} changed Lean files have no forbidden hits.')
print(f'M164: {len(codes)} distinct packed integers, {len(low)} low words; '
      f'largest class {max(low.values())}; even payloads {sum(n % 2 == 0 for n in codes)}.')

# An accepted proof can use lemmas from other project modules. Check the full
# source closure in addition to the general project's forbidden-construct scan.
with (repo / 'swarm/X118/statement_changes.tsv').open() as source:
    records = csv.reader(source, delimiter='\t')
    next(records)
    todo = ['QS.Proofs.'+record[0] for record in records]
assert len(todo) == len(set(todo)) == 250
closed = set()
external = set()
placeholder = re.compile(r'\b(?:sorry|admit|sorryAx)\b')
while todo:
    mod = todo.pop()
    if mod in closed:
        continue
    closed.add(mod)
    src = (lean / Path(*mod.split('.')).with_suffix('.lean')).read_text()
    for dep in re.findall(r'^(?:public |meta )*import ([\w.]+)', src, re.M):
        if dep.startswith('QS.'):
            todo.append(dep)
        else:
            external.add(dep)
    if placeholder.search(src):
        assert not placeholder.search(check.strip_lean(src)), mod
assert all(dep.startswith('Mathlib.') for dep in external)
print(f'{len(closed)} transitive QS modules for the 250 public roots, {len(external)} external Mathlib imports; '
      'zero sorry/admit/sorryAx source hits.')
