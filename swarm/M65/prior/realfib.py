"""M65 prior-art first test: real points of the stage-9 fibre of (AX)(i) and the signs of the stage-10 rows there.

CORE10 (rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz, sha256 pinned): 19 polynomials over Z in the five free
low unknowns x = (s1v, s2v, nr2, nr3, ni2) with (h0, g0, s0) symbolic; 0..4 = stage-9 core, 5..18 = stage-10 rows.
M63: core[8] = const * F1 = [x z^5] Phi_6, core[5] = const * F2 = [x y z^4] Phi_6 on the fibre; core[6], core[9]
together with them span F1..F4; core[17] is a version of the fifth functional (M63 REVIEW verdict 9).

At a rational parameter point P:
  1. specialise the stage-9 core, write it with qslib.msolve.write_input (char 0, linted), run msolve -p PREC:
     certified isolating boxes of every REAL point of the fibre (msolve's real root isolation over Q);
  2. for every stage-10 row f and every real box: exact value f(m) at the box midpoint m (fmpq), and the bound
     E = sum_i r_i * |d_i f|_abs(|m| + r) (mean value theorem with absolute-coefficient majorants of the partial
     derivatives on the box); sign certified iff |f(m)| > E, else '0' (undecided; rows lying in I_9 vanish there);
  3. print per row: counts of +, -, undecided over the real points, and log10 of |f(m)| / f_abs(|m|) (relative size).
Usage: realfib.py PREC h,g,s [h,g,s ...]      (rationals like 3/5; output to stdout; JSON of signs to --json FILE)
"""
import sys, os, json, gzip, hashlib, subprocess, time, re, math
from fractions import Fraction
from flint import fmpq_mpoly_ctx, fmpq

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, ROOT)
from qslib.msolve import write_input  # noqa: E402

CORE = os.path.join(ROOT, 'rounds', 'R8', 'cluster_out', 'M43_CORE10', 'coresym_L10.json.gz')
CORE_SHA256 = '6760dd27f98399b3f26b4f9214f85a58dd462213735fbdfc1db3661bd7461063'
X = ('s1v', 's2v', 'nr2', 'nr3', 'ni2')
PARS = ('h0', 'g0', 's0')
WORK = os.environ.get('M65_WORK', '/tmp')
CTX = fmpq_mpoly_ctx.get(X, 'degrevlex')


def load_core():
    h = hashlib.sha256(open(CORE, 'rb').read()).hexdigest()
    assert h == CORE_SHA256, h
    raw = json.load(gzip.open(CORE, 'rt'))
    names = raw['names']
    ix = [names.index(n) for n in X]
    ip = [names.index(n) for n in PARS]
    other = [i for i in range(len(names)) if i not in ix + ip]
    out = []
    for P in raw['stage10']['polys']:
        q = {}
        for mon, c in P:
            assert all(mon[i] == 0 for i in other)
            c = Fraction(c)
            assert c.denominator == 1
            q.setdefault(tuple(mon[i] for i in ix), {})[tuple(mon[i] for i in ip)] = int(c)
        out.append(q)
    return out


def specialise(q, par):
    d = {}
    for e, cp in q.items():
        v = Fraction(0)
        for a, c in cp.items():
            v += c * par[0] ** a[0] * par[1] ** a[1] * par[2] ** a[2]
        if v:
            d[e] = v
    return d


def to_mpoly(d):
    return CTX.from_dict({e: fmpq(v.numerator, v.denominator) for e, v in d.items()})


def absify(p):
    return CTX.from_dict({tuple(e): abs(c) for e, c in zip(p.monoms(), p.coeffs())})


def parse_boxes(text):
    t = text.strip()
    if t.startswith('[-1]'):
        return []
    if t.startswith('[1,'):
        raise RuntimeError('positive-dimensional fibre: ' + t[:80])
    t = t.rstrip(':').strip()
    t = re.sub(r'(-?\d+) / 2\^(\d+)', r'F(\1,2**\2)', t)
    obj = eval(t, {'F': Fraction, '__builtins__': {}})
    # [0, [1, [box, box, ...]]]
    assert obj[0] == 0, obj[:1]
    inner = obj[1]
    assert inner[0] == 1 or inner[0] == 0, inner[0]
    boxes = inner[1] if len(inner) > 1 else []
    return [[(Fraction(lo), Fraction(hi)) for lo, hi in box] for box in boxes]


