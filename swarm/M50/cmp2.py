"""M50 step 2 (GB-light version): compare e50's raw conditions with qexp's at a rational point p, mod a large prime P.

Std of the intermediate (positive-dimensional) ideals I_7, I_8 does not finish in Singular in minutes, so the comparison
uses the triangular structure at p (field arithmetic, constant pivots, own code e50.tri_elim):
  sigma_Q: eliminate the 14 stage-9 unknowns (CORE10 order) with pivot rows from qexp's stage<=9 rows;
           I_9(Q) = (v - phi_v) + (C9_Q), C9_Q = the 5 remaining polys in (s1v, s2v, nr2, nr3, ni2);
  sigma_M: the same from e50's rows.
Tests (Singular std of the 5-variable cores only):
  (A) I_9(e50) = I_9(qexp):  sigma_Q(e50 rows of stage <= 9) in (C9_Q)  and  sigma_M(qexp rows of stage <= 9) in (C9_M);
      also std(C9_Q) == std(C9_M) (reduced, same ring and order) and vdim.
  (B) stage 10:  span NF(sigma_Q(qexp stage-10 rows)) == span NF(sigma_Q(e50 stage-10 rows)), NF modulo std(C9_Q)
      (a canonical normal form modulo I_9(Q) in the block order lex(14) > dp(rest)); ranks in Python.
usage: cmp2.py h0,g0,s0 [P]
"""
import sys, os, time, subprocess
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e50 import Exporter, eliminate_cjets, tri_elim, CORE10_ORDER
from cmp_point import qexp_rows_at, QFILE, sing_poly, parse_sing, rank_of

HERE = os.path.dirname(os.path.abspath(__file__))
CORE = ['s1v', 's2v', 'nr2', 'nr3', 'ni2']
TOP10 = ['a7v', 'ni7', 'nr7', 's5v', 's6v']


