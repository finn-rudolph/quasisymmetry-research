"""M52: point tests of a chart (same E0, L as the line/plane chart), to choose equation subsets.

Last updated 2026-11-19 08:58 by M52 (Claude Opus 5.5)
usage: swarm/sw run M52 swarm/M52/ptest.py --spec g0=6 --chart AN --at h0=3;h0=17 [--maxdeg 20] [--keep ...] [--p 65521]
Each point: chart.py --at, then msolve -g 2 (qslib.msolve.run_msolve, timeout 120 s).  Prints one line per point.
"""
import argparse, json, os, subprocess, sys
sys.path.insert(0, '/home/d92/Code/mhd')
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('--spec', default='g0=6')
ap.add_argument('--chart', default='AN')
ap.add_argument('--at', required=True)            # ';'-separated list of points, each 'h0=3' or 'h0=3,g0=5'
ap.add_argument('--maxdeg', type=int, default=0)
ap.add_argument('--keep', default='')
ap.add_argument('--drop', default='')
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--timeout', type=float, default=120)
ap.add_argument('--threads', type=int, default=4)
A = ap.parse_args()
py = sys.executable
for at in A.at.split(';'):
    cmd = [py, '-B', 'swarm/M52/chart.py', '--spec', A.spec, '--chart', A.chart, '--p', str(A.p), '--at', at,
           '--out', 'pt_%d' % os.getpid()]
    if A.maxdeg:
        cmd += ['--maxdeg', str(A.maxdeg)]
    if A.keep:
        cmd += ['--keep', A.keep]
    if A.drop:
        cmd += ['--drop', A.drop]
    out = subprocess.run(cmd, capture_output=True, text=True)
    line = [l for l in out.stdout.splitlines() if l.startswith('CHART ')]
    if not line:
        print('POINT', at, 'GENERATOR FAILED', out.stderr[-300:], flush=True)
        continue
    r = json.loads(line[0][6:])
    path = r['path']
    run = msolve.run_msolve(path, timeout=A.timeout, mode='g2', threads=A.threads)
    ans = run.answer
    if not ans.ok:
        res = 'NO ANSWER (%s)' % ans.reason
    elif ans.is_unit:
        res = 'unit'
    else:
        try:
            res = 'NON-UNIT vdim %s' % ans.vdim()
        except Exception as e:      # noqa
            res = 'NON-UNIT (vdim: %s)' % e
    print('POINT', at, 'n', r['n'], 'kept', r['kept'] if (A.maxdeg or A.keep or A.drop) else 'all', 'vars',
          r['variables'], '->', res, '%.1fs' % run.seconds, flush=True)
    for f in (path, path + '.out'):
        if os.path.exists(f):
            os.remove(f)
