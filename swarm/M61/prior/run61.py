"""M61 prior-art check: run msolve on one input through qslib.msolve.run_msolve and print one JSON line
(answer: UNIT / vdim / NO ANSWER, seconds, peak RSS, last F4 degree and pair count read from the -v 2 log).
Last updated 2026-11-21 08:32 by the brief writer of M61 (Claude Opus 5.5)
usage: swarm/sw run M61 swarm/M61/prior/run61.py FILE.ms --mode g1|g2|solve [--threads 4] [--timeout 600]
       [--linalg 2|44] [--pairs 300] [--param 1]
Evidence: a [1] mod p is a CLAIM; a vdim read from a -l 44 run is not sound (probabilistic linear algebra), so counts
are taken with -l 2 (exact)."""
import argparse, json, os, re, sys
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('path')
ap.add_argument('--mode', default='g1')
ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--timeout', type=float, default=600)
ap.add_argument('--linalg', type=int, default=2)
ap.add_argument('--pairs', type=int, default=300)
ap.add_argument('--param', type=int, default=0)
A = ap.parse_args()
log = A.path + '.log'
r = msolve.run_msolve(A.path, timeout=A.timeout, mode=A.mode, threads=A.threads, linalg=A.linalg,
                      max_pairs=A.pairs, param=A.param, verbose=2, log_path=log)
out = dict(file=os.path.basename(A.path), mode=A.mode, linalg=A.linalg, threads=A.threads, pairs=A.pairs,
           seconds=round(r.seconds, 1), maxrss_mb=(r.max_rss_kb or 0) // 1024)
a = r.answer
if not a.ok:
    out['answer'] = 'NO ANSWER: ' + a.reason[:80]
elif a.is_unit:
    out['answer'] = 'UNIT [1]'
else:
    try:
        out['answer'] = 'NON-UNIT'
        out['vdim'] = a.vdim()
        out['n_basis'] = len(a.leading_monomials())
    except Exception as e:  # noqa
        out['answer'] = 'NON-UNIT (vdim not read: %s)' % str(e)[:60]
# F4 progress from the log: lines like '17  1234  ...' are msolve's per-round 'deg  sel  pairs ...' table
try:
    txt = open(log, errors='replace').read()
    rows = re.findall(r'^\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*x\s*(\d+)', txt, re.M)
    if rows:
        degs = [int(x[0]) for x in rows]
        out['f4_rounds'] = len(rows)
        out['f4_maxdeg'] = max(degs)
        out['f4_last'] = ' '.join(rows[-1])
    m = re.findall(r'dimension of quotient[^\d]*(\d+)', txt)
    if m:
        out['quotient_dim_log'] = int(m[-1])
except OSError:
    pass
print('RUN', json.dumps(out), flush=True)
