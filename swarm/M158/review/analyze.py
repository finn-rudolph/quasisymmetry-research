"""Classify the survivors of a referee fan run; E1 (profiles eliminated) per survivor.
usage: analyze.py RUN.json [hF1]"""
import sys, os, json
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fan, eng

KEYNAME = {(0, 1, 0, 0, 0): 'x', (0, 0, 1, 0, 0): 'l', (0, 0, 0, 1, 0): 'c', (0, 0, 0, 0, 1): 'd'}
KEYNAME3 = {(0, 1, 0, 0): 'x', (0, 0, 1, 0): 'l', (0, 0, 0, 1): 'z'}


def main():
    d = json.load(open(sys.argv[1]))
    hF1 = len(sys.argv) > 2 and sys.argv[2] == 'hF1'
    chart = d['chart']
    allrows = [r for s in d['stages'] for r in s]
    rows = fan.Rows(chart, allrows)
    from run_fan import PRIMS
    names = PRIMS[chart]
    out = []
    for sv in d['survivors']:
        p0 = [Fr(x) for x in sv['p0']]
        k = sv['dim']
        M = [[Fr(sv['dirs'][j][i]) for j in range(k)] for i in range(len(p0))]
        sig = {r: frozenset(tuple(x) for x in v) for r, v in sv['sig'].items()}
        pc = fan.Piece(p0, M, [], sig, p0)
        res = fan.decide(rows, pc, want_E1=True, hF1=hF1, timeout=300)
        lin = sorted(KEYNAME.get(tuple(x), str(x)) for x in sig['Lin']) if 'Lin' in sig else []
        rec = {'dim': k, 'p0': sv['p0'], 'dirs': sv['dirs'], 'point': sv['point'], 'Lin': lin,
               'status': res['status'], 'E1': res.get('E1'), 'E2': res.get('E2'), 'eqs': res.get('eqs'),
               'presolved': res.get('presolved')}
        canc = (lin == ['c', 'd'])
        rec['cd_cancel'] = canc
        out.append(rec)
        print('dim %d  p0 %s dirs %s  Lin %s  %s' % (k, sv['p0'], sv['dirs'], lin, 'C+D CANCELLATION' if canc else ''))
        print('    status', res['status'], ' E2', res.get('E2'), ' presolved', res.get('presolved'))
        print('    E1', (res.get('E1') or '')[:600].replace('\n', ' '))
    json.dump(out, open(sys.argv[1].replace('.json', '_analysis.json'), 'w'), indent=0)


if __name__ == '__main__':
    main()
