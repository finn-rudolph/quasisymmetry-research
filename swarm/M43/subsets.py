"""M43 step 1: which subsets of the stage-<=10 slice system at p0 (M42 core_slice, 5 core + 13 stage-10 polys in
s1v,s2v,nr2,nr3,ni2) generate the unit ideal mod a prime?  Singular std (off qslib).
usage: subsets.py prime mode    mode = scan | greedy"""
import sys, os, json, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from singrun import run_sing
SLICE = os.path.join(HERE, '..', 'M42', 'runs', 'core_1_m2_3o2_L10.json')
X = ['s1v', 's2v', 'nr2', 'nr3', 'ni2']


def load():
    d = json.load(open(SLICE))['stage10']
    assert d['vars'] == X
    return [{tuple(e): Fraction(c) for e, c in P} for P in d['polys']]


def to_sing(q, p):
    ts = []
    for e, c in q.items():
        v = (c.numerator % p) * pow(c.denominator % p, -1, p) % p if p else None
        if p and v == 0:
            continue
        mono = '*'.join('%s^%d' % (n, k) for n, k in zip(X, e) if k)
        ts.append('%d%s' % (v, '*' + mono if mono else ''))
    return '+'.join(ts) if ts else '0'


def is_unit(polys, idx, p, timeout=300):
    scr = 'ring r = %d, (%s), dp;\noption(redSB);\nideal I = %s;\nideal G = std(I);\n' % (
        p, ','.join(X), ',\n'.join(to_sing(polys[i], p) for i in idx))
    scr += 'print("VDIM " + string(vdim(G)) + " DIM " + string(dim(G)) + " SIZE " + string(size(G)));\nquit;\n'
    out, why, sec, peak = run_sing(scr, timeout=timeout)
    res = None
    for l in out.splitlines():
        if l.startswith('VDIM'):
            res = l
    return res, why, sec, peak


if __name__ == '__main__':
    p = int(sys.argv[1]); mode = sys.argv[2]
    P = load()
    if mode == 'scan':
        tests = [('all18', list(range(18))), ('G13', list(range(5, 18))), ('core5', list(range(5)))]
        for j in range(5, 18):
            tests.append(('core5+g%d' % j, list(range(5)) + [j]))
        for name, idx in tests:
            r = is_unit(P, idx, p)
            print(name, r, flush=True)
    elif mode == 'greedy':
        idx = list(range(18))
        # drop large polynomials first
        order = sorted(range(18), key=lambda i: -len(P[i]))
        for i in order:
            trial = [j for j in idx if j != i]
            r = is_unit(P, trial, p, timeout=200)
            unit = r[0] is not None and r[0].startswith('VDIM 0 DIM -1')
            print('drop %d (%d terms): %s -> %s' % (i, len(P[i]), r, 'drop' if unit else 'keep'), flush=True)
            if unit:
                idx = trial
        print('minimal unit subset', idx, [len(P[i]) for i in idx], flush=True)
