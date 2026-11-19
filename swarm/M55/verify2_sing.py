# Last updated 2026-11-19 11:38 by M55 (copy of swarm/M53/verify2_sing.py; M55: membership form 'rhs' (the identity is
# L * D(t) * rhs - sum ... == 0, rhs parsed here from the line file; integer coefficients asserted); asserts D != 0;
# cofactors written in chunks of 20000 terms (no single huge Singular statement); --rss)
"""Second, independently written verifier of a cert_line.py certificate (K40): own parsing, integer scaling in pure
Python, all polynomial arithmetic in Singular (characteristic 0).  Shares no code with cert_line.py.

Checks, in Z[t, x]:   L * D(t) - sum_i (L * C_i / d_i) * (d_i F_i) == 0, d_i = lcm of the denominators of row i,
L = lcm of the denominators of D and of all C_i / d_i (every scaled coefficient is asserted to be an integer).

Source of the F_i:
  --sys LINE.json          the line-system file (parsed here with its own code), or
  --x37 h1,dh,g1,dg        X37's own generator path (swarm/X37/lift.py generators(10, imag='plane'): integer rows and
                           guard*tt - 1 in (h0, g0, jets, tt)); Singular substitutes h0 = h1 + dh t, g0 = g1 + dg t
                           itself.  With both options the rows are also compared with each other in Singular.
--fault k                  inject a fault: add 1 to the k-th integer coefficient of the scaled cofactors (must FAIL)
Singular runs through singrun.py (wall-clock limit, RSS guard); any Singular error line ('?') counts as FAILED.
usage: verify2_sing.py CERT.json [--sys LINE.json] [--x37 0,1,6,0] [--fault k] [--seconds 1800] [--rss 2.8 (GB, M55)]"""
import sys, os, json, re, subprocess, hashlib
from fractions import Fraction
from math import gcd

sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))


def arg(name, default=None):
    if name in sys.argv:
        return sys.argv[sys.argv.index(name) + 1]
    return default


def lcm(a, b):
    return a * b // gcd(a, b)


def mono(names, exps):
    return '*'.join('%s^%d' % (n, e) if e > 1 else n for n, e in zip(names, exps) if e)


def term(c, m):
    if not m:
        return '(%d)' % c
    return '(%d)*%s' % (c, m)


