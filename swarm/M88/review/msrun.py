"""Referee of M88: run one msolve input with the workstation's admitted master build and print the answer.
Last updated 2026-11-26 18:05 by the referee of M88 (Claude Opus 5.5)
usage: msrun.py INPUT.ms [linalg 44|2] [max_pairs] [threads] [timeout_s]
"""
import sys, hashlib, os
from qslib import msolve
path = sys.argv[1]
linalg = int(sys.argv[2]) if len(sys.argv) > 2 else 44
pairs = int(sys.argv[3]) if len(sys.argv) > 3 else 300
threads = int(sys.argv[4]) if len(sys.argv) > 4 else 4
timeout = float(sys.argv[5]) if len(sys.argv) > 5 else 3000
print('input %s sha256 %s' % (os.path.basename(path), hashlib.sha256(open(path, 'rb').read()).hexdigest()), flush=True)
r = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=threads, linalg=linalg, max_pairs=pairs, verbose=2,
                      log_path=path + '.log')
a = r.answer
print('answer %s (%s); %.1f s; maxrss %.2f GB; %s' % (a.status, a.reason[:100], r.seconds, (r.max_rss_kb or 0) / 2**20,
                                                      r.summary()), flush=True)
sys.exit(0 if a.ok else 3)
