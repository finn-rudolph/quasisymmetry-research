"""M43 step 1: Singular std over Q of a subset of the p0 slice system (does it reach 1, how fast).
usage: qstd.py name i,j,k,...  [timeout]"""
import sys, os, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from singrun import run_sing
from subsets import load, X
from math import lcm, gcd


def qstr(q):
    den = 1
    for c in q.values():
        den = lcm(den, c.denominator)
    ints = {e: int(c * den) for e, c in q.items()}
    g = 0
    for v in ints.values():
        g = gcd(g, v)
    ts = []
    for e, v in ints.items():
        mono = '*'.join('%s^%d' % (n, k) for n, k in zip(X, e) if k)
        ts.append('%d%s' % (v // g, '*' + mono if mono else ''))
    return '+'.join(ts).replace('+-', '-')


if __name__ == '__main__':
    name = sys.argv[1]; idx = [int(i) for i in sys.argv[2].split(',')]
    to = int(sys.argv[3]) if len(sys.argv) > 3 else 600
    P = load()
    scr = 'ring r = 0, (%s), dp;\noption(redSB); option(prot);\nideal I = %s;\nint t0 = timer;\nideal G = std(I);\n' % (
        ','.join(X), ',\n'.join(qstr(P[i]) for i in idx))
    scr += 'print("RESULT size " + string(size(G)) + " dim " + string(dim(G)) + " G1 " + string(G[1]));\nquit;\n'
    out, why, sec, peak = run_sing(scr, timeout=to)
    lines = out.splitlines()
    res = [l for l in lines if l.startswith('RESULT')]
    prot = ''.join(l for l in lines if not l.startswith('RESULT'))
    print(name, idx, 'killed:', why, '%.1fs' % sec, '%d MB' % peak, res)
    print('prot tail:', prot[-400:])
