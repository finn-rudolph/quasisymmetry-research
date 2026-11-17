"""Sweep of rational parameter points for (AX)(i) with the parametric core (runs/i3_core_parsed.pkl):
for each point: stage <= 9 ideal mod p: dim, vdim (msolve GB + Singular on leading monomials); all stages: unit mod p
and in characteristic 0 (msolve, multi-modular).  Coefficients are reduced mod p before msolve (see the caveat).
usage (plain shell): python3 sweep_i.py N seed [p]      output lines: h g s | vdim9 | unit mod p | unit char 0"""
import sys, os, pickle, subprocess, time, re, random
from fractions import Fraction
from math import gcd
from functools import reduce
HERE = os.path.dirname(os.path.abspath(__file__)); RUNS = os.path.join(HERE, 'runs')
X = ['a2v', 'nr2', 'ni2', 'nr3', 'ni3']
N = int(sys.argv[1]); seed = int(sys.argv[2]); p = int(sys.argv[3]) if len(sys.argv) > 3 else 65521
names, conds = pickle.load(open(os.path.join(RUNS, 'i3_core_parsed.pkl'), 'rb'))
random.seed(seed)
def rnd():
    while True:
        v = Fraction(random.randint(-12, 12), random.randint(1, 4))
        if v != 0:
            return v
def spec_at(p0):
    out = []
    pw = [[p0[i] ** e for e in range(40)] for i in range(3)]
    for st, d in conds:
        sd = {}
        for xk, cd in d.items():
            v = sum(co * pw[0][pk[0]] * pw[1][pk[1]] * pw[2][pk[2]] for pk, co in cd.items())
            if v != 0:
                sd[xk] = v
        out.append((st, sd))
    return out
def fmt(sd, q):
    ts = []
    if q == 0:
        den = reduce(lambda a, b: a * b // gcd(a, b), [v.denominator for v in sd.values()], 1)
    for xk, v in sd.items():
        c = (v.numerator * pow(v.denominator, -1, q)) % q if q else int(v * den)
        if c == 0:
            continue
        mon = '*'.join('%s^%d' % (n, e) for n, e in zip(X, xk) if e)
        ts.append(('%+d' % c) + ('*' + mon if mon else ''))
    s = ''.join(ts)
    return s[1:] if s.startswith('+') else s
def msolve(polys, q, name, tmo=300):
    path = os.path.join(RUNS, name)
    open(path, 'w').write(','.join(X) + '\n%d\n' % q + ',\n'.join(polys) + '\n')
    if os.path.exists(path + '.out'):
        os.remove(path + '.out')
    subprocess.run(['taskset', '-c', '0-3', 'timeout', str(tmo), 'msolve', '-g', '2', '-t', '2', '-f', path, '-o', path + '.out'], capture_output=True)
    return open(path + '.out').read() if os.path.exists(path + '.out') else ''
def isunit(txt):
    return txt.replace(' ', '').replace('\n', '').endswith('[1]:')
t0 = time.time()
for it in range(N):
    p0 = [rnd(), rnd(), rnd()]
    h, g, s = p0
    guards = [g, s, h, 16 * h + g + 8 * s, 32 * h + g + 16 * s, 48 * h + g + 24 * s]
    if any(u == 0 for u in guards) or any(u.numerator % p == 0 for u in guards) or any(v.denominator % p == 0 for v in p0):
        continue
    spec = spec_at(p0)
    s9 = [fmt(sd, p) for st, sd in spec if st <= 9]
    txt = msolve(s9, p, 'sweep_tmp_%d.ms' % seed)
    body = txt.split('---')[-1].strip().rstrip(':').strip('[]')
    lms = []
    for gpoly in (body.split(',\n') if body else []):
        t = re.match(r'[+-]?\d*\*?([^+-]+)', gpoly.replace(' ', ''))
        lms.append(t.group(1).replace('^1', '') if t else '1')
    scr = 'ring r = %d, (%s), dp;\nideal L = %s;\nprint(string(dim(std(L))) + " " + string(vdim(std(L))));\nquit;\n' % (p, ','.join(X), ','.join(lms) if lms else '0')
    r = subprocess.run(['Singular', '-q'], input=scr, capture_output=True, text=True)
    dv = r.stdout.strip().split('\n')[-1]
    up = isunit(msolve([fmt(sd, p) for st, sd in spec], p, 'sweep_tmp_%d.ms' % seed))
    uq = isunit(msolve([fmt(sd, 0) for st, sd in spec], 0, 'sweep_tmp_%d.ms' % seed))
    print('%s %s %s | stage<=9 (dim vdim) %s | all stages mod %d: %s | char 0: %s | %.0fs' % (h, g, s, dv, p, 'UNIT' if up else 'NON-UNIT', 'UNIT' if uq else 'NON-UNIT', time.time() - t0), flush=True)
for f in ('sweep_tmp_%d.ms' % seed, 'sweep_tmp_%d.ms.out' % seed):
    try:
        os.remove(os.path.join(RUNS, f))
    except Exception:
        pass
