"""M61: digest of an msolve -v 2 F4 log (and of run61.py's RSS trace) at fixed time marks, to compare runs (weighted vs
DRL, line vs plane). Times are the cumulative real round times printed by msolve (symbolic preprocessing and linear
algebra of each round), which lag the wall clock slightly; RSS is the sample of run61.py nearest in wall time.
Columns: t_s (cumulative round time), rounds, deg (current), maxdeg, pairs (list size after the round), mat (rows x
cols of the round), sel, new, zero (cumulative), rss_mb.
Last updated 2026-11-21 10:55 by M61 (Claude Opus 5.5)
usage: python swarm/M61/trace.py LOG [--rss RSSFILE] [--every 120]"""
import argparse, re

ap = argparse.ArgumentParser()
ap.add_argument('log')
ap.add_argument('--rss', default='')
ap.add_argument('--every', type=float, default=120)
A = ap.parse_args()
ROW = re.compile(r'^\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*x\s*(\d+)\s+([\d.]+)%\s+(\d+)\s+new\s+(\d+)\s+zero\s+([\d.]+)\s*\|\s*([\d.]+)', re.M)
rows = ROW.findall(open(A.log, errors='replace').read())
rss = []
if A.rss:
    for line in open(A.rss):
        if line.startswith('#'):
            continue
        f = line.split()
        if len(f) >= 2:
            rss.append((float(f[0]), int(f[1])))


def rss_at(t):
    if not rss:
        return '-'
    return str(min(rss, key=lambda x: abs(x[0] - t))[1])


print('%8s %6s %4s %6s %7s %17s %5s %8s %8s %7s' % ('t_s', 'rounds', 'deg', 'maxdeg', 'pairs', 'mat', 'sel', 'new', 'zero', 'rss_mb'))
t = 0.0; mark = A.every; maxdeg = 0; new = zero = 0
for k, r in enumerate(rows):
    t += float(r[8]); maxdeg = max(maxdeg, int(r[0])); new += int(r[6]); zero += int(r[7])
    if t >= mark or k == len(rows) - 1:
        print('%8.0f %6d %4s %6d %7s %17s %5s %8d %8d %7s' % (t, k + 1, r[0], maxdeg, r[2], r[3] + 'x' + r[4], r[1], new, zero, rss_at(t)))
        while mark <= t:
            mark += A.every
