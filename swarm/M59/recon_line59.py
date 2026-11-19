# Last updated 2026-11-19 18:50 by M59
"""recon_line59.py: memory-lean version of cert_line.py recon (M53's line tool) for large line certificates.
Same input (the series files PREFIX_<P>.npz of cert_line.py series), same per-prime step (cert_line.per_prime: Pade,
monic D), same output format and content hash as cert_line.py recon (JSON {system_sha256, struct_order, param, vars,
labels, D: ['p/q'], cofactors: [[i, m, [[k, 'p/q']]]], primes, stats, content_sha256}), so that `cert_line.py verify`,
`verify2_sing.py` and `cert_line.py gcd` read it unchanged.  Differences (memory only): the per-prime numerator arrays
are kept as uint32 for the non-zero columns; Chinese remaindering is vectorised in chunks (Garner); every coefficient
is reconstructed as a reduced fraction, cheaply as y / lam (lam = running common denominator, |y| < M / 2^64) or by
rational reconstruction (lam updated); every value checked at the last prime; the JSON is written as a stream.
Nothing here has to be trusted: the certificate is checked exactly afterwards.
usage: recon_line59.py SYS STRUCT PREFIX CERT [--margin 12] [--chunk 100000]"""
import sys, os, glob, json, hashlib, time
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'M57'))
sys.path.insert(0, HERE)
import numpy as np
import cert_line as cl
from recon59 import crt_cols

sys.set_int_max_str_digits(0)
T0 = time.time()


def log(*a):
    print('[%7.1fs]' % (time.time() - T0), *a, flush=True)


def main():
    argv = sys.argv[1:]
    margin = cl.opt(argv, '--margin', 12, int)
    chunk = cl.opt(argv, '--chunk', 100000, int)
    sysfile, structfile, prefix, certfile = argv[:4]
    S, polys, st, piv_unk, ent, one, n = cl.load_struct(sysfile, structfile)
    files = sorted(glob.glob(prefix + '_*.npz'), key=lambda f: cl.PRIMES.index(int(f.rsplit('_', 1)[1][:-4])))
    res = []
    for fn in files:
        P, Dc, Cm, degs = cl.per_prime(fn, margin)
        nzc = np.nonzero(Cm.any(axis=0))[0]
        res.append((P, Dc, Cm.shape[0], {int(c): Cm[:, c].astype(np.uint32) for c in nzc}))
        del Cm
    dD = max(len(r[1]) - 1 for r in res)
    bad = [r[0] for r in res if len(r[1]) - 1 != dD]
    res = [r for r in res if len(r[1]) - 1 == dD]
    dN = max(r[2] - 1 for r in res)
    cols = sorted(set(c for r in res for c in r[3]))
    log('per prime: deg D = %d (dropped: %s); numerator degrees <= %d; %d non-zero columns; %d primes' % (
        dD, bad, dN, len(cols), len(res)))
    K = len(res)
    primes = [r[0] for r in res]
    use, chk = primes[:-1], primes[-1]
    M = 1
    for p in use:
        M *= p
    half, thr = M // 2, M >> 64
    nval = (dD + 1) + (dN + 1) * len(cols)

    def residues(lo, hi):
        R = np.zeros((K, hi - lo), dtype=np.int64)
        for k, (P, Dc, top, Cd) in enumerate(res):
            for j in range(lo, hi):
                if j <= dD:
                    R[k, j - lo] = Dc[j] if j < len(Dc) else 0
                else:
                    a, b = divmod(j - dD - 1, dN + 1)       # column index a, t-degree b
                    v = Cd.get(cols[a])
                    R[k, j - lo] = int(v[b]) if v is not None and b < len(v) else 0
        return R
    lam = 1
    out = [None] * nval
    stats = dict(cheap=0, ratrec=0, fail=0, zero=0)
    hb = 0
    for lo in range(0, nval, chunk):
        hi = min(nval, lo + chunk)
        R = residues(lo, hi)
        X = crt_cols(R[:K - 1], use)
        Y = (X * lam) % M
        t = 0
        while t < hi - lo:
            x = int(X[t])
            if x == 0:
                out[lo + t] = (0, 1)
                stats['zero'] += 1
                t += 1
                continue
            y = int(Y[t])
            if y > half:
                y -= M
            if abs(y) < thr:
                g = gcd(y, lam)
                q = (y // g, lam // g)
                stats['cheap'] += 1
            else:
                q = cl.ratrec_int(x, M)
                vl = int(R[K - 1, t])
                # validate before lam is enlarged: 64 bits of slack (a spurious reconstruction has |num|, den near
                # sqrt(M)) and the check prime
                if (q is None or abs(q[0]).bit_length() + q[1].bit_length() > M.bit_length() - 64 or
                        q[1] % chk == 0 or (q[0] * pow(q[1], -1, chk) - vl) % chk):
                    stats['fail'] += 1
                    t += 1
                    continue
                stats['ratrec'] += 1
                if lam % q[1]:
                    lam = lam * q[1] // gcd(lam, q[1])
                    Y[t + 1:] = (X[t + 1:] * lam) % M
            vl = int(R[K - 1, t])
            if q[1] % chk == 0 or (q[0] * pow(q[1], -1, chk) - vl) % chk:
                stats['fail'] += 1
            else:
                out[lo + t] = q
                hb = max(hb, abs(q[0]).bit_length() + q[1].bit_length())
            t += 1
        del R, X, Y
        log('values up to %d of %d: %s; lambda %d bits' % (hi, nval, stats, lam.bit_length()))
    if stats['fail']:
        print('RESULT: MORE PRIMES NEEDED (%d of %d coefficients not reconstructed)' % (stats['fail'], nval))
        sys.exit(3)
    fr = lambda q: '%d/%d' % q
    Dq = [fr(q) for q in out[:dD + 1]]
    cof = []
    for a, c in enumerate(cols):
        coeffs = out[dD + 1 + a * (dN + 1): dD + 1 + (a + 1) * (dN + 1)]
        i, m = piv_unk[c]
        tp = [[k, fr(q)] for k, q in enumerate(coeffs) if q[0] != 0]
        if tp:
            cof.append([i, list(m), tp])
    del out
    content = hashlib.sha256(json.dumps([Dq, cof], separators=(',', ':')).encode()).hexdigest()
    cert = dict(system_sha256=st['system_sha256'], struct_order=st['order'], param=S['param'], vars=S['vars'],
                labels=[p['label'] for p in S['polys']], D=Dq, cofactors=cof, primes=primes,
                stats=dict(deg_D=dD, deg_num_max=dN, nonzero_unknowns=len(cof), coefficients=nval, max_bits=hb,
                           modulus_bits=M.bit_length()), content_sha256=content)
    with open(certfile, 'w') as f:
        json.dump(cert, f, separators=(',', ':'))
    log('RESULT: certificate written: %s (%d bytes, content sha256 %s); %s' % (
        certfile, os.path.getsize(certfile), content, stats))


if __name__ == '__main__':
    main()
