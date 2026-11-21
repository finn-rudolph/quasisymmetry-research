"""M64: U6 and the redundant raw rows from the syzygy  (B x grad F).grad(T/W^2) = B.grad(D/W^2)   (syz.py).

In M31's frame at the axis-type point: B(0) = e_y, (B x grad F)(0) = -2 e_z, W(0) = 2 g0. The degree-(w-5) part of
the syzygy contains the stage-w coefficients only through W0 (-2 d_z T_(w-4) - d_y D_(w-4)); everything else is a
combination of the rows of the stages < w with jet coefficients. So for each monomial x^i y^j z^k of degree w-5
(j + k even):
      R[i,j,k] := 2 (k+1) T[i,j,k+1] + (j+1) D[i,j+1,k]   lies in the ideal of the lower stages
(rows used as c-jet pivots count as 0).  Checked here on the un-normalised raw rows (exact, parameters symbolic):
 (1) U6:  D[1,1,0] = h0 D[0,0,1]   and   D[0,3,0] = -(8 h0 - g0)/12 D[0,0,1]   (hand derivation in result.md);
 (2) for w = 6..L: every R[i,j,k] is free of the unknowns first appearing at stage w (a_(w-3), ni_(w-3), nr_(w-3),
     s_(w-4)); listed: the number of relations, how many are non-trivial, the count  raw rows - relations.
 (3) w = 6, 7 (and 8, 9 with argument 'deep'): each R[i,j,k] reduces to 0 modulo the lower-stage raw rows (Singular std and
     reduce over Q at the rational parameter point (h0, g0, s0) = (3, 5, 7)): ideal membership at a point.
usage (repository root): swarm/sw run M64 swarm/M64/u6.py [L=10]
"""
import sys, os, time, re, subprocess, tempfile
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m64lib import QEngRaw, lshow
from flint import fmpq

L = int(sys.argv[1]) if len(sys.argv) > 1 else 10
t0 = time.time()
E = QEngRaw(L, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
print('export built (%.1fs)' % (time.time() - t0), flush=True)
g = E.gen
zero = E.zero


def row(w, lab):
    return E.rawrows[w].get(lab, zero)


# (1) U6
d1 = row(5, 'D[0,0,1]')
u61 = E.canon(row(6, 'D[1,1,0]') - g['h0'] * d1)
u62 = E.canon(row(7, 'D[0,3,0]') * 12 + (g['h0'] * 8 - g['g0']) * d1)
sys.stdout.flush()
print('(1) U6: D[1,1,0] - h0 D[0,0,1] == 0: %s;   12 D[0,3,0] + (8 h0 - g0) D[0,0,1] == 0: %s' % (u61.is_zero(), u62.is_zero()))

# (2) leading syzygy on the top unknowns
print('(2) relations R[i,j,k] = 2(k+1) T[i,j,k+1] + (j+1) D[i,j+1,k], degree w-5, j+k even')
rels = {}
for w in range(5, L + 1):
    n = w - 3
    top = [v for v in ('a%dv' % n, 'ni%d' % n, 'nr%d' % n, 's%dv' % (w - 4)) if v in E.ix]
    d = w - 5
    cnt = nz = 0
    okfree = True
    rels[w] = []
    for i in range(d, -1, -1):
        for j in range(d - i, -1, -1):
            k = d - i - j
            if (j + k) % 2:
                continue
            cnt += 1
            R = E.canon(row(w, 'T[%d,%d,%d]' % (i, j, k + 1)) * (2 * (k + 1)) + row(w, 'D[%d,%d,%d]' % (i, j + 1, k)) * (j + 1))
            if not R.is_zero():
                nz += 1
                rels[w].append(((i, j, k), R))
            for v in top:
                if R.degrees()[E.ix[v]] > 0:
                    okfree = False
                    print('   stage %d R[%d,%d,%d] contains %s' % (w, i, j, k, v))
    print('   stage %d: %d raw rows, %d relations (%d not identically zero), all free of %s: %s;  raw - relations = %d' % (
        w, len(E.rawrows[w]), cnt, nz, top, okfree, len(E.rawrows[w]) - cnt), flush=True)


# (3) ideal membership modulo lower stages by Singular
PT = {'h0': Fraction(3), 'g0': Fraction(5), 's0': Fraction(7)}


def sing_poly(f, names):
    """flint poly (with zg = 1/g0) at the rational parameter point PT -> Singular string over Q"""
    out = {}
    iz, ih, ig, is_ = E.ix['zg'], E.ix['h0'], E.ix['g0'], E.ix['s0']
    for mon, co in f.to_dict().items():
        c = Fraction(int(co.p), int(co.q)) * PT['h0'] ** int(mon[ih]) * PT['g0'] ** (int(mon[ig]) - int(mon[iz])) * PT['s0'] ** int(mon[is_])
        key = tuple((E.names[idx], int(e)) for idx, e in enumerate(mon) if e and idx not in (iz, ih, ig, is_))
        out[key] = out.get(key, 0) + c
    terms = []
    for key, c in out.items():
        if c:
            terms.append('(%d/%d)' % (c.numerator, c.denominator) + ''.join('*%s^%d' % ke for ke in key))
    return '+'.join(terms) if terms else '0'


def membership(w):
    lower = [f for ww in range(5, w) for lab, f in sorted(E.rawrows[ww].items())]
    used = set()
    for f in lower + [R for _, R in rels[w]]:
        for idx, dg in enumerate(f.degrees()):
            if dg and E.names[idx] not in ('h0', 'g0', 's0', 'zg'):
                used.add(E.names[idx])
    vs = sorted(used)
    lines = ['ring r = 0,(%s),dp;' % ','.join(vs), 'option(redSB);', 'ideal I = %s;' % ',\n'.join(sing_poly(f, vs) for f in lower),
             'ideal G = std(I);']
    for (i, j, k), R in rels[w]:
        lines.append('poly p = %s; print("R[%d,%d,%d] in lower-stage ideal: " + string(reduce(p, G) == 0)); kill p;' % (sing_poly(R, vs), i, j, k))
    lines.append('quit;')
    with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False, dir=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')) as fh:
        fh.write('\n'.join(lines) + '\n')
        path = fh.name
    try:
        out = subprocess.run(['Singular', '-q', path], capture_output=True, text=True, timeout=240).stdout
    except subprocess.TimeoutExpired:
        out = 'TIMEOUT'
    os.unlink(path)
    return out


deep = 'deep' in sys.argv
for w in ([6, 7, 8, 9] if deep else [6, 7]):
    if w > L:
        continue
    t1 = time.time()
    out = membership(w)
    print('(3) stage %d (%d non-trivial relations; Singular %.1fs):' % (w, len(rels[w]), time.time() - t1))
    for ln in out.strip().splitlines():
        print('      ' + ln[:200])
print('done %.1fs' % (time.time() - t0))
