"""X116 brief: the profile-free leading ideal E1 at the survivors of the frozen-row fans that meet the region.

usage: e1_survivors.py CHART RUN.json STAGES
Rebuilds each survivor piece of RUN.json, keeps those whose sample point has m <= 0 (or no m) and lam > 0, and calls
the referee's fan.decide with want_E1=True (h_F symbolic; guards: leading coefficients, dl, hF).
"""
import json
import os
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
REV = os.path.abspath(os.path.join(HERE, '..', '..', 'M158', 'review'))
sys.path.insert(0, REV)
sys.path.insert(0, HERE)
import engA_frozen  # noqa: E402
sys.modules['engA'] = engA_frozen
import fan  # noqa: E402


def main():
    chart, path, stages = sys.argv[1], sys.argv[2], sys.argv[3]
    rows_ = [r for s in stages.split(';') for r in s.split(',')]
    run = json.load(open(path))
    rows = fan.Rows(chart, rows_)
    for s in run['survivors']:
        p = {k: Fr(v) for k, v in s['point'].items()}
        if not ((p.get('m') is None or p['m'] <= 0) and p['lam'] > 0):
            continue
        n = len(s['p0'])
        k = s['dim']
        p0 = [Fr(v) for v in s['p0']]
        M = [[Fr(s['dirs'][j][i]) for j in range(k)] for i in range(n)]
        ineqs = [([Fr(a) for a in al], Fr(be)) for al, be in s['ineqs']]
        sig = {r: frozenset(tuple(kk) for kk in keys) for r, keys in s['sig'].items()}
        pt = [Fr(v) for v in p.values()]
        pc = fan.Piece(p0, M, ineqs, sig, [p[nm] for nm in p])
        res = fan.decide(rows, pc, want_E1=True, timeout=300)
        print(chart, s['point'], 'dim', k, 'range', s.get('range'), '->', res.get('status'),
              '| E1:', str(res.get('E1', ''))[:300], '| E2:', str(res.get('E2', ''))[:120], flush=True)


if __name__ == '__main__':
    main()
