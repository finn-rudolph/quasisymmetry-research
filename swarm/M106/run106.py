"""M106 prior-art check: Kummer variants of one msolve input (a plane or a line of (AX0)(i)'s chart AN), each run with
msolve (qslib's default, suite-passed master build) under a time-out and a memory cap, F4-profiled with
swarm/M88/cluster/f4prof.py (read-only use); one JSON line per run in swarm/M106/runs/results106.jsonl.
Last updated 2026-11-26 21:22 by the prior-art check of M106 (Claude Opus 5.5)

usage: swarm/sw run M106 swarm/M106/run106.py IN.ms --par t,u --guard zg0 --variant k=1,g=1 [--variant ...]
          [--w k3v1=3,k3v3=2,k4v4=4] [--mode g2] [--pairs 300] [--linalg 44] [--threads 4] [--timeout 900] [--cap 2.6]
  --variant k=K,g=G   unknown exponents x K (times the base vector --w, default all 1), guard exponents x G;
                      parameters keep weight 1 (K70). A [1] of any variant is a [1] of IN (fact 7ec0b7a5).
Exit 3 if some variant gave no answer (time-out or memory cap): unfinished, not a result.
"""
import argparse, json, os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
from qslib import msolve

TOT = re.compile(r'totals: (\d+) rounds, (\d+) pairs selected, (\d+) new, (\d+) zero reductions, F4 real (\S+) s, '
                 r'cpu (\S+) s, max degree (\d+)')
LARGEST = re.compile(r'largest.*')

ap = argparse.ArgumentParser()
ap.add_argument('inp'); ap.add_argument('--par', required=True); ap.add_argument('--guard', required=True)
ap.add_argument('--variant', action='append', default=[]); ap.add_argument('--w', default='')
ap.add_argument('--mode', default='g2'); ap.add_argument('--pairs', type=int, default=300)
ap.add_argument('--linalg', type=int, default=44); ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--timeout', type=float, default=900); ap.add_argument('--cap', type=float, default=2.6)
ap.add_argument('--tag', default='')
a = ap.parse_args()
tag = a.tag or os.path.basename(a.inp).rsplit('.', 1)[0]
scr = os.path.join(HERE, 'scratch', 'runs'); os.makedirs(scr, exist_ok=True)
os.makedirs(os.path.join(HERE, 'runs'), exist_ok=True)
P = msolve.parse_input(open(a.inp).read(), a.inp)
assert P.report.ok, P.report.summary()
names, p = list(P.variables), P.char
par = [names.index(v) for v in a.par.split(',')]
guard = [names.index(v) for v in a.guard.split(',')]
unk = [j for j in range(len(names)) if j not in par and j not in guard]
base = {j: 1 for j in unk}
for item in filter(None, a.w.split(',')):
    v, k = item.split('='); base[names.index(v)] = int(k)
print('%s: %d polys, prime %d, unknowns %s, parameters %s, guards %s; base vector %s'
      % (os.path.basename(a.inp), len(P.polys), p, [names[j] for j in unk], [names[j] for j in par],
         [names[j] for j in guard], ','.join('%s=%d' % (names[j], base[j]) for j in unk)), flush=True)
bad = 0
for v in a.variant:
    kv = dict(x.split('=') for x in v.split(','))
    k, g = int(kv['k']), int(kv['g'])
    K = {j: base[j] * k for j in unk}
    K.update({j: g for j in guard})
    polys = []
    for f in P.polys:
        d = {}
        for e, c in f.items():
            e2 = tuple(x * K.get(j, 1) for j, x in enumerate(e))
            d[e2] = (d.get(e2, 0) + c) % p
        polys.append(d)
    wtag = '%s_%s_k%d_g%d' % (tag, ('w' + ''.join(str(base[j]) for j in unk)) if a.w else 'w1', k, g)
    fn = os.path.join(scr, wtag + '.ms')
    info = msolve.write_input(fn, polys, p, variables=names, keep_unused=True)
    log = fn[:-3] + '.log'
    t0 = time.time()
    r = msolve.run_msolve(fn, fn[:-3] + '.answer', timeout=a.timeout, mode=a.mode, threads=a.threads,
                          linalg=a.linalg, max_pairs=a.pairs, verbose=2, log_path=log, max_rss_gb=a.cap)
    prof = subprocess.run([sys.executable, os.path.join(ROOT, 'swarm', 'M88', 'cluster', 'f4prof.py'), log,
                           '--bin', '60'], capture_output=True, text=True).stdout
    m = TOT.search(prof)
    lg = [ln for ln in prof.splitlines() if ln.startswith('largest')]
    ok = bool(r.answer.ok)
    d = dict(time=time.strftime('%m-%d %H:%M'), tag=wtag, input=os.path.basename(a.inp), src_sha256=P.sha256
             if hasattr(P, 'sha256') else None, sha256=info.sha256, k=k, g=g, base=a.w or '1', status=r.answer.status,
             unit=bool(ok and r.answer.is_unit), wall=round(r.seconds, 1), timed_out=r.timed_out,
             gb=round((r.max_rss_kb or 0) / 1048576, 2), cpu=float(m.group(6)) if m else None,
             deg=int(m.group(7)) if m else None, rounds=int(m.group(1)) if m else None,
             zero=int(m.group(4)) if m else None, largest=lg[0] if lg else None, mode=a.mode, threads=a.threads,
             pairs=a.pairs, linalg=a.linalg, timeout=a.timeout, cap=a.cap, build=r.summary())
    with open(os.path.join(HERE, 'runs', 'results106.jsonl'), 'a') as fh:
        fh.write(json.dumps(d, default=str) + '\n')
    with open(fn[:-3] + '.f4prof.txt', 'w') as fh:
        fh.write(r.summary() + '\n' + prof)
    if not ok:
        bad += 1
    print('  %-40s %-10s wall %8.1f  cpu %8s  %6.2f GB  deg %-4s rounds %-5s %s'
          % (wtag, 'UNIT' if d['unit'] else ('NONUNIT' if ok else 'UNFINISHED'), d['wall'],
             ('%.0f' % d['cpu']) if d['cpu'] is not None else '-', d['gb'], d['deg'], d['rounds'], d['largest'] or ''),
          flush=True)
    if ok and not d['unit']:
        print('!! NON-UNIT answer under -l %d: not sound; rerun with -l 2 before believing it' % a.linalg, flush=True)
sys.exit(3 if bad else 0)
