# Last updated 2026-11-19 17:25 by M59
"""verify59_sing.py: second, independently written exact check (K40) of a bivariate certificate of (AX0_2)(i)
(recon59.py text format).  Own parsing of the export JSON and of the certificate (no code shared with biv59.py,
recon59.py, verify59_flint.py, cert_line.py); all polynomial arithmetic in Singular, characteristic 0, ring Q[h, s].

Rows: R_0..R_44 = the export's equations, R_45 = T2 * gM - 1, in the unknowns y = (k3v1, k3v3, k4v2, k4v4, k5v1, k6v2,
T2).  Each row is made integral by its own denominator lcm c_i (R'_i = c_i R_i), Lam = lcm of the c_i, and split by
y-monomial: R'_i = sum_e r_(i,e)(h, s) y^e.  The certificate claims D = sum_U N_U y^(m_U) R_(i_U), i.e.
        Lam * D = sum_U (Lam / c_(i_U)) N_U y^(m_U) R'_(i_U).
For every y-monomial w that occurs on the right Singular computes S_w = sum_(U, e: m_U + e = w) (Lam / c_i) N_U r_(i,e)
(minus Lam * D for w = 0) and tests S_w == 0.  VERIFIED iff every S_w is zero, w = 0 occurs, no Singular error line
occurs, and Singular's own term counts of D and of the N_U equal the certificate's.
--fault k    add 1 to the k-th numerator coefficient (counting in file order) before writing the script: must FAIL.
--keep       keep the Singular script (else deleted at the end; it is large).
usage: verify59_sing.py CERT.txt [--fault k] [--seconds 14400] [--rss 2.8] [--export work/m2iq_L10.json]"""
import sys, os, json, time, hashlib, subprocess, signal
from fractions import Fraction
from math import lcm

sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
YV = ['k3v1', 'k3v3', 'k4v2', 'k4v4', 'k5v1', 'k6v2']
EXPORT_SHA = '63f35dc7202ed0df13837d4fdf48a924d07c3d35d2a8330355c2e0b01194387d'


