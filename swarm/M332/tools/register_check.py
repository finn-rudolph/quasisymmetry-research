"""Steps 1-2 of lean/check.py (register, hashes, forbidden constructs) without the build.

    python3 -I swarm/M332/tools/register_check.py    (from the checkout root)
"""
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'lean'))
import check as C  # noqa: E402

root = str(ROOT / 'lean-pressure')
os.chdir(root)
files = C.project_files(root)
rows, fails = C.read_register(root)
for f, r in sorted(rows.items()):
    path = os.path.join(root, f)
    if r['state'] == 'frozen' and (not os.path.isfile(path) or C.sha256(path) != r['sha']):
        fails.append(f'{f}: frozen, sha256 differs or missing')
    elif re.match(r'^[0-9a-f]{64}$', r['sha']) and os.path.isfile(path) and C.sha256(path) != r['sha']:
        fails.append(f'{f}: {r["state"]}, sha256 differs from the register')
    elif r['state'] in ('draft', 'review', 'reviewed') and not os.path.isfile(path):
        fails.append(f'{f}: state {r["state"]}, but no file')
for rel in files:
    if C.dir_class(rel) in C.REGISTERED and rel not in rows:
        fails.append(f'{rel}: no row in STATEMENTS.md')
fails += C.forbidden(root, files)
print(len(rows), 'rows,', sum(r['state'] == 'frozen' for r in rows.values()), 'frozen,', len(fails), 'failures')
for f in fails:
    print(' ', f)
sys.exit(1 if fails else 0)
