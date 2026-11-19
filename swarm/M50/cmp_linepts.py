"""M50: check e50line.py's conditions on the line (fraction-free c-jet elimination over Q[t], the input of the Singular
elimination) against qexp's symbolic export at random points t0 of the line, mod P, with the tests of cmp2.py
(I_9 equal; stage-10 rows equal modulo I_9).
usage: cmp_linepts.py runs/line_<tag>.json.out [n_points=2]
"""
import sys, os, json, random, time, subprocess
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e50 import Exporter, tri_elim, CORE10_ORDER
from cmp_point import qexp_rows_at, QFILE, sing_poly, parse_sing, rank_of
from cmp2 import CORE, TOP10

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    J = json.load(open(sys.argv[1]))
    npts = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    P = 2147483629
    base = [Fraction(x) for x in J['base']]
    d = [Fraction(x) for x in J['dir']]
    names = J['names']
    it = names.index('t')
    rng = random.Random(23)
    allok = True
    for k in range(npts):
        t0v = Fraction(rng.randint(1, 10 ** 6), rng.randint(1, 10 ** 6))
        pt = [b + t0v * dd for b, dd in zip(base, d)]
        E = Exporter(10, point=pt, p=P, verbose=False)
        tv = t0v.numerator % P * pow(t0v.denominator, -1, P) % P
        mine = {}
        for lab, st, poly in zip(J['labels'], J['stages'], J['polys']):
            acc = {}
            for ek, cs in poly.items():
                ex = [int(e) for e in ek.split(',')]
                c = Fraction(cs)
                v = c.numerator % P * pow(c.denominator % P, -1, P) * pow(tv, ex[it], P) % P
                mon = [0] * len(E.names)
                for i, n in enumerate(names):
                    if i != it and ex[i]:
                        mon[E.ix[n]] = ex[i]
                acc[tuple(mon)] = (acc.get(tuple(mon), 0) + v) % P
            mine.setdefault(st, []).append((lab, E.ctx.from_dict({m: c for m, c in acc.items() if c})))
        qx = qexp_rows_at(E, QFILE, pt)
        Q9 = [(w, lab, f) for w in range(5, 10) for lab, f in qx[w]]
        M9 = [(w, lab, f) for w in range(5, 10) for lab, f in mine[w]]
        pass9 = [o for o in CORE10_ORDER if o[0] == 9]
        sQ, CQ, _ = tri_elim(E, Q9, pass9)
        sM, CM, _ = tri_elim(E, M9, pass9)
        ap = lambda s, f: f.compose(*[s.get(n, E.gen[n]) for n in E.names])
        MQ = [ap(sQ, f) for w, l, f in M9]
        QM = [ap(sM, f) for w, l, f in Q9]
        N10Q = [ap(sQ, f) for l, f in qx[10]]
        N10M = [ap(sQ, f) for l, f in mine[10]]
        lst = lambda fs: ','.join(sing_poly(f) for f in fs) if fs else '0'
        used = [n for n in E.names if any(f.degrees()[E.ix[n]] > 0 for f in MQ + QM + N10Q + N10M
                                          + [f for s, l, f in CQ + CM] if not f.is_zero())]
        assert set(used) <= set(CORE + TOP10), used
        L = ['option(redSB);', 'short = 0;', 'ring R = %d, (%s), dp;' % (P, ','.join([v for v in TOP10 if v in used] + CORE)),
             'ideal CQ = %s;' % lst([f for s, l, f in CQ]), 'ideal CM = %s;' % lst([f for s, l, f in CM]),
             'ideal MQ = %s;' % lst(MQ), 'ideal QM = %s;' % lst(QM),
             'ideal N10Q = %s;' % lst(N10Q), 'ideal N10M = %s;' % lst(N10M),
             'ideal SQ = std(CQ); ideal SM = std(CM);',
             'print("FLAGS " + string(size(reduce(SQ, SM)) == 0 && size(reduce(SM, SQ)) == 0) + " " + string(size(reduce(MQ, SQ)) == 0) + " " + string(size(reduce(QM, SM)) == 0));',
             'ideal A = reduce(N10Q, SQ); ideal B = reduce(N10M, SQ); int i;',
             'for (i = 1; i <= ncols(A); i++) { print("NQ " + string(A[i])); }',
             'for (i = 1; i <= ncols(B); i++) { print("NM " + string(B[i])); }', 'quit;']
        sfile = os.path.join(HERE, 'runs', 'cmplinept%d.sing' % k)
        open(sfile, 'w').write('\n'.join(L) + '\n')
        out = subprocess.run(['Singular', '-q', '--no-warn', sfile], capture_output=True, text=True, timeout=1200).stdout
        NQ = [parse_sing(l[3:], E) for l in out.splitlines() if l.startswith('NQ ')]
        NM = [parse_sing(l[3:], E) for l in out.splitlines() if l.startswith('NM ')]
        flags = [l for l in out.splitlines() if l.startswith('FLAGS')]
        a = [f for f in NQ if not f.is_zero()]; b = [f for f in NM if not f.is_zero()]
        ra, rb, rab = rank_of(a, P), rank_of(b, P), rank_of(a + b, P)
        ok = flags == ['FLAGS 1 1 1'] and ra == rb == rab
        allok &= ok
        print('t0 = %s (p = %s): %s; stage-10 ranks %d %d %d -> %s' % (t0v, [str(x) for x in pt], flags, ra, rb, rab,
                                                                      'AGREE' if ok else 'DISAGREE'), flush=True)
    print('RESULT', 'AGREE' if allok else 'DISAGREE')


if __name__ == '__main__':
    main()
