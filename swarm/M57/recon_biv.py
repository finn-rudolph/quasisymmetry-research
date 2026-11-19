# Last updated 2026-11-19 14:59 by M57
"""recon_biv.py: from the per-prime bivariate certificates OUTDIR/bp_<P>.npz (biv_cert.py) to the certificate over Z.
- every prime must have the same shapes, the same non-zero unknowns and the same normalising monomial (else dropped,
  reported);
- slots = union over primes of the non-zero positions of D and of the numerators;
- Chinese remaindering over all primes but the last (Garner, vectorised, in chunks of slots), rational reconstruction:
  D's coefficients by cert_line.ratrec_int, L = lcm of their denominators, every other coefficient x first as
  y = L x mod M (symmetric) accepted as y / L when |y| < M / 2^64, else by ratrec_int (L updated);
- every coefficient checked against the last prime;
- output: the INTEGRAL primitive certificate (all coefficients times the common denominator, divided by the content,
  sign: D's coefficient at the normalising monomial > 0), JSON
  {plane_sha256, struct, order, vars, top, D: [[a, b, "int"]], N: [[i, m, [[a, b, "int"]]]], primes, stats,
   content_sha256}
  meaning  D(h0, g0) = sum_(i, m) N_(i,m)(h0, g0) x^m F_i  with F_i the integer rows of planeB_Q.json (21 rows, then
  G tt - 1), x = (a6v, s1v, s2v, s5v, nr3, tt).
Nothing here has to be trusted: the certificate is checked exactly afterwards (verify_flint.py, verify_sing.py).
usage: recon_biv.py STRUCT OUTDIR CERT.json [--maxprimes K] [--chunk 200000]"""
import sys, os, glob, json, time, hashlib
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import cert_line as cl

sys.set_int_max_str_digits(0)
T0 = time.time()


def log(*a):
    print('[%7.1fs]' % (time.time() - T0), *a, flush=True)


def content_hash(cert):
    return hashlib.sha256(json.dumps([cert['D'], cert['N']], separators=(',', ':')).encode()).hexdigest()


