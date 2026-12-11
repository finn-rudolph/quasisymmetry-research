"""X128 brief (from X116's e1_survivors.py): E1 at every survivor of a frozen-row fan, no region filter.

usage: e1_survivors.py CHART RUN.json STAGES
Rebuilds each survivor piece of RUN.json, keeps those whose sample point has m <= 0 (or no m) and lam > 0, and calls
the referee's fan.decide with want_E1=True (h_F symbolic; guards: leading coefficients, dl, hF).
"""
import json
import os
import sys
from fractions import Fraction as Fr

HERE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'X116', 'brief'))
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
        if 'gam' in p and 'eps' in p:
            o = {'x': p.get('m'), 'l': p['lam'], 'c': p['gam'], 'd': p['eps']}
            o = {kk: vv for kk, vv in o.items() if vv is not None}
            top = max(o.values())
            if sorted(kk for kk, vv in o.items() if vv == top) == ['c', 'd']:
                continue  # Lin top {c, d}: cross-chart to chart A (M158 REVIEW, cross-chart logic)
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
