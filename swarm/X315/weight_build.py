"""Summarize the last X315 Lake run. Pass the unpacked logs/ and stripped Slurm log."""
from hashlib import sha256
from pathlib import Path
import re
import sys
from cluster.check import axioms

rev = '8ba1846b9b0d9fc16695928aaf64f0a3793fc61f'
here = Path(__file__).parent
logs, slurm = map(Path, sys.argv[1:3])
report = slurm.read_text()
assert f'X315 weights Lake {rev} passed.' in report
print('Lake passed on',rev)
for row in report.splitlines():
    fields = row.split('|')
    if len(fields) >= 14 and (fields[1] == 'X315-weights' or fields[0].endswith('.batch')):
        print(*fields[:14])
print('pair stage passed', f'X315 weights pairs {rev} passed.' in report)
print('SHA256, bytes and name of returned inputs')
for p in [slurm, *sorted(logs.glob('*.log'))]:
    print(sha256(p.read_bytes()).hexdigest(),p.stat().st_size,p.name)
print((logs/'times.txt').read_text(),end='')
for stage in ('weights','consumers'):
    text = (logs/f'{stage}.log').read_text()
    assert 'Build completed successfully' in text
    for name,value in re.findall(r'\] Built (QS\.\S+) \(([\d.]+)s\)',text):
        print(stage,name,value,'s')
axioms(here/'cluster/X315Proofs.txt',logs/'axioms.log')
