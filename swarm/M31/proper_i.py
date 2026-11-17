"""Properness test for the parametric core of (AX)(i) (runs/i3_L10_elimA.txt: 20 conditions in x = (a2, nr2, ni2, nr3, ni3)
over Q[h0, g0, s0]).  For a weight vector w on x: generic top degrees d_i, top forms T_i(x; p0) at a rational point p0,
and (Singular) the dimension of the homogeneous ideal (T_i): dimension 0 means: no point at infinity over p0 in the
weighted projective closure.   usage: proper_i.py h0 g0 s0 [w_a2,w_nr2,w_ni2,w_nr3,w_ni3 ...]"""
import sys, os, re, time, subprocess, pickle, itertools
from fractions import Fraction
from flint import fmpq_mpoly_ctx, fmpq, Ordering
HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, 'runs')
src = os.path.join(RUNS, 'i3_L10_elimA.txt')
X = ['a2v', 'nr2', 'ni2', 'nr3', 'ni3']
PAR = ['h0', 'g0', 's0']
p0 = [Fraction(v) for v in sys.argv[1:4]]
cache = os.path.join(RUNS, 'i3_core_parsed.pkl')
t0 = time.time()
if os.path.exists(cache):
    names, conds = pickle.load(open(cache, 'rb'))
else:
    names = None; conds = []
    for line in open(src):
        if line.startswith('NAMES '):
            names = line[6:].strip().split(',')
            ix = {n: i for i, n in enumerate(names)}
        elif line.startswith('COND '):
            _, st, ps = line.split(' ', 2)
            d = {}
            for t in re.findall(r'[+-]?[^+-]+', ps.replace(' ', '').strip()):
                sg = 1
                if t[0] in '+-':
                    sg = -1 if t[0] == '-' else 1; t = t[1:]
                co = Fraction(sg); mon = {}
                for fac in t.split('*'):
                    if fac[0].isdigit():
                        co *= Fraction(fac)
                    elif '^' in fac:
                        v, e = fac.split('^'); mon[v] = mon.get(v, 0) + int(e)
                    else:
                        mon[fac] = mon.get(fac, 0) + 1
                xk = tuple(mon.get(v, 0) for v in X); pk = tuple(mon.get(v, 0) for v in PAR)
                d.setdefault(xk, {})[pk] = d.setdefault(xk, {}).get(pk, 0) + co
            conds.append((int(st), d))
    pickle.dump((names, conds), open(cache, 'wb'))
print('parsed %d core conditions (%.1fs); x-supports: %s' % (len(conds), time.time() - t0, [len(d) for st, d in conds]), flush=True)
# specialise
spec = []
for st, d in conds:
    sd = {}
    for xk, cd in d.items():
        v = sum(co * p0[0] ** pk[0] * p0[1] ** pk[1] * p0[2] ** pk[2] for pk, co in cd.items())
        sd[xk] = v                      # may be 0: kept, the generic support matters for the degrees
    spec.append((st, sd))
pickle.dump(spec, open(os.path.join(RUNS, 'i3_core_at_%s.pkl' % '_'.join(sys.argv[1:4]).replace('/', 'o')), 'wb'))
def fmt(sd, keys):
    ts = []
    for xk in keys:
        v = sd[xk]
        if v == 0:
            continue
        mon = '*'.join('%s^%d' % (n, e) for n, e in zip(X, xk) if e)
        ts.append('(%s)%s' % (v, '*' + mon if mon else ''))
    return '+'.join(ts) if ts else '0'
def test(w):
    tops = []
    info = []
    for st, sd in spec:
        dmax = max(sum(a * b for a, b in zip(w, xk)) for xk in sd)
        keys = [xk for xk in sd if sum(a * b for a, b in zip(w, xk)) == dmax]
        nz = sum(1 for xk in keys if sd[xk] != 0)
        info.append((dmax, len(keys), nz))
        tops.append(fmt(sd, keys))
    scr = 'ring r = 0, (%s), wp(%s);\nideal I = %s;\nideal G = std(I);\nprint("DIM " + string(dim(G)) + " VDIM " + string(vdim(G)));\nquit;\n' % (','.join(X), ','.join(str(v) for v in w), ',\n'.join(tops))
    r = subprocess.run(['taskset', '-c', '0-5', 'timeout', '300', 'Singular', '-q'], input=scr, capture_output=True, text=True)
    return r.stdout.strip().split('\n')[-1], info
ws = [tuple(int(v) for v in a.split(',')) for a in sys.argv[4:]] or [(1, 1, 1, 1, 1), (2, 2, 2, 3, 3)]
for w in ws:
    res, info = test(w)
    print('weights %s: %s; (top degree, top terms generic, non-zero at p0): %s' % (w, res, info), flush=True)
