"""core of (AX)(i) with ONE symbolic parameter (the others rational): msolve mod p, elimination of the 5 unknowns.
usage (plain shell): python3 core_line.py h0 g0 s0 [p] [timeout] [maxGB]   exactly one of h0, g0, s0 is the word 'sym'
The conditions are multiplied by nothing; guards (pivots of the linear elimination) are g0, s0, h0, 16h0+g0+8s0,
32h0+g0+16s0, 48h0+g0+24s0: their zeros on the line must be treated separately."""
import sys, os, pickle, subprocess, time, re
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); RUNS = os.path.join(HERE, 'runs')
X = ['a2v', 'nr2', 'ni2', 'nr3', 'ni3']
PAR = ['h0', 'g0', 's0']
vals = sys.argv[1:4]
p = int(sys.argv[4]) if len(sys.argv) > 4 else 65521
tmo = int(sys.argv[5]) if len(sys.argv) > 5 else 900
maxgb = float(sys.argv[6]) if len(sys.argv) > 6 else 2.8
isym = vals.index('sym')
names, conds = pickle.load(open(os.path.join(RUNS, 'i3_core_parsed.pkl'), 'rb'))
num = [None if v == 'sym' else Fraction(v) for v in vals]
def modp(fr):
    return fr.numerator * pow(fr.denominator, -1, p) % p
polys = []
t0 = time.time()
for st, d in conds:
    acc = {}
    for xk, cd in d.items():
        for pk, co in cd.items():
            c = modp(co)
            for i in range(3):
                if i != isym and pk[i]:
                    c = c * pow(modp(num[i]), pk[i], p) % p
            key = xk + (pk[isym],)
            acc[key] = (acc.get(key, 0) + c) % p
    ts = []
    for key, c in acc.items():
        if c == 0:
            continue
        mon = '*'.join('%s^%d' % (n, e) for n, e in zip(X + ['tau'], key) if e)
        ts.append('%d%s' % (c, '*' + mon if mon else ''))
    polys.append((st, '+'.join(ts), len(ts)))
SUB = os.environ.get('M31_LINE_SUBSET', '')
if SUB:
    keep = [int(v) for v in SUB.split(',')]
    polys = [polys[i] for i in keep]
print('line %s: %d polys, terms %s (%.1fs)' % (vals, len(polys), [n for st, s, n in polys], time.time() - t0), flush=True)
tag = '_'.join(vals).replace('/', 'o')
path = os.path.join(RUNS, 'core_line_%s_p%d%s.ms' % (tag, p, ('_sub' + SUB.replace(',', '-')) if SUB else ''))
MODE = os.environ.get('M31_LINE_MODE', 'rab')
if MODE == 'rab':
    # Rabinowitsch guard: tt * (product of the six guards on the line) = 1
    def lin(c):          # value of a linear form c = (ch, cg, cs, c0) on the line as a string in tau
        const = sum(c[i] * num[i] for i in range(3) if i != isym) + c[3]
        return '(%d+%d*tau)' % (modp(Fraction(const)), modp(Fraction(c[isym])))
    forms = [(0, 1, 0, 0), (0, 0, 1, 0), (1, 0, 0, 0), (16, 1, 8, 0), (32, 1, 16, 0), (48, 1, 24, 0)]
    # msolve accepts no parentheses: expand the guard product with python-flint (coefficients reduced, coefficient first)
    from flint import nmod_mpoly_ctx, Ordering
    ctxg = nmod_mpoly_ctx.get(['tt', 'tau'], p, Ordering.degrevlex)
    tt_, tau_ = ctxg.gens()
    G = tt_ ** 0
    for c in forms:
        const = sum(c[i] * num[i] for i in range(3) if i != isym) + c[3]
        G = G * (modp(Fraction(const)) + modp(Fraction(c[isym])) * tau_)
    rab = str(1 - tt_ * G).replace(' ', '')
    varl = ['tt'] + X + ['tau']
    body = ',\n'.join(s for st, s, n in polys) + ',\n' + rab
    msopts = ['-g', '2']
else:
    varl = X + ['tau']
    body = ',\n'.join(s for st, s, n in polys)
    msopts = ['-g', '2', '-e', '5']
open(path, 'w').write(','.join(varl) + '\n%d\n' % p + body + '\n')
if os.path.exists(path + '.out'):
    os.remove(path + '.out')
t0 = time.time()
pr = subprocess.Popen(['taskset', '-c', '0-5', 'timeout', '-k', '10', str(tmo), 'msolve'] + msopts + ['-t', '6', '-f', path, '-o', path + '.out'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
peak = 0
while pr.poll() is None:
    time.sleep(2)
    try:
        kids = subprocess.run(['pgrep', '-P', str(pr.pid)], capture_output=True, text=True).stdout.split()
        for k in kids + [str(pr.pid)]:
            try:
                rss = int(open('/proc/%s/statm' % k).read().split()[1]) * 4096
                peak = max(peak, rss)
            except Exception:
                pass
        if peak > maxgb * 2**30:
            subprocess.run(['pkill', '-P', str(pr.pid)]); pr.kill()
            print('killed at %.1f GB' % (peak / 2**30)); break
    except Exception:
        pass
dt = time.time() - t0
txt = open(path + '.out').read() if os.path.exists(path + '.out') else ''
body = txt.split('---')[-1].strip()
print('msolve %s' % ' '.join(msopts) + ' mod %d: %.1fs, peak %.2f GB; output %d chars; basis: %s' % (p, dt, peak / 2**30, len(txt), body[:400].replace('\n', ' ')), flush=True)
