"""X116 brief, first test: survivors of the referee's M4 fan (M158 review/run_fan.py) in the GermCellII region.

usage: analyze_m4.py RUN.json [RUN_RAW.json]
Region: x bounded (m <= 0; chart z: x == 0) and l polar (lam > 0); exponents = pole orders in units of nu(T).
For each survivor piece whose sample point lies in the region, report whether the top set of the linear row
Lin = l - 2x + 2c + 2d is {c, d} (then gam = eps > max(m, lam): the place lies in chart A, M158 REVIEW cross-chart
step) or not (then the piece must be cell (ii): lam = 1 and gam, eps <= 1).
"""
import json
import sys
from fractions import Fraction as Fr


def load(path):
    return json.load(open(path))


def classify(run):
    chart = run['chart']
    names = ['m', 'lam', 'gam', 'eps'] if chart == 'xz' else ['lam', 'gam', 'eps']
    out = []
    for s in run['survivors']:
        p = {k: Fr(v) for k, v in s['point'].items()}
        m = p.get('m', None)
        lam = p['lam']
        inreg = (m is None or m <= 0) and lam > 0
        if not inreg:
            continue
        lin = s['sig'].get('Lin')
        # keys are [k, a, b, pc, qd] for T^k x^a l^b c^pc d^qd (chart z: x absent but key layout kept)
        tops = set()
        for kk in lin:
            kk = list(kk)
            if kk[3] == 1:
                tops.add('c')
            elif kk[4] == 1:
                tops.add('d')
            elif kk[2] == 1:
                tops.add('l')
            elif kk[1] == 1:
                tops.add('x')
        cd = tops == {'c', 'd'}
        out.append((s['dim'], {k: str(v) for k, v in p.items()}, s['dirs'], sorted(tops), cd, s.get('range')))
    return out


def main():
    run = load(sys.argv[1])
    res = classify(run)
    print('chart', run['chart'], 'stages', run['stages'])
    print('survivors in the region:', len(res))
    ncd = sum(1 for r in res if r[4])
    print('  with Lin top {c,d} (cross-chart to chart A):', ncd)
    print('  others (must be cell (ii): lam = 1, gam, eps <= 1):', len(res) - ncd)
    for dim, pt, dirs, tops, cd, rng in res:
        if not cd:
            print('    dim', dim, pt, 'dirs', dirs, 'Lin top', tops)
    if len(sys.argv) > 2:
        raw = classify(load(sys.argv[2]))
        print('reference run (raw rows):', len(raw), 'in region;', sum(1 for r in raw if r[4]), 'with Lin top {c,d}')
        for dim, pt, dirs, tops, cd, rng in raw:
            if not cd:
                print('    dim', dim, pt, 'dirs', dirs, 'Lin top', tops)


if __name__ == '__main__':
    main()