def main():
    argv = sys.argv[1:]
    maxp = cl.opt(argv, '--maxprimes', 0, int)
    chunk = cl.opt(argv, '--chunk', 200000, int)
    structf, outdir, certf = argv[:3]
    st = json.load(open(structf))
    piv_unk = [(i, tuple(m)) for i, m in st['pivot_unknowns']]
    files = glob.glob(os.path.join(outdir, 'bp_*.npz'))
    recs = []
    for f in files:
        Z = np.load(f)
        recs.append(dict(P=int(Z['P']), D=Z['D'], N=Z['N'], nzu=tuple(Z['nzu'].tolist()), top=tuple(Z['top'].tolist())))
    recs.sort(key=lambda r: cl.PRIMES.index(r['P']))
    if maxp:
        recs = recs[:maxp]
    key = lambda r: (r['D'].shape, r['N'].shape, r['nzu'], r['top'])
    from collections import Counter
    cnt = Counter(key(r) for r in recs)
    good = cnt.most_common(1)[0][0]
    bad = [r['P'] for r in recs if key(r) != good]
    recs = [r for r in recs if key(r) == good]
    K = len(recs)
    assert K >= 3
    log('%d primes (dropped, other shape/support: %s); D shape %s, numerators shape %s, normalising monomial %s' % (
        K, bad, good[0], good[1], good[3]))
    Dsh, Nsh = good[0], good[1]
    nzu = list(good[2])
    # union of non-zero positions
    maskD = np.zeros(Dsh, dtype=bool)
    maskN = np.zeros(Nsh, dtype=bool)
    for r in recs:
        maskD |= r['D'] != 0
        maskN |= r['N'] != 0
    pD = np.argwhere(maskD)
    pN = np.argwhere(maskN)
    nD, nN = len(pD), len(pN)
    log('slots: D %d, numerators %d' % (nD, nN))
    R = np.zeros((K, nD + nN), dtype=np.int64)
    for k, r in enumerate(recs):
        R[k, :nD] = r['D'][maskD]
        R[k, nD:] = r['N'][maskN]
        r['D'] = r['N'] = None
    primes = [r['P'] for r in recs]
    use, chk = primes[:-1], primes[-1]
    Ku = len(use)
    M = 1
    for p in use:
        M *= p
    half = M // 2
    thr = M >> 64
    log('modulus %d bits (%d primes), check prime %d' % (M.bit_length(), Ku, chk))

    def crt(cols):
        """integers in [0, M) for the slot indices cols (numpy array)"""
        Rn = R[:Ku][:, cols]
        V = np.zeros((Ku, len(cols)), dtype=np.int64)
        V[0] = Rn[0] % use[0]
        for k in range(1, Ku):
            pk = use[k]
            acc = V[k - 1].copy() % pk
            for j in range(k - 2, -1, -1):
                acc = (acc * (use[j] % pk) + V[j]) % pk
            prod = 1
            for j in range(k):
                prod = prod * use[j] % pk
            V[k] = (Rn[k] - acc) % pk * pow(prod, -1, pk) % pk
        blocks, radix = [], []
        for k in range(0, Ku, 2):
            if k + 1 < Ku:
                blocks.append(V[k] + use[k] * V[k + 1])
                radix.append(use[k] * use[k + 1])
            else:
                blocks.append(V[k].copy())
                radix.append(use[k])
        X = np.array(blocks[-1].tolist(), dtype=object)
        for b in range(len(blocks) - 2, -1, -1):
            X = X * radix[b] + np.array(blocks[b].tolist(), dtype=object)
        return X

    out = [None] * (nD + nN)
    fail = 0
    Lden = 1
    XD = crt(np.arange(nD))
    for a in range(nD):
        q = cl.ratrec_int(int(XD[a]), M)
        if q is None:
            fail += 1
        else:
            out[a] = q
            Lden = Lden * q[1] // gcd(Lden, q[1])
    log('D: %d of %d coefficients reconstructed, common denominator %d bits' % (nD - fail, nD, Lden.bit_length()))
    nfall = 0
    for c0 in range(nD, nD + nN, chunk):
        cols = np.arange(c0, min(c0 + chunk, nD + nN))
        X = crt(cols)
        Y = (X * Lden) % M
        for t, a in enumerate(cols.tolist()):
            y = int(Y[t])
            if y > half:
                y -= M
            if abs(y) < thr:
                g = gcd(abs(y), Lden)
                out[a] = (y // g, Lden // g)
                continue
            nfall += 1
            q = cl.ratrec_int(int(X[t]), M)
            if q is None:
                fail += 1
                continue
            out[a] = q
            if Lden % q[1]:
                Lden = Lden * q[1] // gcd(Lden, q[1])
                Y = (X * Lden) % M
        log('numerator slots up to %d: %d by ratrec so far, %d failed so far' % (cols[-1], nfall, fail))
    # check against the last prime
    last = R[K - 1]
    bad_chk = 0
    hb = 0
    for a, q in enumerate(out):
        if q is None:
            continue
        if q[1] % chk == 0 or (q[0] * pow(q[1], -1, chk) - int(last[a])) % chk != 0:
            bad_chk += 1
            out[a] = None
        else:
            hb = max(hb, abs(q[0]).bit_length() + q[1].bit_length())
    fail += bad_chk
    log('check at %d: %d mismatches; max bits(num)+bits(den) = %d' % (chk, bad_chk, hb))
    if fail:
        print('RESULT: MORE PRIMES NEEDED (%d of %d coefficients not reconstructed or not checked)' % (fail, nD + nN))
        sys.exit(3)
    # integral primitive form
    L = 1
    for q in out:
        L = L * q[1] // gcd(L, q[1])
    ints = [q[0] * (L // q[1]) for q in out]
    g = 0
    for v in ints:
        g = gcd(g, v)
    topD = tuple(good[3])
    itop = [a for a in range(nD) if tuple(pD[a].tolist()) == topD][0]
    if ints[itop] < 0:
        g = -g
    ints = [v // g for v in ints]
    log('integral form: common denominator %d bits, content %d bits, max coefficient %d bits' % (
        L.bit_length(), abs(g).bit_length(), max(abs(v).bit_length() for v in ints)))
    Dlist = [[int(pD[a][0]), int(pD[a][1]), str(ints[a])] for a in range(nD) if ints[a]]
    byu = {}
    for t in range(nN):
        v = ints[nD + t]
        if v:
            k, a, b = (int(x) for x in pN[t])
            byu.setdefault(k, []).append([a, b, str(v)])
    Nlist = []
    for k in sorted(byu):
        i, m = piv_unk[nzu[k]]
        Nlist.append([i, list(m), byu[k]])
    cert = dict(plane_sha256='9630d264bbd6e767430628ea29f43776ce6458a14bdd72a2670939ff04ce8e59',
                struct=os.path.basename(structf), struct_sha256=cl.sha256_file(structf), order=st['order'],
                vars=['a6v', 's1v', 's2v', 's5v', 'nr3', 'tt'], params=['h0', 'g0'], top=list(topD), D=Dlist, N=Nlist,
                primes=primes,
                stats=dict(D_terms=len(Dlist), N_terms=sum(len(x[2]) for x in Nlist), unknowns=len(Nlist),
                           max_bits=max(abs(v).bit_length() for v in ints), modulus_bits=M.bit_length(),
                           max_ratrec_bits=hb))
    cert['content_sha256'] = content_hash(cert)
    with open(certf, 'w') as f:
        json.dump(cert, f, separators=(',', ':'))
    log('RESULT: certificate written: %s (%d bytes), content sha256 %s; D %d terms, numerators %d terms in %d unknowns' % (
        certf, os.path.getsize(certf), cert['content_sha256'], len(Dlist), cert['stats']['N_terms'], len(Nlist)))


if __name__ == '__main__':
    main()
