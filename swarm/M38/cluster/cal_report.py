"""M38 cluster/cal_report.py: hit rates of the calibration job CAL.
Reads OUT/CALI_<k>.txt, OUT/CALP_<k>.txt, OUT/CALN_<k>.txt (the worker summary lines of search.py) and prints, per
plant and pooled: starts tried, starts dropped in the stage-9 phase, hits, hit rate with an exact Poisson 95 % interval
(0 hits: upper bound 3/n, the rule of three).
Usage: python swarm/M38/cluster/cal_report.py OUT
"""
import sys, os, re, glob
from scipy.stats import chi2


def ci(k, n):
    lo = chi2.ppf(0.025, 2 * k) / (2 * n) if k > 0 else 0.0
    hi = chi2.ppf(0.975, 2 * k + 2) / (2 * n)
    return lo, hi


out = sys.argv[1]
pat = re.compile(r'worker (\d+): starts tried (\d+), dropped in the stage-\d+ phase (\d+), rows (\d+), hits of the planted set (\d+)')
for tag, name in (('CALN', 'sanity (starts next to the plant; every start must be a hit)'), ('CALI', 'planted ISOLATED zeros'), ('CALP', 'planted 3-planes')):
    files = sorted(glob.glob(os.path.join(out, tag + '_*.txt')), key=lambda f: int(re.findall(r'_(\d+)\.txt$', f)[0]))
    if not files:
        continue
    print('== %s' % name)
    T = D = H = 0
    for fn in files:
        k = int(re.findall(r'_(\d+)\.txt$', fn)[0])
        t = d = h = nw = 0
        for line in open(fn):
            m = pat.search(line)
            if m:
                nw += 1; t += int(m.group(2)); d += int(m.group(3)); h += int(m.group(5))
        if t == 0:
            print('  plant %2d: no worker summary (run incomplete?)' % k); continue
        lo, hi = ci(h, t)
        print('  plant %2d: %d workers, starts %7d (dropped %6d), hits %5d, rate %.2e  [%.1e, %.1e]' % (k, nw, t, d, h, h / t, lo, hi))
        T += t; D += d; H += h
    if T:
        lo, hi = ci(H, T)
        print('  pooled  : starts %d (dropped %d), hits %d, mean rate %.2e  [%.1e, %.1e]' % (T, D, H, H / T, lo, hi))