def main():
    pt = [Fraction(x) for x in sys.argv[1].split(',')]
    P = int(sys.argv[2]) if len(sys.argv) > 2 else 2147483629
    t0 = time.time()
    E = Exporter(10, point=pt, p=P, verbose=False)
    raw = E.raw()
    lc = E.linecheck(7)
    mine, clog = eliminate_cjets(E, raw, verbose=False)
    qx = qexp_rows_at(E, QFILE, pt)
    print('point %s P %d; e50 line check %s; rows e50 %s qexp %s' % (
        sys.argv[1], P, all(lc.values()), [len(mine[w]) for w in range(5, 11)], [len(qx[w]) for w in range(5, 11)]))
    Q9 = [(w, lab, f) for w in range(5, 10) for lab, f in qx[w]]
    M9 = [(w, lab, f) for w in range(5, 10) for lab, f in mine[w]]
    pass9 = [o for o in CORE10_ORDER if o[0] == 9]
    sQ, CQ, logQ = tri_elim(E, Q9, pass9)
    sM, CM, logM = tri_elim(E, M9, pass9)
    print('pass 9 pivots (qexp rows):', ' '.join('%s<-%s' % (v, lab) for v, lab, st, c in logQ))
    print('pass 9 pivots (e50 rows): ', ' '.join('%s<-%s' % (v, lab) for v, lab, st, c in logM))
    print('C9 sizes: qexp %d polys %s, e50 %d polys %s' % (len(CQ), [len(f) for s, l, f in CQ], len(CM),
                                                            [len(f) for s, l, f in CM]))

    def apply(subs, f):
        imgs = [subs.get(n, E.gen[n]) for n in E.names]
        return f.compose(*imgs)

    MQ = [apply(sQ, f) for w, l, f in M9]
    QM = [apply(sM, f) for w, l, f in Q9]
    N10Q = [apply(sQ, f) for l, f in qx[10]]
    N10M = [apply(sQ, f) for l, f in mine[10]]
    allp = [f for s, l, f in CQ] + [f for s, l, f in CM] + MQ + QM + N10Q + N10M
    used = [n for n in E.names if any(f.degrees()[E.ix[n]] > 0 for f in allp if not f.is_zero())]
    extra = [n for n in used if n not in CORE + TOP10]
    if extra:
        print('unexpected unknowns after sigma_Q (higher jets did not cancel):', ' '.join(extra))
        print('RESULT DISAGREE (point %s, P %d)' % (sys.argv[1], P))
        return
    tag = 'cmp2_%s' % sys.argv[1].replace(',', '_').replace('/', 'o').replace('-', 'm')
    sfile, ofile = os.path.join(HERE, 'runs', tag + '.sing'), os.path.join(HERE, 'runs', tag + '.sout')
    ring_vars = [v for v in TOP10 if v in used] + CORE
    L = ['option(redSB);', 'short = 0;', 'ring R = %d, (%s), dp;' % (P, ','.join(ring_vars)), 'int tt = timer;']
    lst = lambda fs: ','.join(sing_poly(f) for f in fs) if fs else '0'
    L.append('ideal CQ = %s;' % lst([f for s, l, f in CQ]))
    L.append('ideal CM = %s;' % lst([f for s, l, f in CM]))
    L.append('ideal MQ = %s;' % lst(MQ))
    L.append('ideal QM = %s;' % lst(QM))
    L.append('ideal N10Q = %s;' % lst(N10Q))
    L.append('ideal N10M = %s;' % lst(N10M))
    L.append('ideal SQ = std(CQ); print("STDQ " + string(size(SQ)) + " vdim " + string(vdim(SQ)) + " t " + string(timer - tt));')
    L.append('ideal SM = std(CM); print("STDM " + string(size(SM)) + " vdim " + string(vdim(SM)) + " t " + string(timer - tt));')
    L.append('print("SAMEGB " + string(size(reduce(SQ, SM)) == 0 && size(reduce(SM, SQ)) == 0));')
    L.append('print("M9inQ " + string(size(reduce(MQ, SQ)) == 0));')
    L.append('print("Q9inM " + string(size(reduce(QM, SM)) == 0));')
    L.append('ideal A = reduce(N10Q, SQ); ideal B = reduce(N10M, SQ); int i;')
    L.append('for (i = 1; i <= ncols(A); i++) { print("NQ " + string(A[i])); }')
    L.append('for (i = 1; i <= ncols(B); i++) { print("NM " + string(B[i])); }')
    L.append('print("END t " + string(timer - tt));')
    L.append('quit;')
    open(sfile, 'w').write('\n'.join(L) + '\n')
    t1 = time.time()
    with open(ofile, 'w') as fo:
        subprocess.run(['Singular', '-q', '--no-warn', sfile], stdout=fo, stderr=subprocess.STDOUT, timeout=1500)
    out = open(ofile).read()
    print('Singular %.1fs' % (time.time() - t1))
    NQ, NM, flags = [], [], {}
    for line in out.splitlines():
        if line.startswith('NQ '):
            NQ.append(parse_sing(line[3:], E))
        elif line.startswith('NM '):
            NM.append(parse_sing(line[3:], E))
        elif line.split() and line.split()[0] in ('STDQ', 'STDM', 'SAMEGB', 'M9inQ', 'Q9inM', 'END'):
            print('  ', line)
            flags[line.split()[0]] = line.split()[1]
        elif line.strip():
            print('  SINGULAR:', line[:200])
    a = [f for f in NQ if not f.is_zero()]
    b = [f for f in NM if not f.is_zero()]
    ra, rb, rab = rank_of(a, P), rank_of(b, P), rank_of(a + b, P)
    ok10 = (ra == rb == rab) and 'END' in flags
    print('stage 10 modulo I_9: rank NF(qexp) %d, rank NF(e50) %d, joint %d -> %s' % (ra, rb, rab, 'EQUAL' if ok10 else 'DIFFERENT'))
    ok = ok10 and flags.get('SAMEGB') == '1' and flags.get('M9inQ') == '1' and flags.get('Q9inM') == '1'
    print('RESULT %s (point %s, P %d) total %.1fs' % ('AGREE' if ok else 'DISAGREE', sys.argv[1], P, time.time() - t0))


if __name__ == '__main__':
    main()
