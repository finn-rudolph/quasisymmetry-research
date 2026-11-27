"""I95 checker: run one msolve input with the admitted master build, print the answer, the raw answer file and F4 data.
Last updated 2026-11-26 18:35 by the I95 checker (Claude Opus 5.5) (swarm/M88/review/I95_CHECK.md)
usage: ms_run.py INPUT.ms LINALG MAXPAIRS THREADS TIMEOUT_S
"""
import sys, os, hashlib, re
from qslib import msolve

path, linalg, pairs, threads, timeout = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
print('input %s sha256 %s' % (os.path.basename(path), hashlib.sha256(open(path, 'rb').read()).hexdigest()), flush=True)
r = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=threads, linalg=linalg, max_pairs=pairs, verbose=2,
                      log_path=path + '.log')
a = r.answer
print('binary %s' % r.executable_path)
print('status %s unit %s; %.1f s; maxrss %.2f GB; %s' % (a.status, (a.is_unit if a.ok else None), r.seconds, (r.max_rss_kb or 0) / 2**20,
                                                          r.summary()), flush=True)
out = path + '.out'
if os.path.exists(out):
    body = open(out).read()
    print('answer file: %d bytes; head %r' % (len(body), body[:200]))
try:
    for line in open(path + '.log', errors='replace'):
        if re.search(r'#pairs reduced|max\. matrix data|#rows reduced|size of basis|No solution|single element', line):
            print('  log: ' + line.rstrip())
except FileNotFoundError:
    pass
if a.ok and not a.is_unit:
    try:
        print('vdim', a.vdim())
    except Exception as e:
        print('vdim err', e)
    print('basis elements', len(a.basis))
sys.exit(0 if a.ok else 3)
