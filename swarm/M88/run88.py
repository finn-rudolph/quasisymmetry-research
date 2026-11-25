"""M88: run msolve (master, the default build of qslib.msolve; a binary without a suite pass is refused) on an input,
log the F4 table into the scratch directory, append one JSON line to swarm/M88/runs/results88.jsonl and print a
summary with the F4 profile (swarm/M88/cluster/f4prof.py).
Last updated 2026-11-25 10:00 by M88 (Claude Opus 5.5)

usage: run88.py INPUT.ms TAG [--mode g2|g1|solve] [--timeout S] [--threads 4] [--linalg 44] [--pairs 300]
       [--note TEXT] [--bin S]
"""
import sys, os, json, time, argparse, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('inp'); ap.add_argument('tag')
ap.add_argument('--mode', default='g2'); ap.add_argument('--timeout', type=float, default=600)
ap.add_argument('--threads', type=int, default=4); ap.add_argument('--linalg', type=int, default=44)
ap.add_argument('--pairs', type=int, default=300); ap.add_argument('--note', default='')
ap.add_argument('--bin', default='60')
a = ap.parse_args()
scr = os.path.join(HERE, 'scratch', 'runs')
os.makedirs(scr, exist_ok=True)
log = os.path.join(scr, a.tag + '.log')
outp = os.path.join(scr, a.tag + '.answer')
r = msolve.run_msolve(a.inp, outp, timeout=a.timeout, mode=a.mode, threads=a.threads, linalg=a.linalg,
                      max_pairs=a.pairs, verbose=2, log_path=log)
ans = r.answer
prof = subprocess.run([sys.executable, os.path.join(HERE, 'cluster', 'f4prof.py'), log, '--bin', a.bin],
                      capture_output=True, text=True).stdout
info = dict(time=time.strftime('%m-%d %H:%M'), tag=a.tag, input=os.path.basename(a.inp), mode=a.mode,
            threads=a.threads, linalg=a.linalg, pairs=a.pairs, status=ans.status, unit=bool(ans.ok and ans.is_unit),
            secs=round(r.seconds, 1), maxrss_gb=round((r.max_rss_kb or 0) / 1048576, 2), timed_out=r.timed_out,
            summary=r.summary(), note=a.note)
if ans.ok and not ans.is_unit:
    try:
        info['vdim'] = ans.vdim()
    except Exception as e:  # noqa: BLE001  (positive-dimensional or mode without vdim)
        info['vdim'] = 'n/a (%s)' % str(e)[:80]
if not ans.ok:
    info['reason'] = str(getattr(ans, 'reason', ''))[:200]
tail = [ln for ln in prof.splitlines() if ln.startswith(('totals', 'largest'))]
info['f4'] = tail
with open(os.path.join(HERE, 'runs', 'results88.jsonl'), 'a') as fh:
    fh.write(json.dumps(info, default=str) + '\n')
with open(os.path.join(HERE, 'runs', 'f4_' + a.tag + '.txt'), 'w') as fh:
    fh.write(r.summary() + '\n' + prof)
print('RESULT %s: %s unit=%s %.1fs %.2f GB %s %s' % (a.tag, ans.status, info['unit'], r.seconds, info['maxrss_gb'],
                                                    info.get('vdim', ''), ' | '.join(tail)))
sys.exit(0 if ans.ok else 3)
