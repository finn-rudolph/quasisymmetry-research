"""M41 positive control: census of the (ii-b) stage-9 line g0 = -16 h0 (K7 case: an even eliminant of degree 248) at
every prime in [P1, P2]; one output file per prime in swarm/M41/runs/ctrl/.
usage (repository root): swarm/sw run M41 swarm/M41/ctrl_lines.py P1 P2 [WORKDIR]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flint import fmpz
import census

P1, P2 = int(sys.argv[1]), int(sys.argv[2])
W = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.environ.get('TMPDIR', '/tmp'), 'm41w')
out = os.path.join(census.ROOT, 'swarm/M41/runs/ctrl')
os.makedirs(out, exist_ok=True)
for p in range(P1, P2 + 1):
    if fmpz(p).is_prime():
        census.main(['--part', 'iib', '--p', str(p), '--L', '9', '--points', 'gline:-16,0', '--work', W,
                     '--out', os.path.join(out, 'iib_line_p%d.txt' % p)])