def opt(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def mono(a, b):
    s = []
    if a:
        s.append('h' if a == 1 else 'h^%d' % a)
    if b:
        s.append('s' if b == 1 else 's^%d' % b)
    return '*'.join(s)


def term(c, a, b):
    m = mono(a, b)
    return '(%d)*%s' % (c, m) if m else '(%d)' % c


def singular(script, out, seconds, rss_gb):
    t0 = time.time()
    peak, why = 0.0, None
    with open(out, 'w') as fo:
        p = subprocess.Popen(['Singular', '-q', '--no-warn', script], stdout=fo, stderr=subprocess.STDOUT,
                             start_new_session=True)
        while p.poll() is None:
            try:
                with open('/proc/%d/status' % p.pid) as st:
                    for line in st:
                        if line.startswith('VmRSS'):
                            r = int(line.split()[1]) / 1048576.0
                            peak = max(peak, r)
                            if r > rss_gb:
                                why = 'RSS %.2f GB' % r
            except FileNotFoundError:
                pass
            if time.time() - t0 > seconds:
                why = 'time limit %d s' % seconds
            if why:
                os.killpg(p.pid, signal.SIGKILL)
                p.wait()
                break
            time.sleep(1.0)
    return p.returncode, time.time() - t0, peak, why


def main():
    cert = sys.argv[1]
    fault = opt('--fault')
    fault = int(fault) if fault is not None else None
    seconds = float(opt('--seconds', 14400))
    rss = float(opt('--rss', 2.8))
    expf = opt('--export', os.path.join(HERE, 'work', 'm2iq_L10.json'))
    raw = open(expf, 'rb').read()
    assert hashlib.sha256(raw).hexdigest() == EXPORT_SHA, 'not the export of the theorem'
    ex = json.loads(raw)
    nm = ex['names']
    pos = {v: nm.index(v) for v in ['h', 's'] + YV}
    other = [j for j in range(len(nm)) if j not in pos.values()]
    # rows as {y-exponent (7): {(a, b): Fraction}}
    R = []
    for poly, isguard in [(q, False) for q in ex['equations']] + [(ex['gM'], True)]:
        row = {}
        for es, c in poly.items():
            ev = [int(z) for z in es.split(',')]
            assert all(ev[j] == 0 for j in other), 'unexpected variable in a row'
            y = tuple(ev[pos[v]] for v in YV) + ((1,) if isguard else (0,))
            hs = (ev[pos['h']], ev[pos['s']])
            row.setdefault(y, {})
            row[y][hs] = row[y].get(hs, Fraction(0)) + Fraction(c)
        if isguard:
            row.setdefault((0,) * 7, {})
            row[(0,) * 7][(0, 0)] = row[(0,) * 7].get((0, 0), Fraction(0)) - 1
        R.append({y: {k: v for k, v in d.items() if v} for y, d in row.items()})
    cden = []
    for row in R:
        c = 1
        for d in row.values():
            for v in d.values():
                c = lcm(c, v.denominator)
        cden.append(c)
    Lam = 1
    for c in cden:
        Lam = lcm(Lam, c)
    # certificate (own reader), streamed into the Singular script
    os.makedirs(os.path.join(HERE, 'work'), exist_ok=True)
    base = os.path.join(HERE, 'work', os.path.basename(cert) + ('.fault%d' % fault if fault is not None else '') + '.vs')
    fo = open(base + '.sing', 'w')
    fo.write('ring r = 0, (h, s), dp;\noption(noredefine);\nint bad = 0; int nw = 0; int nterms = 0; poly S;\n')
    eidx = {}
    for i, row in enumerate(R):
        for y, d in row.items():
            name = 'r_%d_%d' % (i, len(eidx))
            eidx[(i, y)] = name
            body = '+'.join(term(int(v * cden[i]), a, b) for (a, b), v in d.items())
            fo.write('poly %s = %s;\n' % (name, body if body else '0'))
    fi = open(cert)
    assert fi.readline().startswith('#M59CERT ')

    def block(var, n, count_fault):
        nonlocal nnum
        buf = []
        for j in range(n):
            a, b, c = (int(z) for z in fi.readline().split())
            if count_fault:
                if fault is not None and nnum == fault:
                    c += 1
                nnum += 1
            buf.append(term(c, a, b))
            if len(buf) == 5000:
                fo.write('%s = %s + %s;\n' % (var, var, '+'.join(buf)))
                buf = []
        if buf:
            fo.write('%s = %s + %s;\n' % (var, var, '+'.join(buf)))
    nnum = 0
    hd = fi.readline().split()
    assert hd[0] == 'D'
    nD = int(hd[1])
    fo.write('poly D = 0;\n')
    block('D', nD, False)
    fo.write('print("D_TERMS " + string(size(D)));\n')
    Us = []
    while True:
        hd = fi.readline().split()
        if hd[0] == 'END':
            break
        assert hd[0] == 'U' and len(hd) == 10
        i, m, nt = int(hd[1]), tuple(int(z) for z in hd[2:9]), int(hd[9])
        u = len(Us)
        Us.append((i, m))
        fo.write('poly N_%d = 0;\n' % u)
        block('N_%d' % u, nt, True)
        fo.write('nterms = nterms + size(N_%d);\n' % u)
    assert fi.read() == ''
    fi.close()
    fo.write('print("NUM_TERMS " + string(nterms));\n')
    W = {}
    for u, (i, m) in enumerate(Us):
        for e in R[i]:
            w = tuple(p + q for p, q in zip(m, e))
            W.setdefault(w, []).append((u, e))
    for w in sorted(W):
        parts = []
        for u, e in W[w]:
            i = Us[u][0]
            f = Lam // cden[i]
            parts.append('%sN_%d*%s' % ('' if f == 1 else '%d*' % f, u, eidx[(i, e)]))
        rhs = '+'.join(parts)
        if w == (0,) * 7:
            rhs += '-%d*D' % Lam
        fo.write('S = %s; nw = nw + 1; if (S != 0) { bad = bad + 1; print("NONZERO at %s, " + string(size(S)) + " terms"); }\n'
                 % (rhs, ','.join(map(str, w))))
    fo.write('print("Y_MONOMIALS " + string(nw)); print("BAD " + string(bad));\n')
    fo.write('if (bad == 0) { print("VERIFY_SING_ZERO"); } else { print("VERIFY_SING_NONZERO"); }\nquit;\n')
    fo.close()
    zero_present = (0,) * 7 in W
    print('certificate %s: D %d terms, %d unknowns, %d numerator terms%s; Lam = %d; %d y-monomials, %d products; '
          'script %.0f MB' % (os.path.basename(cert), nD, len(Us), nnum, ', FAULT at %d' % fault if fault is not None
                              else '', Lam, len(W), sum(len(v) for v in W.values()),
                              os.path.getsize(base + '.sing') / 1e6), flush=True)
    rc, el, peak, why = singular(base + '.sing', base + '.out', seconds, rss)
    txt = open(base + '.out').read().split('\n')
    errs = [l for l in txt if l.lstrip().startswith('?')]
    get = lambda key: [l for l in txt if l.startswith(key)]
    print('Singular: rc %s, %.1f s, peak RSS %.2f GB%s' % (rc, el, peak, ', KILLED (%s)' % why if why else ''))
    for l in get('D_TERMS') + get('NUM_TERMS') + get('Y_MONOMIALS') + get('BAD') + get('NONZERO')[:5]:
        print('  ', l)
    ok = (rc == 0 and not why and not errs and zero_present and txt.count('VERIFY_SING_ZERO') == 1 and
          get('D_TERMS') == ['D_TERMS %d' % nD] and get('NUM_TERMS') == ['NUM_TERMS %d' % nnum] and
          get('Y_MONOMIALS') == ['Y_MONOMIALS %d' % len(W)])
    if errs:
        print('   Singular errors:', errs[:3])
    print('RESULT (Singular): %s' % ('IDENTITY VERIFIED' if ok else 'FAILED'))
    if '--keep' not in sys.argv:
        os.remove(base + '.sing')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
