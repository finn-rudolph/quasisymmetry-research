"""I95 checker: run a Singular script through qslib.singular.run (fail-closed) and print its emitted values.
Last updated 2026-11-26 18:35 by the I95 checker (Claude Opus 5.5) (swarm/M88/review/I95_CHECK.md)
usage: sing_run.py SCRIPT.sing TIMEOUT_S"""
import sys, hashlib
from qslib import singular
path, timeout = sys.argv[1], float(sys.argv[2])
text = open(path).read()
print('script %s sha256 %s' % (path.split('/')[-1], hashlib.sha256(text.encode()).hexdigest()), flush=True)
r = singular.run(text, timeout=timeout, log_path=path + '.log')
print(r.summary(), flush=True)
if r.ok:
    print('values', r.values)
else:
    print('raw values', r.raw_values, 'errors', r.error_lines[:5], r.fatal_lines[:5])
sys.exit(0 if r.ok else 3)
