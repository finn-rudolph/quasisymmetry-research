"""core of (AX)(i) at a rational point with msolve (coefficients reduced mod p!): GB of the stage <= 9 ideal mod p ->
vdim (Singular on the leading monomials); full system mod p and in characteristic 0: unit or not.
usage (plain shell, not under sw run): python3 core_ms.py h0 g0 s0 [p]"""
import sys, os, pickle, subprocess, time, re
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); RUNS = os.path.join(HERE, 'runs')
X = ['a2v', 'nr2', 'ni2', 'nr3', 'ni3']
tag = '_'.join(sys.argv[1:4]).replace('/', 'o')
p = int(sys.argv[4]) if len(sys.argv) > 4 else 65521
spec = pickle.load(open(os.path.join(RUNS, 'i3_core_at_%s.pkl' % tag), 'rb'))
def fmt(sd, q):
    from math import gcd
    from functools import reduce
    ts = []
    if q == 0:
        den = reduce(lambda a, b: a * b // gcd(a, b), [v.denominator for v in sd.values() if v != 0], 1)
    for xk, v in sd.items():
        if v == 0:
            continue
        c = (v.numerator * pow(v.denominator, -1, q)) % q if q else int(v * den)
        if c == 0:
            continue
        mon = '*'.join('%s^%d' % (n, e) for n, e in zip(X, xk) if e)
        ts.append(('%+d' % c) + ('*' + mon if mon else ''))
    s = ''.join(ts)
    return s[1:] if s.startswith('+') else s
def msolve(polys, q, name, tmo=600, threads=4):
    path = os.path.join(RUNS, name)
    open(path, 'w').write(','.join(X) + '\n%d\n' % q + ',\n'.join(polys) + '\n')
    if os.path.exists(path + '.out'):
        os.remove(path + '.out')
    t0 = time.time()
    subprocess.run(['taskset', '-c', '0-5', 'timeout', str(tmo), 'msolve', '-g', '2', '-t', str(threads), '-f', path, '-o', path + '.out'], capture_output=True)
    txt = open(path + '.out').read() if os.path.exists(path + '.out') else ''
    return txt, time.time() - t0
s9 = [fmt(sd, p) for st, sd in spec if st <= 9]
s10 = [fmt(sd, p) for st, sd in spec if st == 10]
txt, dt = msolve(s9, p, 'core_s9_%s_p.ms' % tag)
body = txt.split('---')[-1].strip().rstrip(':').strip('[]')
gb = [g.strip() for g in body.split(',\n')] if body else []
lms = []
for gpoly in gb:
    t = re.match(r'[+-]?\d*\*?([^+-]+)', gpoly.replace(' ', ''))
    lms.append(t.group(1) if t else '1')
scr = 'ring r = %d, (%s), dp;\nideal L = %s;\nprint("vdim " + string(vdim(std(L))) + " dim " + string(dim(std(L))));\nquit;\n' % (p, ','.join(X), ','.join(l.replace('^1', '') for l in lms))
r = subprocess.run(['Singular', '-q'], input=scr, capture_output=True, text=True)
print('stage <= 9 mod %d: GB with %d elements (%.1fs); leading-monomial ideal: %s' % (p, len(gb), dt, r.stdout.strip().split('\n')[-1]), flush=True)
txt, dt = msolve(s9 + s10, p, 'core_all_%s_p.ms' % tag)
print('all stages mod %d: %s (%.1fs)' % (p, 'UNIT [1]' if txt.replace(' ', '').replace('\n', '').endswith('[1]:') else 'non-unit', dt), flush=True)
txt, dt = msolve([fmt(sd, 0) for st, sd in spec], 0, 'core_all_%s_q.ms' % tag, tmo=1200)
print('all stages char 0 (msolve, multi-modular): %s (%.1fs)' % ('UNIT [1]' if txt.replace(' ', '').replace('\n', '').endswith('[1]:') else 'non-unit / no answer', dt), flush=True)
