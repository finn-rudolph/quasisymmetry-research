"""M330: steps 1 (register and hashes) and 2 (forbidden constructs) of lean-pressure/check.py, without its
build (a full `lake build` is the orchestrator's integrated check). Uses check.py's own functions.

  swarm/sw run M330 swarm/M330/static_check.py
"""
import hashlib
import os
import re
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[2] / 'lean-pressure'
sys.path.insert(0, str(PROJ))
import check as C  # noqa: E402

os.chdir(PROJ)
files = C.project_files(str(PROJ))
rows, problems = C.read_register(str(PROJ))
fails = list(problems)
for f, r in sorted(rows.items()):
    path = PROJ / f
    if r['state'] == 'frozen':
        if not path.is_file() or C.sha256(str(path)) != r['sha']:
            fails.append(f'{f}: frozen, sha256 differs or missing')
    elif re.match(r'^[0-9a-f]{64}$', r['sha']) and path.is_file() and C.sha256(str(path)) != r['sha']:
        print(f'  note: {f} ({r["state"]}): sha256 differs from its row')
for rel in files:
    if C.dir_class(rel) in C.REGISTERED and rel not in rows:
        fails.append(f'{rel}: no row in STATEMENTS.md')
hits = C.forbidden(str(PROJ), files)
fails += hits
mine = [f for f in rows if 'draft M330' in (PROJ / 'STATEMENTS.md').read_text().split(f, 1)[1].split('\n', 1)[0]]
for f in mine:
    ok = hashlib.sha256((PROJ / f).read_bytes()).hexdigest() == rows[f]['sha']
    print(f'  {f}: sha256 {"matches" if ok else "DIFFERS"}')
    if not ok:
        fails.append(f'{f}: sha256 differs')
print(f'{len(rows)} rows, {len(files)} project files, {len(hits)} forbidden hits')
for x in fails:
    print('FAIL', x)
sys.exit(1 if fails else 0)
