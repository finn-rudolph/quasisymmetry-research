"""Referee of M65: an independent existence certificate for the real zeros of CORE10 subsystems stored by M65.

Independent of M65's code: own reading of CORE10 (rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz, sha256 checked),
own symbolic partial derivatives (integer exponent dictionaries), and a Krawczyk test in mpmath's interval arithmetic
(iv, outward rounding) in which the Jacobian over the box is the NATURAL INTERVAL EXTENSION of the exact partial
derivatives (no second-derivative majorant, no arb).  Box X = m +- r, r_i = 2^-RHO |m_i|, m = the stored rational
point rounded to a dyadic point (BITS bits).  K(X) = m - Y F(m) + (I - Y J(X)) (X - m) strictly inside X proves: exactly
one zero of the square system in X, and every matrix in J(X) is invertible.  Also prints the exact rational values
(fractions.Fraction, no floating point) of all 14 stage-10 rows at the stored point, relative to the absolute-value
majorant, and their signs.
usage: ref_iv_krawczyk.py JSON INDEX [RHO] [PREC]
"""
import sys, os, gzip, json, hashlib, time, math
from fractions import Fraction
from mpmath import mp, iv, mpf, matrix

ROOT = os.environ.get('REPO', os.getcwd())
CORE = os.path.join(ROOT, 'rounds', 'R8', 'cluster_out', 'M43_CORE10', 'coresym_L10.json.gz')
SHA = '6760dd27f98399b3f26b4f9214f85a58dd462213735fbdfc1db3661bd7461063'
VARS = ('s1v', 's2v', 'nr2', 'nr3', 'ni2', 'h0', 'g0', 's0')
LET = {'h': 5, 'g': 6, 's': 7}

path, index = sys.argv[1], int(sys.argv[2])
RHO = int(sys.argv[3]) if len(sys.argv) > 3 else 300
PREC = int(sys.argv[4]) if len(sys.argv) > 4 else 1600
t0 = time.time()
blob = open(CORE, 'rb').read()
assert hashlib.sha256(blob).hexdigest() == SHA
raw = json.loads(gzip.decompress(blob).decode())
idx = [raw['names'].index(v) for v in VARS]
polys = []
for P in raw['stage10']['polys']:
    d = {}
    for mon, c in P:
        assert sum(mon) == sum(mon[i] for i in idx)          # no other variable occurs
        c = Fraction(c)
        assert c.denominator == 1
        e = tuple(mon[i] for i in idx)
        d[e] = d.get(e, 0) + int(c)
    polys.append({e: c for e, c in d.items() if c})
print('CORE10 read (%d polynomials), sha256 ok, %.1fs' % (len(polys), time.time() - t0), flush=True)

z = json.load(open(path))[index]
rows, free = list(z['rows']), list(z['free'])
eqs = [0, 1, 2, 3, 4] + rows
unk = [0, 1, 2, 3, 4] + [LET[c] for c in free]
n = len(unk)
assert len(eqs) == n
full = [None] * 8
for k, i in enumerate(unk):
    full[i] = Fraction(z['w'][k])
for c, v in z['fixed'].items():
    full[LET[c]] = Fraction(v)
print('point %s[%d]: rows %s, free %s, fixed %s; (h, g, s) = (%.12f, %.12f, %.12f)' % (
    os.path.basename(path), index, rows, free, z['fixed'], float(full[5]), float(full[6]), float(full[7])), flush=True)


def deriv(p, j):
    out = {}
    for e, c in p.items():
        if e[j]:
            f = list(e); f[j] -= 1
            out[tuple(f)] = c * e[j]
    return out


# exact rational values of all rows at the stored point, relative to the absolute majorant
def exact_val(p, pt):
    """exact value and absolute majorant of p at the rational point pt, in integer arithmetic over a common
    denominator prod_i b_i^(d_i) (x_i = a_i / b_i, d_i = degree of p in x_i)"""
    md = [max(e[i] for e in p) for i in range(8)]
    tab = []
    for i in range(8):
        a, b = pt[i].numerator, pt[i].denominator
        pa, pb = [1], [1]
        for _ in range(md[i]):
            pa.append(pa[-1] * a); pb.append(pb[-1] * b)
        tab.append([pa[k] * pb[md[i] - k] for k in range(md[i] + 1)])
    val, ab = 0, 0
    for e, c in p.items():
        t = c
        for i in range(8):
            t *= tab[i][e[i]]
        val += t
        ab += abs(t)
    den = 1
    for i in range(8):
        den *= pt[i].denominator ** md[i]
    return Fraction(val, den), Fraction(ab, den)


