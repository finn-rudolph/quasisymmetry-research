"""M141: workstation test of cluster/census.sh (slice file naming, skip on rerun, merge ignores stray files):
p = 7, k0 = 3 only, 7 B-ranges, 2 processes; a stray file 'k$0_s$1.json' (the old bug's name) must be ignored."""
import os, subprocess, sys, json
from pathlib import Path
out = Path('swarm/M141/lane/scratch/cstest')
out.mkdir(parents=True, exist_ok=True)
(out / 'k$0_s$1.json').write_text('{"bogus": 1}')
env = dict(os.environ, PYTHON=sys.executable, K0S='3')
for run in (1, 2):
    r = subprocess.run(['bash', 'swarm/M141/cluster/census.sh', '7', '7', str(out), '2', '30'], env=env,
                       capture_output=True, text=True)
    print('run %d: exit %d' % (run, r.returncode))
    print(r.stdout[-1500:], r.stderr[-500:])
print(sorted(f.name for f in out.iterdir()))
