# Last updated 2026-11-19 15:50 by M57
"""verify_sing.py: second, independently written exact check of a bivariate chart-B certificate (K40).
Own JSON parsing of the plane file and of the certificate (no code shared with biv_cert.py, recon_biv.py,
verify_flint.py or cert_line.py), all polynomial arithmetic in Singular, characteristic 0, in the full ring
Q[h0, g0, a6v, s1v, s2v, s5v, nr3, tt]:
     S := D - sum_i C_i * F_i,   C_i = sum_m N_(i,m)(h0, g0) * x^m,
F_1..F_21 = the rows of swarm/M53/runs/planeB_Q.json, F_22 = guard * tt - 1; VERIFIED iff Singular reports S == 0, no
Singular error line occurs, and Singular's own term counts of the parsed cofactors and of D equal the certificate's.
--fault k   add 1 to the k-th numerator coefficient (counting in file order) before writing the script: must FAIL.
--keep      keep the Singular script (else deleted when larger than 1.9 MB).
usage: verify_sing.py CERT.json [--fault k] [--seconds 3600] [--rss 2.8]"""
import sys, os, json, time, hashlib, subprocess, signal

sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PLANE = os.path.join(ROOT, 'swarm', 'M53', 'runs', 'planeB_Q.json')
VARS = ['h0', 'g0', 'a6v', 's1v', 's2v', 's5v', 'nr3', 'tt']


def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def monomial(exps):
    parts = []
    for v, e in zip(VARS, exps):
        if e == 1:
            parts.append(v)
        elif e > 1:
            parts.append('%s^%d' % (v, e))
    return '*'.join(parts)


def term(c, exps):
    m = monomial(exps)
    return '(%s)*%s' % (c, m) if m else '(%s)' % c


def run_singular(script, out, seconds, rss_gb):
    t0 = time.time()
    peak, why = 0.0, None
    with open(out, 'w') as fo:
        p = subprocess.Popen(['Singular', '-q', '--no-warn', script], stdout=fo, stderr=subprocess.STDOUT,
                             start_new_session=True)
        while p.poll() is None:
            try:
                for line in open('/proc/%d/status' % p.pid):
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
            time.sleep(0.5)
    return p.returncode, time.time() - t0, peak, why


def main():
    certf = sys.argv[1]
    fault = arg('--fault')
    seconds = float(arg('--seconds', 3600))
    rss = float(arg('--rss', 2.8))
    raw = open(PLANE, 'rb').read()
    plane_sha = hashlib.sha256(raw).hexdigest()
    plane = json.loads(raw)
    assert plane['vars'] == VARS[:7]
    cert = json.load(open(certf))
    assert cert['plane_sha256'] == plane_sha, 'certificate is for another plane file'
    assert cert['params'] == VARS[:2] and cert['vars'] == VARS[2:]
    # rows
    rows = []
    for r in plane['rows']:
        ts = []
        for es, c in r['terms'].items():
            e = [int(x) for x in es.split(',')] + [0]
            ts.append(term(int(c), e))
        rows.append('+'.join(ts))
    gs = []
    for es, c in plane['guard'].items():
        e = [int(x) for x in es.split(',')] + [1]
        gs.append(term(int(c), e))
    rows.append('+'.join(gs) + '-1')
    # D and cofactors
    Dterms = [term(int(c), [int(a), int(b), 0, 0, 0, 0, 0, 0]) for a, b, c in cert['D']]
    assert Dterms, 'D has no terms'
    byrow = {}
    k = 0
    for i, m, ts in cert['N']:
        lst = byrow.setdefault(int(i), [])
        for a, b, c in ts:
            v = int(c)
            if fault is not None and k == int(fault):
                v += 1
            k += 1
            lst.append(term(v, [int(a), int(b)] + [int(x) for x in m]))
    ntot = k
    lines = ['ring r = 0, (%s), dp;' % ','.join(VARS), 'option(noredefine);', 'int nterms = 0;', 'poly C; poly S;']
    for a, rtxt in enumerate(rows):
        lines.append('poly F%d = %s;' % (a, rtxt))
    lines.append('S = 0;')
    for j in range(0, len(Dterms), 5000):
        lines.append('S = S + ' + '+'.join(Dterms[j:j + 5000]) + ';')
    lines.append('print("D_TERMS " + string(size(S)));')
    for i in sorted(byrow):
        lst = byrow[i]
        lines.append('C = 0;')
        for j in range(0, len(lst), 5000):
            lines.append('C = C + ' + '+'.join(lst[j:j + 5000]) + ';')
        lines.append('nterms = nterms + size(C);')
        lines.append('S = S - C * F%d;' % i)
        lines.append('print("ROW %d done, size(S) = " + string(size(S)));' % i)
    lines.append('print("COFACTOR_TERMS " + string(nterms));')
    lines.append('print("REMAINDER_TERMS " + string(size(S)));')
    lines.append('if (S == 0) { print("VERIFY_SING_ZERO"); } else { print("VERIFY_SING_NONZERO"); }')
    lines.append('quit;')
    base = os.path.join(HERE, 'work', os.path.basename(certf) + ('.fault%s' % fault if fault is not None else '') + '.vs')
    open(base + '.sing', 'w').write('\n'.join(lines) + '\n')
    print('certificate %s: D %d terms, %d cofactor coefficients in %d rows%s; script %.1f MB' % (
        os.path.basename(certf), len(Dterms), ntot, len(byrow), ', FAULT at %s' % fault if fault is not None else '',
        os.path.getsize(base + '.sing') / 1e6), flush=True)
    rc, el, peak, why = run_singular(base + '.sing', base + '.out', seconds, rss)
    txt = open(base + '.out').read().split('\n')
    errs = [l for l in txt if l.lstrip().startswith('?')]
    get = lambda key: [l for l in txt if l.startswith(key)]
    print('Singular: rc %s, %.1f s, peak RSS %.2f GB%s' % (rc, el, peak, ', KILLED (%s)' % why if why else ''))
    for l in get('D_TERMS') + get('COFACTOR_TERMS') + get('REMAINDER_TERMS'):
        print('  ', l)
    ok = (rc == 0 and not why and not errs and txt.count('VERIFY_SING_ZERO') == 1 and
          get('COFACTOR_TERMS') == ['COFACTOR_TERMS %d' % ntot] and get('D_TERMS') == ['D_TERMS %d' % len(Dterms)])
    if errs:
        print('   Singular errors:', errs[:3])
    print('RESULT (Singular): %s' % ('IDENTITY VERIFIED' if ok else 'FAILED'))
    if '--keep' not in sys.argv and os.path.getsize(base + '.sing') > 1900000:
        os.remove(base + '.sing')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
