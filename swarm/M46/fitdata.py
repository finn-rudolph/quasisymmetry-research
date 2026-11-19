"""M46: parse runs/decomp/9_*.txt (minimal primes of the stage-9 B-tops at points (1, g0, s0)) into chart data
(chart nr2 = 1) of the components.  Prints a table; library: table() -> {(g0, s0): {'C4': (S1,S2,N3,I2), 'C3': ..,
'C6': (A, c, D, E, G) with S1 = A + c I2, S2 = D + E I2 + G I2^2, 'C2': dict of coefficients}}"""
import os, glob, re
from fractions import Fraction
import sympy as sp
from m46lib import RUNS

s1v, s2v, nr2, nr3, ni2 = sp.symbols('s1v s2v nr2 nr3 ni2')
XS = (s1v, s2v, nr2, nr3, ni2)


def parse(fn):
    txt = open(fn).read()
    head = txt.split('\n', 1)[0]
    pt = tuple(Fraction(v) for v in head.split()[1].split(','))
    comps = []
    for blk in re.findall(r'component: dim (\d+) deg (\d+) ngens \d+\n(.*?)\nend', txt, flags=re.S):
        gens = [sp.Poly(sp.sympify(g.strip().rstrip(',').replace('^', '**')), *XS) for g in blk[2].split('\n') if g.strip()]
        comps.append((int(blk[0]), int(blk[1]), gens))
    return pt, comps


def co(P, mon):
    return Fraction(int(P.coeff_monomial(mon)))


def classify(pt, comps):
    out = {}
    for dim, deg, gens in comps:
        strs = [str(g.as_expr()) for g in gens]
        if dim == 2 and deg == 1 and 'nr2' in strs:
            out['C1'] = True
        elif dim == 2 and deg == 6:
            g1 = [g for g in gens if g.degree(s1v) == 1][0]
            g2 = [g for g in gens if g.degree(s2v) == 1][0]
            g3 = [g for g in gens if g.degree(s1v) == 0 and g.degree(s2v) == 0][0]
            a = co(g1, s1v)
            d = co(g2, s2v)
            out['C2'] = {'A': -co(g1, nr2**2) / a, 'c': -co(g1, ni2) / a,
                         'D': -co(g2, nr2**4) / d, 'E': -co(g2, nr2 * nr3) / d, 'Fq': -co(g2, nr2**2 * ni2) / d,
                         'G': -co(g2, ni2**2) / d,
                         'sextic': {lab: co(g3, m) / co(g3, nr3**2) for lab, m in
                                    (('q600', nr2**6), ('q310', nr2**3 * nr3), ('q020', nr3**2), ('q401', nr2**4 * ni2),
                                     ('q111', nr2 * nr3 * ni2), ('q202', nr2**2 * ni2**2), ('q003', ni2**3))}}
        elif dim == 2 and deg == 1:
            g1 = [g for g in gens if g.degree(s1v) == 1][0]
            g2 = [g for g in gens if g.degree(s2v) == 1][0]
            a = co(g1, s1v)
            d = co(g2, s2v)
            key = 'C5' if co(g1, nr2**2) == 0 else 'C6'
            out[key] = (-co(g1, nr2**2) / a, -co(g1, ni2) / a, -co(g2, nr2**4) / d, -co(g2, nr2**2 * ni2) / d,
                        -co(g2, ni2**2) / d)
        elif dim == 1 and deg == 2:
            g0 = [g for g in gens if g.degree(nr2) == 2 and g.degree(s1v) == 0 and g.degree(nr3) == 0][0]
            g1 = [g for g in gens if g.degree(s1v) == 1][0]
            g3 = [g for g in gens if g.degree(nr3) == 1][0]
            g2 = [g for g in gens if g.degree(s2v) == 1][0]
            I2 = -co(g0, nr2**2) / co(g0, ni2)
            S1 = -co(g1, ni2) / co(g1, s1v) * I2
            N3 = -co(g3, nr2 * ni2) / co(g3, nr3) * I2
            S2 = -co(g2, ni2**2) / co(g2, s2v) * I2**2
            # C3 = z5 with h0 -> s0 : I2 = -2/s0
            key = 'C3' if I2 == -2 / pt[2] and 'C3' not in out else 'C4'
            if key in out:
                key = 'C4b'
            out[key] = (S1, S2, N3, I2)
    return out


def table():
    T = {}
    for fn in sorted(glob.glob(os.path.join(RUNS, 'decomp', '9_*.txt'))):
        pt, comps = parse(fn)
        assert pt[0] == 1
        T[(pt[1], pt[2])] = classify(pt, comps)
    return T


if __name__ == '__main__':
    T = table()
    for k in sorted(T):
        v = T[k]
        print('g0,s0 = %s,%s:' % k, 'comps', sorted(v.keys()))
        for name in ('C3', 'C4', 'C4b', 'C6'):
            if name in v:
                print('    ', name, [str(x) for x in v[name]])
        if 'C2' in v:
            c2 = v['C2']
            print('     C2', {kk: str(vv) for kk, vv in c2.items() if kk != 'sextic'})
