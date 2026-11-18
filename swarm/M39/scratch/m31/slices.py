"""M31: exact slices of (AX) at rational axis parameters, by stage.

analyse(part, h0, g0, s0): raw conditions over Q (qexp.QEng), elimination of the variables with constant pivots in
stage-pure passes (after pass w the conditions of stage <= w are equivalent to the raw ones of stage <= w), then
msolve (coefficients reduced mod p; characteristic 0 = multi-modular, evidence) and Singular (dimension and degree of
the leading-monomial ideal).
usage (plain shell): python3 slices.py i|iia N seed [p]            random sweep
                     python3 slices.py i|iia point h0 g0 [s0]      one point"""
import sys, os, re, time, random, subprocess
from fractions import Fraction
from flint import fmpq, fmpz
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qexp
HERE = os.path.dirname(os.path.abspath(__file__)); RUNS = os.path.join(HERE, 'runs')
CORES = os.environ.get('M31_CORES', '0-3')


def prim(f):
    if f.is_zero():
        return f
    den = fmpz(1); num = fmpz(0)
    cs = f.coeffs()
    for co in cs:
        den = den.lcm(co.q)
    for co in cs:
        num = num.gcd(co.p * (den // co.q))
    f = f * fmpq(den, num)
    return -f if f.leading_coefficient() < 0 else f


def passes(E, w0=9):
    """E: QEng after solve_stage(5..L).  Returns ({w: [polys of stage <= w after pass w]}, elimination list)"""
    ctx, names = E.ctx, E.names
    gen = E.gen; ix = E.ix
    polys = [(st, f) for st, lab, f in E.conditions]
    vkey = lambda n: (-int(''.join(ch for ch in n if ch.isdigit()) or 0), n)
    cand = sorted([n for n in names if n[0] in 'asn' and n != 's0'], key=vkey)

    def dedupe(polys):
        seen = {}
        for st, f in polys:
            if f.is_zero():
                continue
            k = str(f)
            if k not in seen or st < seen[k][0]:
                seen[k] = (st, f)
        return list(seen.values())
    elim = []; by_pass = {}
    for w in range(w0, E.L + 1):
        changed = True
        while changed:
            changed = False
            polys = dedupe(polys)
            for v in cand:
                iv = ix[v]
                best = None
                for st, f in polys:
                    if st > w or f.degrees()[iv] != 1:
                        continue
                    cf = f.derivative(iv)
                    if not cf.is_constant():
                        continue
                    if best is None or (st, len(f)) < (best[0], len(best[1])):
                        best = (st, f, cf)
                if best is None:
                    continue
                st0, f, cf = best
                c0 = cf.coeffs()[0]
                expr = (gen[v] * cf - f) * fmpq(c0.q, c0.p)
                imgs = list(ctx.gens()); imgs[iv] = expr
                new = []
                for st, f2 in polys:
                    if f2 is f:
                        continue
                    if f2.degrees()[iv]:
                        f2 = prim(f2.compose(*imgs)); st = max(st, st0)
                    if not f2.is_zero():
                        new.append((st, f2))
                polys = new
                elim.append((v, st0)); cand.remove(v)
                changed = True
                break
        polys = dedupe(polys)
        by_pass[w] = [f for st, f in polys if st <= w]
    return by_pass, elim


def fmt(f, names, q):
    ts = []
    if q == 0:
        f = prim(f)
    for mon, co in f.to_dict().items():
        c = (int(co.p) % q) * pow(int(co.q) % q, -1, q) % q if q else int(co.p)
        if c == 0:
            continue
        m = '*'.join('%s^%d' % (n, e) for n, e in zip(names, mon) if e)
        ts.append(('%+d' % c) + ('*' + m if m else ''))
    s = ''.join(ts)
    return s[1:] if s.startswith('+') else s


def msolve(polys, vars_, q, name, tmo=300, threads=2):
    path = os.path.join(RUNS, name)
    with open(path, 'w') as fh:
        fh.write(','.join(vars_) + '\n%d\n' % q + ',\n'.join(polys) + '\n')
    if os.path.exists(path + '.out'):
        os.remove(path + '.out')
    def nolimit():
        import resource
        try:
            resource.setrlimit(resource.RLIMIT_AS, (resource.RLIM_INFINITY, resource.RLIM_INFINITY))
        except Exception:
            pass
    subprocess.run(['taskset', '-c', CORES, 'timeout', str(tmo), 'msolve', '-g', '2', '-t', str(threads), '-f', path, '-o', path + '.out'], capture_output=True, preexec_fn=nolimit)
    txt = open(path + '.out').read() if os.path.exists(path + '.out') else ''
    for f in (path, path + '.out'):
        try:
            os.remove(f)
        except Exception:
            pass
    return txt


def gb_info(txt, vars_, q):
    """(number of GB elements, dimension, degree) from an msolve -g 2 output; (1, -1, 0) for the unit ideal; None: no output"""
    if '---' not in txt:
        return None
    body = txt.split('---')[-1].strip().rstrip(':').strip('[]')
    gb = body.split(',\n') if body else []
    if len(gb) == 1 and gb[0].strip() == '1':
        return (1, -1, 0)
    lms = []
    for gpoly in gb:
        t = re.match(r'[+-]?\d*\*?([^+-]+)', gpoly.replace(' ', ''))
        lms.append(t.group(1).replace('^1', ''))
    scr = 'ring r = %d, (%s), dp;\nideal L = %s;\nL = std(L);\nprint(string(dim(L)) + " " + string(mult(L)));\nquit;\n' % (q or 32003, ','.join(vars_), ','.join(lms))
    r = subprocess.run(['Singular', '-q'], input=scr, capture_output=True, text=True)
    d, m = r.stdout.strip().split('\n')[-1].split()
    return (len(gb), int(d), int(m))


def used(polys, names):
    return [n for i, n in enumerate(names) if any(f.degrees()[i] for f in polys)]


def analyse(part, h0, g0, s0, p=65521, L=10, tag='x', char0=True):
    E = qexp.QEng(L, str(h0), str(g0), str(s0) if part == 'i' else '0', verbose=False)
    for w in range(5, L + 1):
        E.solve_stage(w)
    by_pass, elim = passes(E)
    out = {}
    for w in (9, 10):
        ps = by_pass[w]
        vs = used(ps, E.names)
        out['vars%d' % w] = vs
        out['n%d' % w] = len(ps)
        out['all%d' % w] = gb_info(msolve([fmt(f, E.names, p) for f in ps], vs, p, 'sl_%s.ms' % tag), vs, p)
        if part != 'i':
            tg = [v for v in ('nr2', 'ni2', 's1v') if v in vs][0]
            out['ns%d' % w] = (tg, gb_info(msolve([fmt(f, E.names, p) for f in ps] + ['1-tt*%s' % tg], ['tt'] + vs, p, 'sl_%s.ms' % tag), ['tt'] + vs, p))
    if char0:
        ps = by_pass[L]; vs = used(ps, E.names)
        extra = [] if part == 'i' else ['1-tt*%s' % [v for v in ('nr2', 'ni2', 's1v') if v in vs][0]]
        vv = vs if part == 'i' else ['tt'] + vs
        out['char0'] = gb_info(msolve([fmt(f, E.names, 0) for f in ps] + extra, vv, 0, 'sl_%s.ms' % tag, tmo=600), vv, 0)
    return out


if __name__ == '__main__':
    part = sys.argv[1]
    if sys.argv[2] == 'point':
        vals = [Fraction(v) for v in sys.argv[3:6]]
        r = analyse(part, vals[0], vals[1], vals[2] if part == 'i' else 0, tag=os.environ.get('M31_TAG', 'pt'))
        for k, v in r.items():
            print('  ', k, v)
        sys.exit()
    N, seed = int(sys.argv[2]), int(sys.argv[3])
    p = int(sys.argv[4]) if len(sys.argv) > 4 else 65521
    random.seed(seed)

    def rnd():
        while True:
            v = Fraction(random.randint(-12, 12), random.randint(1, 4))
            if v != 0:
                return v
    # one short-lived subprocess per point: a single long-lived process grew by about 40 MB per point (4.8 GB after
    # 118 points; stopped on the orchestrator's request).  The worker is capped at 2.5 GB of address space; msolve is
    # started by the worker with the cap lifted (it fails under ulimit -v) and is tiny for these slices.
    import resource
    def cap():
        resource.setrlimit(resource.RLIMIT_AS, (int(2.5 * 2**30), int(2.5 * 2**30)))
    t0 = time.time()
    for it in range(N):
        h0, g0, s0 = rnd(), rnd(), rnd()
        args = [sys.executable, os.path.abspath(__file__), part, 'point', str(h0), str(g0)] + ([str(s0)] if part == 'i' else [])
        try:
            r = subprocess.run(args, capture_output=True, text=True, timeout=900, preexec_fn=cap, env=dict(os.environ, M31_TAG='%s%d' % (part, seed)))
            d = {}
            for line in r.stdout.strip().split('\n'):
                k, _, v = line.strip().partition(' ')
                d[k] = v
            if part == 'i':
                print('%s %s %s | stage 9: %s conds, (GB, dim, deg) %s | stage 10: %s | char 0: %s | %.0fs'
                      % (h0, g0, s0, d.get('n9'), d.get('all9'), d.get('all10'), d.get('char0'), time.time() - t0), flush=True)
            else:
                print('%s %s | stage 9: all %s, non-symmetric %s | stage 10: all %s, non-symmetric %s | char 0: %s | %.0fs'
                      % (h0, g0, d.get('all9'), d.get('ns9'), d.get('all10'), d.get('ns10'), d.get('char0'), time.time() - t0), flush=True)
        except Exception as e:
            print('%s %s %s | ERROR %s' % (h0, g0, s0, str(e)[:80]), flush=True)
