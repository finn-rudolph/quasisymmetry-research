"""(ii-a) at a rational (h0, g0): structure of the non-symmetric solutions at stage 9 and 10 (msolve mod p, coefficients
reduced; Singular for dim / vdim from the leading monomials).  usage (plain shell): python3 iia_slice_struct.py <slice.pkl> [p]"""
import sys, os, pickle, subprocess, re, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slp import parse_poly
from flint import fmpq_mpoly_ctx, Ordering
d = pickle.load(open(sys.argv[1], 'rb'))
p = int(sys.argv[2]) if len(sys.argv) > 2 else 65521
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex); ix = {n: i for i, n in enumerate(names)}
polys = [(st, parse_poly(s, ctx, ix)) for st, s in d['polys']]
used = [n for i, n in enumerate(names) if any(f.degrees()[i] for st, f in polys)]
def fmt(f):
    ts = []
    for mon, co in f.to_dict().items():
        c = int(co.p) % p * pow(int(co.q) % p, -1, p) % p
        if c == 0:
            continue
        m = '*'.join('%s^%d' % (n, e) for n, e in zip(names, mon) if e)
        ts.append('%d%s' % (c, '*' + m if m else ''))
    return '+'.join(ts)
RUNS = os.path.dirname(os.path.abspath(sys.argv[1]))
def gbinfo(ps, extra, vars_, tag):
    path = os.path.join(RUNS, 'iia_struct_tmp.ms')
    open(path, 'w').write(','.join(vars_) + '\n%d\n' % p + ',\n'.join(ps + extra) + '\n')
    if os.path.exists(path + '.out'):
        os.remove(path + '.out')
    t0 = time.time()
    subprocess.run(['taskset', '-c', '0-3', 'timeout', '600', 'msolve', '-g', '2', '-t', '4', '-f', path, '-o', path + '.out'], capture_output=True)
    txt = open(path + '.out').read() if os.path.exists(path + '.out') else ''
    body = txt.split('---')[-1].strip().rstrip(':').strip('[]')
    gb = body.split(',\n') if body else []
    lms = []
    for gpoly in gb:
        t = re.match(r'[+-]?\d*\*?([^+-]+)', gpoly.replace(' ', ''))
        lms.append(t.group(1).replace('^1', '') if t and not t.group(1)[0].isdigit() else '1')
    scr = 'ring r = %d, (%s), dp;\nideal L = %s;\nL = std(L);\nprint(string(dim(L)) + " " + string(mult(L)));\nquit;\n' % (p, ','.join(vars_), ','.join(lms) if lms else '0')
    r = subprocess.run(['Singular', '-q'], input=scr, capture_output=True, text=True)
    print('%s: GB %d elements (%.1fs); (dim, degree) of the leading ideal: %s%s' % (tag, len(gb), time.time() - t0, r.stdout.strip().split('\n')[-1], '; basis: ' + body[:200].replace('\n', ' ') if len(gb) <= 6 else ''), flush=True)
for L in (9, 10):
    ps = [fmt(f) for st, f in polys if st <= L]
    gbinfo(ps, [], used, 'stage <= %d, all solutions' % L)
    for tgt in ('nr2', 's1v', 'nr3'):
        if tgt in used:
            gbinfo(ps, ['1-tt*%s' % tgt], ['tt'] + used, 'stage <= %d, %s != 0' % (L, tgt))