def lg(fr):
    if fr == 0:
        return float('-inf')
    return (abs(fr.numerator).bit_length() - fr.denominator.bit_length()) * math.log10(2)


t1 = time.time()
rel = {}
for j in range(19):
    val, ab = exact_val(polys[j], full)
    rel[j] = (lg(val) - lg(ab), (val > 0) - (val < 0))
print('exact rational values at the stored point (log10 |f| / f_abs, sign), %.1fs:' % (time.time() - t1))
print('   stage 9  core[0..4]: ' + '  '.join('%d:%.0f' % (j, rel[j][0]) for j in range(5)))
print('   stage 10 core[5..18]: ' + '  '.join('%d:%.0f%s' % (j, rel[j][0], '+-0'[[1, -1, 0].index(rel[j][1])])
                                            for j in range(5, 19)), flush=True)

# Krawczyk in mpmath iv
mp.prec = PREC
iv.prec = PREC


def dyadic(fr, bits):
    """round a Fraction to a dyadic rational with about `bits` significant bits (exact Fraction)"""
    if fr == 0:
        return Fraction(0)
    ex = (abs(fr.numerator).bit_length() - fr.denominator.bit_length()) - bits
    sc = Fraction(2) ** (-ex)
    return Fraction(round(fr * sc)) / sc


BITS = PREC - 200
mq = [dyadic(x, BITS) for x in full]                       # exact dyadic point (fixed params stay exact if dyadic)
for c, v in z['fixed'].items():
    mq[LET[c]] = Fraction(v)


def ivq(fr):
    return iv.mpf(fr.numerator) / iv.mpf(fr.denominator)


m_iv = [ivq(x) for x in mq]
r = {i: abs(mq[i]) / Fraction(2) ** RHO for i in unk}
X = list(m_iv)
for i in unk:
    X[i] = iv.mpf([ivq(mq[i] - r[i]).a, ivq(mq[i] + r[i]).b])     # contains the exact box m +- r


def ev(p, pt):
    md = [max(e[i] for e in p) if p else 0 for i in range(8)]
    pw = []
    for i in range(8):
        t = [iv.mpf(1)]
        for _ in range(md[i]):
            t.append(t[-1] * pt[i])
        pw.append(t)
    s = iv.mpf(0)
    for e, c in p.items():
        t = iv.mpf(c)
        for i in range(8):
            if e[i]:
                t = t * pw[i][e[i]]
        s += t
    return s


t2 = time.time()
Fm = [ev(polys[j], m_iv) for j in eqs]
JX = [[ev(deriv(polys[j], i), X) for i in unk] for j in eqs]
Jm = [[ev(deriv(polys[j], i), m_iv) for i in unk] for j in eqs]
print('interval evaluations: %.1fs' % (time.time() - t2), flush=True)
A = matrix(n, n)
for a in range(n):
    for b in range(n):
        A[a, b] = Jm[a][b].mid
Y = mp.inverse(A)
Yiv = [[iv.mpf(Y[a, b]) for b in range(n)] for a in range(n)]
ok, margins = True, []
for a in range(n):
    i = unk[a]
    yf = iv.mpf(0)
    for k in range(n):
        yf += Yiv[a][k] * Fm[k]
    acc = m_iv[i] - yf
    for b in range(n):
        e = iv.mpf(1 if a == b else 0)
        for k in range(n):
            e -= Yiv[a][k] * JX[k][b]
        acc += e * (X[unk[b]] - m_iv[unk[b]])
    lo, hi = X[i].a, X[i].b
    inside = (acc.a > lo) and (acc.b < hi)
    ok &= bool(inside)
    dev = max(abs(mp.mpf(acc.b) - mp.mpf(m_iv[i].a)), abs(mp.mpf(m_iv[i].b) - mp.mpf(acc.a)))
    margins.append(float(dev / mp.mpf(ivq(r[i]).a)))
print('Krawczyk (mpmath iv, %d bits, box 2^-%d relative): %s; max |K - m| / r = %.2e; total %.1fs'
      % (PREC, RHO, 'PASS' if ok else 'FAIL', max(margins), time.time() - t0))
print('g v = %.6f, g s = %.6f' % (float(full[6] * (full[6] - 4 * full[5] + 4 * full[7])), float(full[6] * full[7])))
