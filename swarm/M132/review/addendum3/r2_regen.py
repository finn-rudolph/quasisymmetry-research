"""Third referee of M132: regenerate the R2 inputs (rung 2, seed 7, K = 14) from a clean `git archive 85c0d57` (the
checkout of the 65537 job; 4ca4bbe, the 65521 job's, differs from it only in census_slice.py's --fast path) with the
commands of cluster/rung2.sh, and compare with cluster/SHA256SUMS_rung2.txt.
Usage: swarm/sw run M132 swarm/M132/review/addendum3/r2_regen.py ARCHIVE_ROOT OUTDIR"""
import hashlib, resource, subprocess, sys, time
from pathlib import Path
A, OUT = Path(sys.argv[1]), Path(sys.argv[2])
(OUT / 'in').mkdir(parents=True, exist_ok=True)
for P in (65521, 65537):
    for cmd in (['census_slice.py', '--p', str(P), '--K', '14', '--prepare', '--cache', str(OUT / ('polys_p%d_K14.pkl' % P))],
                ['gen_rung.py', '--d', '2', '--seed', '7', '--p', str(P), '--K', '14', '--cache',
                 str(OUT / ('polys_p%d_K14.pkl' % P)), '--out', str(OUT / 'in'), '--kinds', 'rab,ctl,kill']):
        t = time.time()
        r = subprocess.run([sys.executable, '-B', str(A / 'swarm/M132/lane' / cmd[0])] + cmd[1:], capture_output=True, text=True)
        print('\n'.join(r.stdout.strip().splitlines()[-12:]))
        print('%s p=%d: rc %d, %.0f s, max child RSS %.0f MB' % (cmd[0], P, r.returncode, time.time() - t,
              resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024), flush=True)
        if r.returncode:
            print(r.stderr[-2000:]); sys.exit(3)
want = {}
for line in (A / 'swarm/M132/cluster/SHA256SUMS_rung2.txt').read_text().split('\n'):
    if line.strip():
        h, f = line.split()
        want[f] = h
ok = True
for f, h in sorted(want.items()):
    got = hashlib.sha256((OUT / 'in' / f).read_bytes()).hexdigest()
    print('%s  %s  %s' % (got, f, 'OK' if got == h else 'DIFFERS from SHA256SUMS_rung2.txt'))
    ok &= got == h
print('all six R2 inputs reproduce the committed sha256:', ok)
sys.exit(0 if ok else 3)
