"""M123 brief writer: run several price_series jobs concurrently (one process each, at most 8 at a time).

usage: swarm/sw run M123 swarm/M123/brief/run_jobs.py BIN SEED JOBFILE
JOBFILE lines: 'MATRIX N OUTPREFIX K'  ->  BIN MATRIX SEED K N OUTPREFIX.K<k>.txt
Exit status 3 if any job fails.
"""
import subprocess, sys, time

binary, seed, jobfile = sys.argv[1:]
jobs = [l.split() for l in open(jobfile) if l.strip()]
t = time.time()
running, failed = [], []
for m, n, prefix, k in jobs:
    while len(running) >= 8:
        for pr in running[:]:
            if pr[0].poll() is not None:
                running.remove(pr)
                if pr[0].returncode: failed.append(pr[1])
        time.sleep(1)
    running.append((subprocess.Popen([binary, m, seed, k, n, f'{prefix}.K{k}.txt'],
                                     stderr=open(f'{prefix}.K{k}.log', 'w')), f'{prefix}.K{k}'))
for pr in running:
    if pr[0].wait(): failed.append(pr[1])
print(f'{len(jobs)} jobs, {time.time() - t:.1f} s; failed: {failed}', flush=True)
sys.exit(3 if failed else 0)
