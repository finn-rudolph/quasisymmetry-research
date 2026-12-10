"""X116 brief: survivors and decided cells of chart A (frozen rows) in the GermCellII region (m <= 0, lam > 0).

usage: analyze_A.py RUN.json [RUN.json ...]   (charts A, Ax0, Az0 of run_fan_frozen.py, or xz, z of run_fan.py)
Prints every survivor with its exponent range, and per chart the number of recorded cells whose sample point lies in
the region (or whose range meets it), by status.
"""
import json
import sys
from collections import Counter
from fractions import Fraction as Fr


def region_pt(chart, p):
    m = p.get('m')
    lam = p.get('lam')
    return (m is None or m <= 0) and lam is not None and lam > 0


def main():
    for path in sys.argv[1:]:
        run = json.load(open(path))
        chart = run['chart']
        print('==', chart, path)
        for s in run['survivors']:
            p = {k: Fr(v) for k, v in s['point'].items()}
            print('  survivor dim', s['dim'], s['point'], 'dirs', s['dirs'], 'range', s.get('range'),
                  'IN REGION' if region_pt(chart, p) else '')
        cnt = Counter()
        for rec in run['cells']:
            p = {k: Fr(v) for k, v in rec['point'].items()}
            if region_pt(chart, p):
                cnt[(rec['stage'], rec['status'])] += 1
        print('  recorded cells with sample point in the region:', sum(cnt.values()))
        for k in sorted(cnt):
            print('    stage', k[0], k[1], cnt[k])
        for rec in run['cells']:
            if 'nonlinear' in rec['status']:
                print('  nonlinear-locus record:', rec['point'], rec['status'], {k: rec[k] for k in rec if k in ('E2comps', 'E2')})


if __name__ == '__main__':
    main()
