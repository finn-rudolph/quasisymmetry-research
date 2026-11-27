"""Referee of M106: lint an input with the COMMITTED qslib (archive copy), then run msolve master directly (no qslib
runner): -g 2 -l 44 -m 300 -t 4 -v 2; print the answer's head, wall time, peak RSS of the child.
usage: direct.py ARCHIVE_ROOT IN.ms TIMEOUT
Last updated 2026-11-26 21:55 by the referee of M106 (Claude Opus 5.5)
"""
import os, sys, time, subprocess, resource, hashlib
arch, inp, tmo = sys.argv[1], sys.argv[2], float(sys.argv[3])
sys.path.insert(0, arch)
from qslib import msolve
assert msolve.__file__.startswith(arch), msolve.__file__
rep = msolve.lint_file(inp)
print('lint:', rep.summary() if hasattr(rep, 'summary') else rep, flush=True)
exe = '/home/d92/opt/msolve-master-ws/bin/msolve'
print('sha256', hashlib.sha256(open(inp, 'rb').read()).hexdigest(), 'exe sha256',
      hashlib.sha256(open(exe, 'rb').read()).hexdigest()[:16], flush=True)
out = inp[:-3] + '.direct.answer'
log = inp[:-3] + '.direct.log'
env = dict(os.environ, OMP_WAIT_POLICY='PASSIVE', OMP_NUM_THREADS='4')
cmd = [exe, '-f', inp, '-o', out, '-t', '4', '-g', '2', '-l', '44', '-m', '300', '-v', '2']
print(' '.join(cmd), flush=True)
t0 = time.time()
try:
    rc = subprocess.run(cmd, stdout=open(log, 'w'), stderr=subprocess.STDOUT, env=env, timeout=tmo).returncode
except subprocess.TimeoutExpired:
    print('TIMEOUT: unfinished'); sys.exit(3)
ru = resource.getrusage(resource.RUSAGE_CHILDREN)
txt = open(out).read() if os.path.exists(out) else ''
print('rc %s wall %.1f s cpu %.0f s peak %.2f GB' % (rc, time.time() - t0, ru.ru_utime + ru.ru_stime,
                                                   ru.ru_maxrss / 1048576), flush=True)
print(txt[:400])
body = [l for l in txt.splitlines() if not l.startswith('#')]
unit = rc == 0 and 'length of basis:      1 element' in txt and body and body[0].strip() == '[1]:'
print('ANSWER:', 'UNIT [1]' if unit else 'NOT A UNIT ANSWER')
sys.exit(0 if unit else 3)