def run_point(core, par, prec, threads=4, timeout=1800):
    tag = '%s_%s_%s' % tuple(str(p).replace('/', 'o').replace('-', 'm') for p in par)
    s9 = [specialise(core[i], par) for i in range(5)]
    fin = os.path.join(WORK, 'm65_fib_%s.ms' % tag)
    fout = fin + '.out'
    wi = write_input(fin, s9, 0, variables=X)
    t0 = time.time()
    env = dict(os.environ, OMP_NUM_THREADS=str(threads))
    r = subprocess.run(['msolve', '-t', str(threads), '-p', str(prec), '-f', fin, '-o', fout],
                       env=env, timeout=timeout, capture_output=True, text=True)
    dt = time.time() - t0
    if r.returncode != 0 or not os.path.exists(fout):
        raise RuntimeError('msolve rc %s: %s' % (r.returncode, r.stderr[-300:]))
    boxes = parse_boxes(open(fout).read())
    return wi, boxes, dt


def sign_rows(core, par, boxes, rows):
    res = {}
    for j in rows:
        f = to_mpoly(specialise(core[j], par))
        fa = absify(f)
        ders = [absify(f.derivative(i)) for i in range(5)]
        signs, rel = [], []
        for box in boxes:
            m = [(lo + hi) / 2 for lo, hi in box]
            r = [(hi - lo) / 2 for lo, hi in box]
            mq = [fmpq(v.numerator, v.denominator) for v in m]
            aq = [fmpq(abs(v).numerator + 0, abs(v).denominator) + fmpq(w.numerator, w.denominator)
                  for v, w in zip(m, r)]
            val = f(*mq)
            E = sum((fmpq(w.numerator, w.denominator) * d(*aq) for w, d in zip(r, ders)), fmpq(0))
            if abs(val) > E:
                signs.append('+' if val > 0 else '-')
            else:
                signs.append('0')
            scale = fa(*[fmpq(abs(v).numerator, abs(v).denominator) for v in m])
            if val != 0 and scale != 0:
                rel.append(math.log10(abs(float(val / scale))) if abs(float(val / scale)) > 0 else -999.0)
            else:
                rel.append(-999.0)
        res[j] = (signs, rel)
    return res


def main():
    args = sys.argv[1:]
    jpath = None
    if '--json' in args:
        k = args.index('--json')
        jpath = args[k + 1]
        args = args[:k] + args[k + 2:]
    prec = int(args[0])
    pts = [tuple(Fraction(x) for x in a.split(',')) for a in args[1:]]
    core = load_core()
    rows = list(range(5, 19))
    allres = []
    for par in pts:
        try:
            wi, boxes, dt = run_point(core, par, prec, timeout=int(os.environ.get('M65_PT_TIMEOUT', '1800')))
        except Exception as e:  # timeout or msolve failure: record and go on
            print('P = (%s, %s, %s): NO ANSWER (%s)' % (par[0], par[1], par[2], type(e).__name__), flush=True)
            continue
        print('P = (%s, %s, %s): msolve %.1f s, input sha256 %s..., %d real points'
              % (par[0], par[1], par[2], dt, wi.sha256[:12], len(boxes)), flush=True)
        t1 = time.time()
        res = sign_rows(core, par, boxes, rows)
        print('  signs evaluated in %.1f s' % (time.time() - t1))
        for j in rows:
            s, rel = res[j]
            relf = [x for x in rel if x > -999]
            print('  core[%2d]: +%3d -%3d undecided %3d   log10 rel size min %.1f median %.1f'
                  % (j, s.count('+'), s.count('-'), s.count('0'),
                     min(relf) if relf else float('nan'),
                     sorted(relf)[len(relf) // 2] if relf else float('nan')))
        pattern = [''.join(res[j][0][k] for j in (8, 5, 9, 6, 17)) for k in range(len(boxes))]
        print('  sign patterns (core[8], core[5], core[9], core[6], core[17]) per real point:', ' '.join(pattern))
        allres.append({'par': [str(p) for p in par], 'nreal': len(boxes), 'msolve_s': dt,
                       'boxes_float': [[float((lo + hi) / 2) for lo, hi in b] for b in boxes],
                       'signs': {str(j): res[j][0] for j in rows}, 'rel': {str(j): res[j][1] for j in rows}})
    if jpath:
        json.dump(allres, open(jpath, 'w'))


if __name__ == '__main__':
    main()