def main():
    certfile = sys.argv[1]
    if certfile.endswith('.xz'):
        import lzma
        cert = json.loads(lzma.open(certfile).read())
    else:
        cert = json.load(open(certfile))
    param, jets = cert['param'], cert['vars']
    # ---- row denominators d_i (rows of the line file may have rational coefficients): F_i = F'_i / d_i, F'_i integral
    rowden = {}
    if arg('--sys'):
        S0 = json.load(open(arg('--sys')))
        for a, p in enumerate(S0['polys']):
            den = 1
            for k, e, c in p['terms']:
                den = lcm(den, Fraction(c).denominator)
            rowden[a] = den
    # ---- certificate: sum_i (C_i / d_i) F'_i = D; integer scaling by L = lcm of all denominators
    L = 1
    for c in cert['D']:
        L = lcm(L, Fraction(c).denominator)
    for i, m, tp in cert['cofactors']:
        for k, c in tp:
            L = lcm(L, (Fraction(c) / rowden.get(int(i), 1)).denominator)
    Dint = [int(Fraction(c) * L) for c in cert['D']]
    assert any(Dint), 'D is zero'                                  # M55 (M53 referee, Error 7)
    cof = {}
    nco = 0
    fault = arg('--fault')
    for i, m, tp in cert['cofactors']:
        for k, c in tp:
            v = Fraction(c) / rowden.get(int(i), 1) * L
            assert v.denominator == 1
            v = int(v)
            if fault is not None and nco == int(fault):
                v += 1
            nco += 1
            cof.setdefault(int(i), []).append((v, (k,) + tuple(m)))
    names = [param] + jets
    print('certificate: %d cofactor coefficients in %d cofactors, deg D = %d, L has %d bits%s' % (
        nco, len(cof), len(Dint) - 1, L.bit_length(), ', FAULT at coefficient %s' % fault if fault else ''))
    # ---- rows
    rows_sys = rows_x37 = None
    labels = cert.get('labels')
    if arg('--sys'):
        S = json.load(open(arg('--sys')))
        assert S['param'] == param and S['vars'] == jets
        rows_sys = []
        for a, p in enumerate(S['polys']):
            den = rowden[a]
            rows_sys.append('+'.join(term(int(Fraction(c) * den), mono(names, [k] + e)) for k, e, c in p['terms']) or '0')
        labels = labels or [p['label'] for p in S['polys']]
        rhs_terms = S.get('rhs')                                   # M55: membership form (default: rhs = 1)
    if arg('--x37'):
        h1, dh, g1, dg = arg('--x37').split(',')
        sys.path.insert(0, os.path.join(ROOT, 'swarm', 'X37'))
        sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
        cwd = os.getcwd()
        os.chdir(ROOT)
        import contextlib, io
        from lift import generators
        with contextlib.redirect_stdout(io.StringIO()):
            ctx, rows = generators(10, False, imag='plane')
        os.chdir(cwd)
        xn = list(ctx.names())
        assert xn[:2] == ['h0', 'g0'] and xn[2:] == jets, (xn, jets)
        rows_x37 = []
        for lab in labels:
            key = 'guard' if lab.startswith('guard') else lab
            f = rows[key]
            rows_x37.append(str(f))
        sub = (h1, dh, g1, dg)
    # ---- Singular script
    ring_vars = names + (['h0', 'g0'] if rows_x37 else [])
    out = ['ring r = 0, (%s), dp;' % ','.join(ring_vars), 'option(noredefine);']
    nrows = len(rows_sys or rows_x37)
    for a in range(nrows):
        if rows_sys:
            out.append('poly F%d = %s;' % (a, rows_sys[a]))
        if rows_x37:
            out.append('poly X%d = %s;' % (a, rows_x37[a]))
            out.append('X%d = subst(X%d, h0, (%s)+(%s)*%s); X%d = subst(X%d, g0, (%s)+(%s)*%s);' % (
                a, a, sub[0], sub[1], param, a, a, sub[2], sub[3], param))
            if not rows_sys:
                out.append('poly F%d = X%d;' % (a, a))
    if rows_sys and rows_x37:
        out.append('int nd = 0;')
        for a in range(nrows):
            out.append('if (F%d - X%d != 0) { nd = nd + 1; print("ROWDIFF %d"); }' % (a, a, a))
        out.append('print("ROWS_DIFFERING " + string(nd));')
    rhs_s = '1'
    if arg('--sys') and rhs_terms:
        for k, e, c in rhs_terms:
            assert int(k) == 0 and Fraction(c).denominator == 1, 'rhs must be t-free with integer coefficients'
        rhs_s = '+'.join(term(int(Fraction(c)), mono(names, [0] + list(e))) for k, e, c in rhs_terms)
        print('rhs (membership form): %s' % rhs_s)
    out.append('poly RHS = %s;' % rhs_s)
    out.append('poly S = (%s) * RHS;' % '+'.join(term(c, mono(names, [k])) for k, c in enumerate(Dint) if c))
    out.append('poly C; int nterms = 0;')
    CH = int(os.environ.get('V2_CHUNK', '20000'))  # M55: cofactors written in chunks of CH terms (one statement each)
    for i, lst in sorted(cof.items()):
        out.append('C = 0;')
        for a in range(0, len(lst), CH):
            out.append('C = C + ' + '+'.join(term(c, mono(names, e)) for c, e in lst[a:a + CH]) + ';')
        out.append('nterms = nterms + size(C); S = S - C * F%d;' % i)
    out.append('print("COFACTOR_TERMS " + string(nterms));')
    out.append('print("REMAINDER_TERMS " + string(size(S)));')
    out.append('if (S == 0) { print("VERIFY2_ZERO"); } else { print("VERIFY2_NONZERO"); }')
    out.append('quit;')
    base = certfile + ('.fault%s' % fault if fault else '') + '.v2'
    open(base + '.sing', 'w').write('\n'.join(out) + '\n')
    sys.path.insert(0, HERE)
    from singrun import run
    rc, el, peak, why = run(base + '.sing', base + '.out', float(arg('--seconds', 1800)), float(arg('--rss', 2.8)))  # M55: --rss
    txt = open(base + '.out').read().split('\n')
    errs = [l for l in txt if l.lstrip().startswith('?')]
    get = lambda key: [l for l in txt if l.startswith(key)]
    print('Singular: rc %s, %.1f s, peak %.2f GB%s' % (rc, el, peak, ', KILLED (%s)' % why if why else ''))
    for l in get('ROWS_DIFFERING') + get('ROWDIFF')[:5] + get('COFACTOR_TERMS') + get('REMAINDER_TERMS'):
        print('  ', l)
    ok = (rc == 0 and not why and not errs and txt.count('VERIFY2_ZERO') == 1 and
          get('COFACTOR_TERMS') == ['COFACTOR_TERMS %d' % nco] and
          (not (rows_sys and rows_x37) or get('ROWS_DIFFERING') == ['ROWS_DIFFERING 0']))
    if errs:
        print('   Singular errors:', errs[:3])
    print('RESULT (verify2, Singular): %s' % ('IDENTITY VERIFIED' if ok else 'FAILED'))
    os.remove(base + '.sing') if os.path.getsize(base + '.sing') > 1900000 else None
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
