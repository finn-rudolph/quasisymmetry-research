"""M50 step 2: compare e50's raw conditions with qexp's at a rational parameter point, mod a large prime, in Singular.

qexp side: the symbolic export swarm/M31/runs/i3_L10.json (QEng(10, 'sym', 'sym', 'sym'), 55 rows), specialised at p.
e50 side: e50.Exporter at p + own c-jet elimination.
Test, for w = 5..10, with S = std(qexp rows of stage < w) in Singular (char P, dp):
    span_Fp NF_S(qexp rows of stage w) == span_Fp NF_S(e50 rows of stage w).
By induction this gives I_w(qexp) = I_w(e50) for every w <= 10; at w = 10 (where I_10 = [1] at generic p) it is the
finer statement that the stage-10 rows agree modulo I_9.  Ranks are computed in Python (flint nmod_mat) from Singular's
normal forms.  Also: std(I_w) of both sides compared directly for w <= 8 (redSB, identical lists).

usage: cmp_point.py h0,g0,s0 [P]
"""
import sys, os, json, time, re, subprocess
from fractions import Fraction
import flint
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e50 import Exporter, eliminate_cjets

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
QFILE = os.path.join(ROOT, 'swarm', 'M31', 'runs', 'i3_L10.json')
SCR = os.environ.get('M50_SCR', os.path.join(HERE, 'runs'))


def qexp_rows_at(E, path, pt):
    d = json.load(open(path))
    names = d['names']
    vals = {'h0': pt[0], 'g0': pt[1], 's0': pt[2]}
    P = E.p
    rows = {}
    for st, lab, poly in d['conds']:
        acc = {}
        for ek, cs in poly.items():
            ex = [int(e) for e in ek.split(',')]
            c = Fraction(cs)
            for i, n in enumerate(names):
                if n in vals and ex[i]:
                    c *= vals[n] ** ex[i]
            mon = [0] * len(E.names)
            for i, n in enumerate(names):
                if n not in vals and ex[i]:
                    mon[E.ix[n]] = ex[i]
            mon = tuple(mon)
            cc = c.numerator % P * pow(c.denominator % P, -1, P) % P
            acc[mon] = (acc.get(mon, 0) + cc) % P
        f = E.ctx.from_dict({m: c for m, c in acc.items() if c})
        rows.setdefault(st, []).append((lab, f))
    return rows


def sing_poly(f):
    s = str(f).replace(' ', '')
    return s if s else '0'


TERM = re.compile(r'([+-]?)([^+-]+)')


def parse_sing(s, E):
    """Singular short=0 output over Z/P -> nmod_mpoly in E.ctx"""
    s = s.strip().replace(' ', '')
    if s == '0':
        return E.zero
    acc = {}
    for sign, body in TERM.findall(s):
        c = 1
        mon = [0] * len(E.names)
        for fac in body.split('*'):
            if fac[0].isdigit():
                c *= int(fac)
            else:
                if '^' in fac:
                    v, e = fac.split('^'); e = int(e)
                else:
                    v, e = fac, 1
                mon[E.ix[v]] += e
        if sign == '-':
            c = -c
        mon = tuple(mon)
        acc[mon] = (acc.get(mon, 0) + c) % E.p
    return E.ctx.from_dict({m: c for m, c in acc.items() if c})


def rank_of(polys, P):
    mons = {}
    for f in polys:
        for m in f.monoms():
            mons.setdefault(m, len(mons))
    if not mons or not polys:
        return 0
    M = flint.nmod_mat(len(polys), len(mons), P)
    for i, f in enumerate(polys):
        for m, c in zip(f.monoms(), f.coeffs()):
            M[i, mons[m]] = int(c)
    return M.rank()


