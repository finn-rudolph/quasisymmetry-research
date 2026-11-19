"""M40 t17: the linearised odd system at a REAL invariant stage-9 jet in exact rational arithmetic.
The odd rows of the mod-p model are lifted to Q (CRT over a few 26-bit primes + check prime: the coefficients are small
rationals) and evaluated with Fractions at the rational point given by the midpoint of msolve's isolating box and the
substitution map; singular values with mpmath at 50 digits.  Decides between float64 and mod p on rank C, rank M.
usage: t17_exact_point.py TAG index [index ...]   (indices in the order of increasing size, as in t13_real.py)"""
import sys, os, json
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mpm
from m40_engine import Model
from m40_crt import primes_below, rat_rec
RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
tag = sys.argv[1]
d = json.load(open(os.path.join(RUNS, tag + '.json')))
h, g, s = Fraction(d['h']), Fraction(d['g']), Fraction(d['s'])
names = d['names']; ev = d['ev']
ps = primes_below(2 ** 26, 5)
data = []
for p in ps:
    M = Model(p, 9, verbose=False)
    B = M.build(h, g, s, verbose=False)
    rows = {}
    for st, mon, row in B['odd']:
        for n, f in row.items():
            rows[(st, mon, n)] = {tuple(int(x) for x in m): int(c) for m, c in f.to_dict().items()}
    evens = {(st, mon): {tuple(int(x) for x in m): int(c) for m, c in f.to_dict().items()} for st, mon, f in B['inv']}
    data.append((rows, evens))
onames = M.onames_all
N = 1
for p in ps[:-1]:
    N *= p


def lift(dicts):
    out = {}
    for mon in dicts[0]:
        x, m = 0, 1
        for p, dd in zip(ps[:-1], dicts[:-1]):
            t = ((dd[mon] - x) * pow(m, -1, p)) % p
            x += m * t; m *= p
        fr = rat_rec(x, N)
        assert fr is not None and (fr.numerator * pow(fr.denominator, -1, ps[-1]) - dicts[-1][mon]) % ps[-1] == 0
        out[mon] = fr
    return out


oddQ = {k: lift([dd[0][k] for dd in data]) for k in data[0][0]}
evenQ = {k: lift([dd[1][k] for dd in data]) for k in data[0][1]}
labels = sorted({(st, mon) for st, mon, n in oddQ})
print('odd rows over Q: %d entries, %d terms; even conditions: %d' % (len(oddQ), sum(len(v) for v in oddQ.values()), len(evenQ)), flush=True)
idx = [names.index(n) for n in ev]
esub = [{tuple(int(x) for x in k.split(',')): Fraction(c) for k, c in f.items()} for f in d['esub']]
sols = sorted(d['real'], key=lambda sol: max(abs(float(Fraction(a) + Fraction(b)) / 2) for a, b in sol))


def evalQ(f, point, pw):
    tot = Fraction(0)
    for mon, c in f.items():
        t = c
        for i, e in enumerate(mon):
            if e:
                key = (i, e)
                if key not in pw:
                    pw[key] = point[i] ** e
                t *= pw[key]
        tot += t
    return tot


mpm.mp.dps = 50
for k in [int(a) for a in sys.argv[2:]]:
    sol = sols[k]
    point = [Fraction(0)] * len(names)
    for n, (a, b) in zip(ev, sol):
        point[names.index(n)] = (Fraction(a) + Fraction(b)) / 2
    pw = {}
    ess = list(point)
    for n, f in zip(d['elim'], esub):
        point[names.index(n)] = evalQ(f, ess, pw)
    pw = {}
    resid = max(abs(evalQ(f, point, pw)) for f in evenQ.values())
    scale = max(abs(x) for x in point)
    Mq = mpm.zeros(len(labels), len(onames))
    for (st, mon, n), f in oddQ.items():
        v = evalQ(f, point, pw)
        Mq[labels.index((st, mon)), onames.index(n)] = mpm.mpf(v.numerator) / mpm.mpf(v.denominator)
    # equilibrate rows and columns by powers of two (rank is invariant)
    for _ in range(6):
        for i in range(Mq.rows):
            m = max(abs(Mq[i, j]) for j in range(Mq.cols))
            if m:
                f2 = mpm.mpf(2) ** (-mpm.floor(mpm.log(m, 2)))
                for j in range(Mq.cols):
                    Mq[i, j] *= f2
        for j in range(Mq.cols):
            m = max(abs(Mq[i, j]) for i in range(Mq.rows))
            if m:
                f2 = mpm.mpf(2) ** (-mpm.floor(mpm.log(m, 2)))
                for i in range(Mq.rows):
                    Mq[i, j] *= f2
    no = len(onames) - 2
    svC = sorted([abs(x) for x in mpm.svd_r(Mq[:, :no], compute_uv=False)], reverse=True)
    svM = sorted([abs(x) for x in mpm.svd_r(Mq, compute_uv=False)], reverse=True)
    print('real point %d (max |coordinate| %.1e): max |even condition| %.1e; singular values of C, last 4: %s; of M, last 3: %s'
          % (k, float(scale), float(resid), ' '.join(mpm.nstr(x, 3) for x in svC[-4:]), ' '.join(mpm.nstr(x, 3) for x in svM[-3:])), flush=True)
