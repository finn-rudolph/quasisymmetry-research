# Last updated 2026-11-26 16:51 by the prior-art check X43 (Claude Opus 5.5)
"""X43: run msolve on one input and print one line: answer, wall s, CPU s (msolve's F4 totals), peak GB, closing
degree, new elements, zero reductions, basis size.  The cost probe of PRIOR_ART.md; decides nothing by itself.
usage: run43.py IN.ms TAG [--mode g2|g1] [--threads 4] [--timeout 600] [--linalg 44|2] [--elim 0] [--pairs 0]"""
import argparse, json, os, re, sys, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, ROOT)
from qslib import msolve
ap = argparse.ArgumentParser()
ap.add_argument('inp'); ap.add_argument('tag'); ap.add_argument('--mode', default='g2')
ap.add_argument('--threads', type=int, default=4); ap.add_argument('--timeout', type=float, default=600)
ap.add_argument('--linalg', type=int, default=0); ap.add_argument('--elim', type=int, default=0)
ap.add_argument('--pairs', type=int, default=0)
a = ap.parse_args()
log = a.inp + '.log'
kw = dict(timeout=a.timeout, mode=a.mode, threads=a.threads, verbose=2, log_path=log, elim=a.elim, max_pairs=a.pairs)
if a.linalg:
    kw['linalg'] = a.linalg
if a.elim:
    kw['elim_drl'] = 0
run = msolve.run_msolve(a.inp, **kw)
ans = run.answer
txt = open(log, errors='replace').read() if os.path.exists(log) else ''
TOT = re.compile(r'totals: (\d+) rounds, (\d+) pairs selected, (\d+) new, (\d+) zero reductions, F4 real (\S+) s, '
                 r'cpu (\S+) s, max degree (\d+)')
m = TOT.search(txt)
degs = [int(x) for x in re.findall(r'\n\s*(\d+)\s+\d+\s+\d+\s*x\s*\d+', txt)]
res = dict(tag=a.tag, input=os.path.basename(a.inp), sha256=run.input_sha256 if hasattr(run, 'input_sha256') else '',
           status=ans.status, unit=bool(ans.ok and ans.is_unit), reason=ans.reason if not ans.ok else '',
           wall=round(run.seconds, 1), rss_gb=round((run.max_rss_kb or 0) / 1048576, 2),
           nbasis=len(ans.basis) if ans.ok and ans.basis else 0, version=run.version)
if m:
    res.update(rounds=int(m.group(1)), new=int(m.group(3)), zero=int(m.group(4)), f4_wall=float(m.group(5)),
               cpu=float(m.group(6)), maxdeg=int(m.group(7)))
print('RUN43 ' + json.dumps(res), flush=True)
with open(os.path.join(os.path.dirname(a.inp), 'results43.jsonl'), 'a') as fh:
    fh.write(json.dumps(res) + '\n')
sys.exit(0 if ans.ok else 3)
