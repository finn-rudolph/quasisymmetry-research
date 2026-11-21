"""M61: run msolve on one input through qslib.msolve.run_msolve and print one JSON line (RUN ...): answer (UNIT / vdim /
NO ANSWER), seconds, peak RSS, sha256 of the input, F4 summary read from the -v 2 log (rounds, max degree, last row,
pairs at the end, largest matrix). While msolve runs, a thread samples the child's RSS and the last F4 row of the log
every --sample seconds and appends "elapsed rss_mb last_row" lines to <log>.rss (the msolve log is block-buffered, so
the row is the last flushed one). With --keep DIR the log and the RSS trace are copied to DIR as .txt files (the log
cut to its first 40 and last 400 lines if it exceeds 1.5 MB).
Based on swarm/M61/prior/run61.py (the prior-art check's runner).
Last updated 2026-11-21 09:40 by M61 (Claude Opus 5.5)
usage: swarm/sw run M61 swarm/M61/run61.py FILE.ms --mode g2 [--threads 2] [--timeout 600] [--linalg 2|44]
       [--pairs 300] [--sample 15] [--keep swarm/M61/runs --tag NAME]
Evidence: a [1] mod p is a CLAIM; a vdim read from a -l 44 run is not sound (probabilistic linear algebra), so counts
are taken with -l 2 (exact)."""
import argparse, hashlib, json, os, re, shutil, sys, threading, time
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('path')
ap.add_argument('--mode', default='g2')
ap.add_argument('--threads', type=int, default=2)
ap.add_argument('--timeout', type=float, default=600)
ap.add_argument('--linalg', type=int, default=2)
ap.add_argument('--pairs', type=int, default=300)
ap.add_argument('--param', type=int, default=0)
ap.add_argument('--elim', type=int, default=0)
ap.add_argument('--sample', type=float, default=15)
ap.add_argument('--keep', default='')
ap.add_argument('--tag', default='')
A = ap.parse_args()
log = A.path + '.log'
rssf = log + '.rss'
sha = hashlib.sha256(open(A.path, 'rb').read()).hexdigest()
ROW = re.compile(r'^\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*x\s*(\d+)\s+([\d.]+)%\s+(\d+)\s+new\s+(\d+)\s+zero\s+([\d.]+)\s*\|\s*([\d.]+)', re.M)
stop = threading.Event()


def child_pids():
    me = os.getpid()
    out = []
    try:
        for tid in os.listdir('/proc/%d/task' % me):
            try:
                out += [int(x) for x in open('/proc/%d/task/%s/children' % (me, tid)).read().split()]
            except OSError:
                pass
    except OSError:
        pass
    return out


def rss_mb(pid):
    try:
        for line in open('/proc/%d/status' % pid):
            if line.startswith('VmRSS:'):
                return int(line.split()[1]) // 1024
    except OSError:
        return None
    return None


def last_row():
    try:
        with open(log, 'rb') as fh:
            fh.seek(0, 2)
            n = fh.tell()
            fh.seek(max(0, n - 4000))
            txt = fh.read().decode('utf-8', 'replace')
        rows = ROW.findall(txt)
        if rows:
            r = rows[-1]
            return 'deg %s sel %s pairs %s mat %sx%s new %s zero %s' % (r[0], r[1], r[2], r[3], r[4], r[6], r[7])
    except OSError:
        pass
    return '-'


def sampler():
    t0 = time.time()
    with open(rssf, 'w') as fh:
        fh.write('# elapsed_s rss_mb last_flushed_f4_row (%s)\n' % os.path.basename(A.path))
        while not stop.wait(A.sample):
            pids = child_pids()
            r = max([rss_mb(q) or 0 for q in pids] or [0])
            fh.write('%7.0f %6d %s\n' % (time.time() - t0, r, last_row()))
            fh.flush()


th = threading.Thread(target=sampler, daemon=True)
th.start()
r = msolve.run_msolve(A.path, timeout=A.timeout, mode=A.mode, threads=A.threads, linalg=A.linalg,
                      max_pairs=A.pairs, param=A.param, elim=A.elim, verbose=2, log_path=log)
stop.set()
th.join(timeout=5)
out = dict(file=os.path.basename(A.path), sha256=sha, mode=A.mode, linalg=A.linalg, threads=A.threads, pairs=A.pairs,
           seconds=round(r.seconds, 1), maxrss_mb=(r.max_rss_kb or 0) // 1024, rc=r.returncode,
           rlimit_as_gb=round(r.rlimit_as[0] / 2 ** 30, 2) if r.rlimit_as[0] > 0 else -1)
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
try:
    txt = open(log, errors='replace').read()
    rows = ROW.findall(txt)
    if rows:
        degs = [int(x[0]) for x in rows]
        out['f4_rounds'] = len(rows)
        out['f4_maxdeg'] = max(degs)
        out['f4_last'] = ' '.join(rows[-1][:5]) + ' new %s zero %s' % (rows[-1][6], rows[-1][7])
        big = max(rows, key=lambda x: int(x[3]) * int(x[4]))
        out['f4_maxmat'] = '%sx%s (deg %s)' % (big[3], big[4], big[0])
        out['f4_maxpairs'] = max(int(x[2]) for x in rows)
        out['f4_real_s'] = round(sum(float(x[8]) for x in rows), 1)
        out['f4_cpu_s'] = round(sum(float(x[9]) for x in rows), 1)
        out['f4_new'] = sum(int(x[6]) for x in rows)
        out['f4_zero'] = sum(int(x[7]) for x in rows)
    m = re.search(r'#pairs reduced\s+(\d+)', txt)
    if m:
        out['pairs_reduced'] = int(m.group(1))
except OSError:
    pass
if A.keep:
    tag = A.tag or os.path.basename(A.path).replace('.ms', '')
    os.makedirs(A.keep, exist_ok=True)
    try:
        lines = open(log, errors='replace').read().splitlines()
        if sum(len(x) + 1 for x in lines) > 1500000:
            lines = lines[:40] + ['... (%d lines cut) ...' % (len(lines) - 440)] + lines[-400:]
        with open(os.path.join(A.keep, 'log_%s.txt' % tag), 'w') as fh:
            fh.write('# %s sha256 %s\n# RUN %s\n' % (os.path.basename(A.path), sha, json.dumps(out)))
            fh.write('\n'.join(lines) + '\n')
        shutil.copy(rssf, os.path.join(A.keep, 'rss_%s.txt' % tag))
    except OSError as e:
        out['keep_error'] = str(e)[:80]
print('RUN', json.dumps(out), flush=True)
