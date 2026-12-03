"""Third referee of M132: the --fast phase 1 (used by C53, C61 and the running C53t, C61t) at a second prime. The lane
smoke-tested it at p = 13 only. Here p = 17, both charts, one slice each, with the committed code (lane/census_slice.py,
unchanged since f637b4e, the version of the C53/C61 checkout 85c0d57); compare with the committed brute-force p = 17
censuses (brief/census_p17_K12_H30.txt: brief/census.py, k = 1; lane/census_out/census_p17_twisted.txt: the lane's
non-fast slices, twisted). Usage: swarm/sw run M132 fast_p17.py SCRATCHDIR"""
import json, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
SD = Path(sys.argv[1]); SD.mkdir(parents=True, exist_ok=True)
cache = SD / 'polys_p17_K12.pkl'
cs = str(ROOT / 'swarm/M132/lane/census_slice.py')
if not cache.exists():
    r = subprocess.run([sys.executable, '-B', cs, '--p', '17', '--K', '12', '--prepare', '--cache', str(cache)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-2000:]
for tw in (False, True):
    t = time.time()
    out = SD / ('fast_p17%s.json' % ('_tw' if tw else ''))
    r = subprocess.run([sys.executable, '-B', cs, '--p', '17', '--K', '12', '--full', '3', '--hurwitz', '30', '--fast',
                        '--chunk', '256', '--slice', '0', '--nslices', '1', '--cache', str(cache), '--out', str(out)]
                       + (['--twist'] if tw else []), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-3000:]
    print('\n'.join(l for l in r.stdout.splitlines() if 'fast phase 1' in l or 'positive control' in l
                    or 'Hurwitz check' in l or 'ALL even orders' in l or 'SURVIVES' in l))
    d = json.loads(out.read_text())
    print('%s chart, fast: %.0f s; Killing grid points %d (all survive: %s); hist %s; first-fail %s; survivors %s'
          % ('twisted' if tw else 'k=1', time.time() - t, d['killing_grid_points'], d['killing_all_survive'],
             [(h[0], h[1], h[2], h[1] - h[2]) for h in d['hist']], d.get('first_fail_counts'),
             d.get('survivors_all_orders')), flush=True)