def main():
    pt = [Fraction(x) for x in sys.argv[1].split(',')]
    P = int(sys.argv[2]) if len(sys.argv) > 2 else 2147483629
    t0 = time.time()
    E = Exporter(10, point=pt, p=P, verbose=False)
    raw = E.raw()
    lc = E.linecheck(7)
    mine, log = eliminate_cjets(E, raw, verbose=False)
    qx = qexp_rows_at(E, QFILE, pt)
    print('point', sys.argv[1], 'P', P, 'linecheck all True:', all(lc.values()), 'e50 %.1fs' % (time.time() - t0))
    print('rows per stage  e50:', {w: len(mine[w]) for w in mine}, ' qexp:', {w: len(qx[w]) for w in qx})
    used = sorted({n for w in mine for lab, f in mine[w] for n in E.names if f.degrees()[E.ix[n]] > 0}
                  | {n for w in qx for lab, f in qx[w] for n in E.names if f.degrees()[E.ix[n]] > 0},
                  key=lambda n: E.ix[n])
    print('variables used:', ' '.join(used))
    # Singular script
    tag = 'cmp_%s' % sys.argv[1].replace(',', '_').replace('/', 'o').replace('-', 'm')
    os.makedirs(SCR, exist_ok=True)
    sfile = os.path.join(SCR, tag + '.sing')
    ofile = os.path.join(SCR, tag + '.sout')
    L = ['option(redSB);', 'short = 0;', 'ring R = %d, (%s), dp;' % (P, ','.join(used))]
    for w in range(5, 11):
        L.append('ideal Q%d = %s;' % (w, ','.join(sing_poly(f) for lab, f in qx[w])))
        L.append('ideal M%d = %s;' % (w, ','.join(sing_poly(f) for lab, f in mine[w])))
    L.append('ideal Qacc = 0; ideal Macc = 0; ideal S = 0; ideal SM = 0; int i; int w; int tt;')
    for w in range(5, 11):
        L.append('tt = timer;')
        L.append('ideal NQ = reduce(Q%d, S); ideal NM = reduce(M%d, S);' % (w, w))
        L.append('print("STAGE %d " + string(size(S)) + " " + string(timer - tt));' % w)
        L.append('for (i = 1; i <= ncols(NQ); i++) { print("NQ " + string(NQ[i])); }')
        L.append('for (i = 1; i <= ncols(NM); i++) { print("NM " + string(NM[i])); }')
        L.append('Qacc = Qacc + Q%d; Macc = Macc + M%d;' % (w, w))
        if w <= 9:
            # direct comparison of reduced Groebner bases of I_w (both sides)
            L.append('tt = timer; S = std(Qacc); SM = std(Macc);')
            L.append('print("GBEQ %d " + string(size(S)) + " " + string(size(SM)) + " " + string(size(reduce(S, SM)) == 0 '
                     '&& size(reduce(SM, S)) == 0) + " dim " + string(dim(S)) + " " + string(dim(SM)) + " t " + string(timer - tt));' % w)
    L.append('quit;')
    open(sfile, 'w').write('\n'.join(L) + '\n')
    t1 = time.time()
    out = subprocess.run(['Singular', '-q', '--no-warn', sfile], capture_output=True, text=True, timeout=3000).stdout
    open(ofile, 'w').write(out)
    print('Singular %.1fs' % (time.time() - t1))
    stage = None
    NQ, NM = {}, {}
    ok_all = True
    for line in out.splitlines():
        if line.startswith('STAGE'):
            stage = int(line.split()[1])
            NQ[stage], NM[stage] = [], []
            print('  ', line)
        elif line.startswith('NQ '):
            NQ[stage].append(parse_sing(line[3:], E))
        elif line.startswith('NM '):
            NM[stage].append(parse_sing(line[3:], E))
        elif line.startswith('GBEQ'):
            print('  ', line)
            ok_all &= ' 1 dim' in line
        elif line.strip():
            print('  SINGULAR:', line[:200])
    for w in range(5, 11):
        a = [f for f in NQ.get(w, []) if not f.is_zero()]
        b = [f for f in NM.get(w, []) if not f.is_zero()]
        ra, rb, rab = rank_of(a, P), rank_of(b, P), rank_of(a + b, P)
        ok = (ra == rb == rab)
        ok_all &= ok and w in NQ
        print('stage %d: rank NF(qexp) %d, rank NF(e50) %d, rank joint %d  -> %s' % (w, ra, rb, rab, 'EQUAL' if ok else 'DIFFERENT'))
    print('RESULT', 'AGREE' if ok_all else 'DISAGREE', 'total %.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
