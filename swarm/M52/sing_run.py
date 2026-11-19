"""M52: run Singular on a .sing file written by chart.py --singular (std; prints SIZE, VDIM, LEAD1).
Last updated 2026-11-19 10:24 by M52 (Claude Opus 5.5)
usage: swarm/sw run M52 swarm/M52/sing_run.py FILE.sing [timeout_s]   ([1] <=> SIZE 1, VDIM 0, LEAD1 1)"""
import subprocess, sys, time
f = sys.argv[1]
tmo = int(sys.argv[2]) if len(sys.argv) > 2 else 600
t0 = time.time()
r = subprocess.run(['timeout', str(tmo), 'Singular', '-q', f], capture_output=True, text=True)
out = r.stdout.replace(' ', '')
unit = 'SIZE\n1\nVDIM\n0\nLEAD1\n1' in out
print('SINGULAR', f, 'rc', r.returncode, 'seconds %.1f' % (time.time() - t0), 'unit' if unit else 'NOT unit / no answer')
print(r.stdout[-300:], r.stderr[-300:])
