"""Check archived lane sources and linked local files against git ls-files."""
import re
import subprocess
from pathlib import Path

root = Path.cwd()
lane = root / 'swarm' / 'X169'
tracked = {root / p for p in subprocess.check_output(
    ["git", "ls-files", "-z"]).decode().split('\0') if p}
files = {p for d in [lane, lane/'brief'] for p in d.iterdir()
         if p.is_file() and p.name != 'REVIEW.md'}
refs = set()
for p in files:
    if p.suffix == '.md':
        for path in re.findall(r'\]\(([^)]+)\)', p.read_text()):
            if "://" not in path and " " not in path:
                refs.add((p.parent/path.split('#')[0]).resolve())
report = (lane/'REVIEW.md').read_text()
for id_ in re.findall(r'\b[0-9a-f]{8}\b', report):
    refs.add(root / 'knowledge' / 'graph' / (id_+'.md'))
for path in """X144/REVIEW.md X144/construction.md X144/iteration.md X144/collar.md
X144/review/isolation.md X148/REVIEW.md X148/pressure.md X148/pressure-inverse.md
X148/pressure-collar.md X148/helical.md M187/REVIEW.md M187/review/interior.md
M183/REVIEW.md M183/review/circles.md X170/rational.md""".split():
    refs.add(root / 'swarm' / path)
missing = [p for p in files|refs if p not in tracked or not p.is_file()]
print("lane files",len(files),"external references",len(refs-files))
for p in sorted(missing):
    print("check",p.relative_to(root))
assert not missing
print("All source and evidence files checked are tracked.")
