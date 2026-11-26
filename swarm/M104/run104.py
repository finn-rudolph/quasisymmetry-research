"""M104 prior-art check: run msolve (master, qslib's default suite-passed build) on one input with -v 2, profile the F4
log (swarm/M88/cluster/f4prof.py, read-only use), append one JSON line to swarm/M104/runs/results104.jsonl.
Last updated 2026-11-26 14:05 by the prior-art check of M104 (Claude Opus 5.5)

usage: run104.py INPUT.ms TAG [--mode g1] [--timeout 900] [--threads 4] [--linalg 44] [--pairs 0] [--cap 2.6] [--note T]
Exit 3 when msolve gives no answer (time-out, memory cap): an unfinished run, not a result.
"""
import sys, os, json, time, argparse, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('inp'); ap.add_argument('tag')
ap.add_argument('--mode', default='g1'); ap.add_argument('--timeout', type=float, default=900)
ap.add_argument('--threads', type=int, default=4); ap.add_argument('--linalg', type=int, default=44)
ap.add_argument('--pairs', type=int, default=0); ap.add_argument('--cap', type=float, default=2.6)
ap.add_argument('--note', default='')
a = ap.parse_args()
scr = os.path.join(HERE, 'scratch', 'runs')
os.makedirs(scr, exist_ok=True)
os.makedirs(os.path.join(HERE, 'runs'), exist_ok=True)
log = os.path.join(scr, a.tag + '.log')
outp = os.path.join(scr, a.tag + '.answer')
r = msolve.run_msolve(a.inp, outp, timeout=a.timeout, mode=a.mode, threads=a.threads, linalg=a.linalg,
                      max_pairs=a.pairs, verbose=2, log_path=log, max_rss_gb=a.cap)
ans = r.answer
prof = subprocess.run([sys.executable, os.path.join(ROOT, 'swarm', 'M88', 'cluster', 'f4prof.py'), log, '--bin', '60'],
                      capture_output=True, text=True).stdout
tail = [ln for ln in prof.splitlines() if ln.startswith(('totals', 'largest'))]
info = dict(time=time.strftime('%m-%d %H:%M'), tag=a.tag, input=os.path.basename(a.inp), sha256=r.input_sha256,
            mode=a.mode, threads=a.threads, linalg=a.linalg, pairs=a.pairs, status=ans.status,
            unit=bool(ans.ok and ans.is_unit), secs=round(r.seconds, 1),
            maxrss_gb=round((r.max_rss_kb or 0) / 1048576, 2), timed_out=r.timed_out, build=r.summary(), f4=tail,
            note=a.note)
with open(os.path.join(HERE, 'runs', 'results104.jsonl'), 'a') as fh:
    fh.write(json.dumps(info, default=str) + '\n')
with open(os.path.join(HERE, 'runs', 'f4_' + a.tag + '.txt'), 'w') as fh:
    fh.write(r.summary() + '\n' + prof)
print('RESULT %s: %s unit=%s %.1fs %.2f GB | %s' % (a.tag, ans.status, info['unit'], r.seconds, info['maxrss_gb'],
                                                   ' | '.join(tail)))
sys.exit(0 if ans.ok else 3)
