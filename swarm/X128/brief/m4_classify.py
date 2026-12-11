"""X128 brief: classify the survivors of a chart-M4 fan run (primaries x, l, c, d; Lin = l - 2x + 2c + 2d) by the
top set of Lin at the sample point.  Top {c, d} only: the M158 referee's cross-chart step sends them to chart A.
usage: m4_classify.py RUN.json"""
import json
import sys
from fractions import Fraction as Fr


def main():
    run = json.load(open(sys.argv[1]))
    cross, other = 0, []
    for s in run['survivors']:
        p = {k: Fr(v) for k, v in s['point'].items()}
        orders = {'x': p.get('m'), 'l': p['lam'], 'c': p['gam'], 'd': p['eps']}
        orders = {k: v for k, v in orders.items() if v is not None}
        top = max(orders.values())
        tops = sorted(k for k, v in orders.items() if v == top)
        if tops == ['c', 'd']:
            cross += 1
        else:
            other.append((s['dim'], {k: str(v) for k, v in p.items()}, tops))
    print('survivors', len(run['survivors']), '| Lin top {c,d} (cross-chart):', cross, '| other:', len(other))
    for o in other:
        print('  dim', o[0], o[1], 'Lin top', o[2])


if __name__ == '__main__':
    main()
