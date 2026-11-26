"""M94 prior-art check, first test (b2): CORE10's stage-9 point (line coordinates x = (s1v, s2v, nr2, nr3, ni2)) and
the five rows along E_T(R) half-arcs that reach g = 0: does x stay bounded while the jet escapes (gedge_jet.py)?
Re-track as gedge_jet.py; CORE10's point by M81's arcs.core_at (continuation, elimination restart), float64.
usage: gedge_core.py INDEX:DIRECTION:STEPS [...]"""
import os, sys, json, math
os.environ['M81_STOPDELL'] = '0'
os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
import arcs


def main():
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    st_all = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}
    for arg in sys.argv[1:]:
        idx, dn, K = arg.split(':'); idx = int(idx); K = int(K)
        st = st_all[idx]
        X0 = np.array([float(v) for v in st['X']])
        Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
        col = []
        arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(v) for v in st['x25']], collect=col)
        print('# arc %d %s: %d points; columns: step, h, g, s, max|x| (CORE10), x, log10 |row|/f_abs for core[8] [5] [9] [6] [17]' % (idx, dn, len(col)))
        xprev = None
        for k, (step, Y) in enumerate(col):
            x, rows, how = arcs.core_at(Y.real, xprev)
            if x is None:
                continue
            xprev = x
            if abs(Y[9]) < 0.1 and (k % 10 == 0 or k >= len(col) - 6):
                print('  %4d %8.5f %+.2e %+8.5f %8.2e  [%s]  %s  (%s)' % (step, Y[11], Y[9], Y[10], np.max(np.abs(x)),
                      ' '.join('%+.3e' % v for v in x), ' '.join('%6.2f' % math.log10(abs(v) / fa) for v, fa in rows), how), flush=True)


if __name__ == '__main__':
    main()
