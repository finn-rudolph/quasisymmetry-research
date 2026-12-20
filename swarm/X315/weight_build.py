"""Cross-check the last Lake and profiling job. Arguments: logs/ SLURM_TXT results/."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
import re
import sys
from cluster import bench
from cluster.check import axioms

rev = '8ba1846b9b0d9fc16695928aaf64f0a3793fc61f'
here = Path(__file__).parent
logs, slurm, profiles = map(Path, sys.argv[1:4])
report = slurm.read_text()
assert f'X315 weights Lake {rev} passed.' in report
assert f'X315 weights pairs {rev} passed.' in report
assert '\nrc=0 end ' in report
rows = [r.split('|') for r in report.splitlines() if '|' in r]
job, = [r for r in rows if r[1] == 'X315-weights']
batch, = [r for r in rows if r[0] == job[0]+'.batch']
assert job[3:5] == batch[3:5] == ['COMPLETED', '0:0']
assert job[9] == '0' and batch[13].endswith('K')
print('Lake and pair stages passed on',rev)
print(job[0],job[1],job[3],'elapsed',job[5],'cores',job[11],'requested',job[12],
      'batch_MaxRSS',batch[13],f'({int(batch[13][:-1])/2**20:.3f} GiB)')

# Check the rounded profile totals and the GNU time data against separate
# logs, keeping only the summary and hashes in version control.
cases = {}
for path in sorted(profiles.glob('*.json')):
    item = json.loads(path.read_text())
    name = path.stem
    assert (item['name'], item['job'], item['host']) == (name,job[0],job[10])
    assert item['profile'] == bench.profile(path.with_suffix('.log').read_text())
    line, = [r.split() for r in report.splitlines() if r.startswith(name+' ')]
    assert line[1:4] == [item['sha256'],'rc','0']
    assert list(map(float,line[8:12])) == [item[k] for k in ('wall','user','sys','rss_KiB')]
    cases[name] = tuple(item['cpus'])
assert len(cases) == 13 and 'header' in cases
modules = [s[:-5] for s in cases if s.endswith('-orig')]
assert len(modules) == 6
for m in modules:
    assert cases[m+'-orig'] == cases[m+'-typed']
    print(m,'matched CPUs',*cases[m+'-orig'])
assert len(set(cases.values())) == 4 and len(set().union(*cases.values())) == 16

print('SHA256, bytes and name of returned inputs')
for p in [slurm,*sorted(logs.iterdir()),*sorted(profiles.iterdir())]:
    print(sha256(p.read_bytes()).hexdigest(),p.stat().st_size,
          p.name if p == slurm else p.parent.name+'/'+p.name)
times = (logs/'times.txt').read_text()
assert all(line in report for line in times.splitlines())
print(times,end='')
built = set()
for stage in ('weights','consumers'):
    text = (logs/f'{stage}.log').read_text()
    assert 'Build completed successfully' in text
    for name,value in re.findall(r'\] Built (QS\.\S+) \(([\d.]+)s\)',text):
        built.add(name)
        print(stage,name,value,'s')
assert {'QS.Data.Transverse'+m for m in modules} <= built
with redirect_stdout(StringIO()) as buf:
    axioms(here/'cluster/X315Proofs.txt',logs/'axioms.log')
checked = buf.getvalue()
assert checked == (logs/'axioms.txt').read_text() and checked in report
assert '23 axiom reports checked' in checked
print(checked,end='')
