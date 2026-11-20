# Last updated 2026-11-19 17:05 by M59
"""recon59.py: from the per-prime bivariate certificates OUTDIR/bp_<P>.npz (biv59.py) to the certificate over Z,
streaming and chunked (M57's recon_biv.py, adapted to 1-2e6 coefficients of ~1000-1500 bits in a 3 GB budget).
- every prime must have the same shapes, non-zero unknowns and normalising monomial (else dropped, reported);
- slots = union over primes of the non-zero positions of D and of the numerators;
- Chinese remaindering over all primes but the last (Garner, vectorised, chunks of slots);
- common multiplier lambda: by vector rational reconstruction of D (LLL on K random coefficients of D, flint fmpz_mat.lll;
  default) or by plain rational reconstruction of D's coefficients (--plain; M57's way); every coefficient x (D and
  numerators) is then accepted as y / lambda with y = lambda x mod M (symmetric) when |y| < M / 2^64;
- every accepted coefficient is checked against the last prime;
- output: the INTEGRAL primitive certificate (all values times lambda, divided by the content; D's coefficient at the
  normalising monomial > 0) in the text format
      #M59CERT <json header>
      D <nterms>
      <a> <b> <c>                      (h^a s^b, integer c; sorted by (a, b))
      U <i> <m_1> ... <m_7> <nterms>   (cofactor of row i, x-monomial m; rows in struct order)
      <a> <b> <c>
      ...
      END
  meaning D(h, s) = sum_U N_U(h, s) x^m F_i(h, s, x), F_0..F_44 the equations of the export (rational coefficients),
  F_45 = T2 gM - 1, x = (k3v1, k3v3, k4v2, k4v4, k5v1, k6v2, T2).  content_sha256 = sha256 of the lines from "D ..."
  to "END" (each with its newline).
Nothing here has to be trusted: the certificate is checked exactly afterwards (verify59_flint.py, verify59_sing.py).
usage: recon59.py STRUCT OUTDIR CERT.txt [--maxprimes K] [--chunk 150000] [--plain] [--lllk 16]"""
import sys, os, glob, json, time, hashlib, random
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'M57'))
import numpy as np
import cert_line as cl

sys.set_int_max_str_digits(0)
T0 = time.time()


def log(*a):
    print('[%7.1fs]' % (time.time() - T0), *a, flush=True)


def crt_cols(Rn, use):
    """Rn: (Ku, m) int64 residues -> object array of integers in [0, M) (Garner, mixed radix)"""
    Ku = len(use)
    V = np.zeros(Rn.shape, dtype=np.int64)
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


def lll_multiplier(vals, M, k, seed=7):
    """vals: residues mod M of D_norm's coefficients (the normalising one excluded).  Lattice rows (1, c_1..c_k) and
    M e_i; the first LLL vector should be +-(lambda, lambda c_i mod M).  Returns lambda > 0 or None."""
    from flint import fmpz_mat
    rng = random.Random(seed)
    idx = rng.sample(range(len(vals)), min(k, len(vals)))
    c = [int(vals[i]) for i in idx]
    rows = [[1] + c] + [[0] * (1 + i) + [M] + [0] * (len(c) - 1 - i) for i in range(len(c))]
    B = fmpz_mat(rows).lll()
    lam = int(B[0, 0])
    if lam == 0:
        return None
    return abs(lam)


def main():
    argv = sys.argv[1:]
    maxp = cl.opt(argv, '--maxprimes', 0, int)
    chunk = cl.opt(argv, '--chunk', 150000, int)
    lllk = cl.opt(argv, '--lllk', 16, int)
    plain = '--plain' in argv
    if '--Donly' in argv:
        argv.remove('--Donly')
    if plain:
        argv.remove('--plain')
    structf, outdir, certf = argv[:3]
    st = json.load(open(structf))
    piv_unk = [(i, tuple(m)) for i, m in st['pivot_unknowns']]
    files = glob.glob(os.path.join(outdir, 'bp_*.npz'))
    meta = []
    for f in files:
        Z = np.load(f)
        meta.append(dict(f=f, P=int(Z['P']), Dsh=Z['D'].shape, nzu=tuple(Z['nzu'].tolist()),
                         top=tuple(Z['top'].tolist()), Nsh=None))
    # N shapes from the npy headers (no decompression of the data)
    import zipfile
    for r in meta:
        with zipfile.ZipFile(r['f']) as zf:
            with zf.open('N.npy') as fh:
                ver = np.lib.format.read_magic(fh)
                rd = np.lib.format.read_array_header_1_0 if ver == (1, 0) else np.lib.format.read_array_header_2_0
                shape, _, _ = rd(fh)
        r['Nsh'] = tuple(shape)
    meta.sort(key=lambda r: cl.PRIMES.index(r['P']))
    if maxp:
        meta = meta[:maxp]
    key = lambda r: (r['Dsh'], r['Nsh'], r['nzu'], r['top'])
    from collections import Counter
    cnt = Counter(key(r) for r in meta)
    good = cnt.most_common(1)[0][0]
    bad = [r['P'] for r in meta if key(r) != good]
    meta = [r for r in meta if key(r) == good]
    K = len(meta)
    assert K >= 3
    Dsh, Nsh, nzu, topD = good
    log('%d primes (dropped, other shape/support: %s); D shape %s, numerators shape %s, normalising monomial %s' % (
        K, bad, Dsh, Nsh, topD))
    # union masks
    maskD = np.zeros(Dsh, dtype=bool)
    maskN = np.zeros(Nsh, dtype=bool)
    for r in meta:
        Z = np.load(r['f'])
        maskD |= Z['D'] != 0
        maskN |= Z['N'] != 0
    pD = np.argwhere(maskD)
    fNidx = np.flatnonzero(maskN.reshape(-1))
    nD, nN = len(pD), len(fNidx)
    del maskN
    log('slots: D %d, numerators %d' % (nD, nN))
    primes = [r['P'] for r in meta]
    use, chk = primes[:-1], primes[-1]
    Ku = len(use)
    M = 1
    for p in use:
        M *= p
    half = M // 2
    thr = M >> 64
    log('modulus %d bits (%d primes), check prime %d' % (M.bit_length(), Ku, chk))
    # D residues
    RD = np.zeros((K, nD), dtype=np.int64)
    for k, r in enumerate(meta):
        Z = np.load(r['f'])
        RD[k] = Z['D'][maskD].astype(np.int64)
    XD = crt_cols(RD[:Ku], use)
    itop = [a for a in range(nD) if tuple(pD[a].tolist()) == tuple(topD)][0]
    assert int(XD[itop]) == 1
    # Every coefficient x (mod M) is reconstructed as a reduced fraction num/den: cheaply as y / lam with
    # y = lam x mod M (symmetric) when |y| < M / 2^64 (lam = the running common denominator), else by rational
    # reconstruction of x itself (M57's fallback), and then lam = lcm(lam, den).  The starting lam comes from LLL on
    # D (default) or from plain rational reconstruction of D's coefficients (--plain).
    if plain:
        lam = 1
    else:
        lam = lll_multiplier([XD[a] for a in range(nD) if a != itop], M, lllk) or 1
    log('starting multiplier lambda: %d bits (%s)' % (lam.bit_length(), 'plain' if plain else 'LLL, k = %d' % lllk))
    stats = dict(cheap=0, ratrec=0, fail=0)

    def recon_vals(X, rcs=None):
        nonlocal lam
        out = [None] * len(X)
        mb = M.bit_length()
        t = 0
        while t < len(X):
            y = int(X[t]) * lam % M                     # computed per value: no recomputation when lam grows
            if y > half:
                y -= M
            if abs(y) < thr:
                g = gcd(y, lam)
                out[t] = (y // g, lam // g)
                stats['cheap'] += 1
                t += 1
                continue
            q = cl.ratrec_int(int(X[t]), M)
            # a spurious reconstruction has |num|, den near sqrt(M): demand 64 bits of slack, and the check prime
            if (q is None or abs(q[0]).bit_length() + q[1].bit_length() > mb - 64 or
                    (rcs is not None and (q[1] % chk == 0 or (q[0] * pow(q[1], -1, chk) - int(rcs[t])) % chk))):
                stats['fail'] += 1
                t += 1
                continue
            stats['ratrec'] += 1
            out[t] = q
            if lam % q[1]:
                lam = lam * q[1] // gcd(lam, q[1])
            t += 1
        return out
    fD = recon_vals(XD, RD[K - 1])
    if any(v is None for v in fD):
        print('RESULT: MORE PRIMES NEEDED (%d D coefficients)' % sum(1 for v in fD if v is None))
        sys.exit(3)
    log('D: all %d coefficients reconstructed (%s); lambda now %d bits' % (nD, dict(stats), lam.bit_length()))
    lastD = RD[K - 1]
    del RD
    if '--Donly' in sys.argv:                   # preview: the D block only (no numerators, nothing certified)
        badD = sum(1 for v, rc in zip(fD, lastD.tolist()) if v[1] % chk == 0 or (v[0] * pow(v[1], -1, chk) - rc) % chk)
        yD = [n * (lam // d) for n, d in fD]
        g = 0
        for y in yD:
            g = gcd(g, y)
        if yD[itop] < 0:
            g = -g
        with open(certf, 'w') as f:
            f.write('#M59CERT ' + json.dumps(dict(format='M59CERT v1 D-ONLY PREVIEW', order=st['order'], primes=primes)) + '\n')
            Dl = sorted((int(pD[a][0]), int(pD[a][1]), yD[a] // g) for a in range(nD) if yD[a])
            f.write('D %d\n' % len(Dl))
            for a, b, v in Dl:
                f.write('%d %d %d\n' % (a, b, v))
            f.write('END\n')
        print('RESULT: D-only preview written: %s (check at the last prime: %d mismatches)' % (certf, badD))
        sys.exit(0)
    fN = [None] * nN
    rcN = np.zeros(nN, dtype=np.int64)
    for c0 in range(0, nN, chunk):
        sl = fNidx[c0:c0 + chunk]
        R = np.zeros((K, len(sl)), dtype=np.int64)
        for k, r in enumerate(meta):
            Z = np.load(r['f'])
            R[k] = Z['N'].reshape(-1)[sl].astype(np.int64)
        X = crt_cols(R[:Ku], use)
        fN[c0:c0 + len(sl)] = recon_vals(X, R[K - 1])
        rcN[c0:c0 + len(sl)] = R[K - 1]
        del R, X
        log('numerator slots up to %d of %d: %s; lambda %d bits' % (c0 + len(sl), nN, dict(stats), lam.bit_length()))
    # LLL post-pass (extra common denominator of the remaining values): y = lam x mod M for up to 30 failing values,
    # LLL gives a multiplier mu with mu y small; lam *= mu if it accepts most of the sample; the failing values are
    # then retried (the accepted ones stay valid: their reduced denominators divide lam).  At most 6 rounds.
    for rnd in range(6):
        failing = [t for t, v in enumerate(fN) if v is None]
        if not failing:
            break
        sl = fNidx[failing]
        R = np.zeros((K, len(sl)), dtype=np.int64)
        for k, r in enumerate(meta):
            Z = np.load(r['f'])
            R[k] = Z['N'].reshape(-1)[sl].astype(np.int64)
        X = crt_cols(R[:Ku], use)
        ys = [int(x) * lam % M for x in X[:30]]
        mu = lll_multiplier(ys, M, len(ys)) if len(ys) >= 4 else None
        if not mu or mu == 1:
            log('LLL round %d: no multiplier; %d values still failing' % (rnd + 1, len(failing)))
            break
        ok = 0
        for y in ys:
            z = y * mu % M
            ok += min(z, M - z) < thr
        if 2 * ok < len(ys):
            log('LLL round %d: multiplier of %d bits accepts only %d of %d sampled values: stop' % (
                rnd + 1, mu.bit_length(), ok, len(ys)))
            break
        lam = lam * mu
        got = 0
        for j, t in enumerate(failing):
            y = int(X[j]) * lam % M
            if y > half:
                y -= M
            if abs(y) < thr:
                g = gcd(y, lam)
                fN[t] = (y // g, lam // g)
                got += 1
        log('LLL round %d: multiplier %d bits; %d of %d failing values now accepted; lambda %d bits' % (
            rnd + 1, mu.bit_length(), got, len(failing), lam.bit_length()))
        del R, X
    # check against the last prime
    bad = 0
    for v, rc in zip(fN, rcN.tolist()):
        if v is None or v[1] % chk == 0 or (v[0] * pow(v[1], -1, chk) - rc) % chk:
            bad += 1
    badD = sum(1 for v, rc in zip(fD, lastD.tolist()) if v[1] % chk == 0 or (v[0] * pow(v[1], -1, chk) - rc) % chk)
    log('check at %d: D mismatches %d, numerator failures %d; common denominator %d bits' % (chk, badD, bad,
                                                                                            lam.bit_length()))
    if bad or badD:
        print('RESULT: MORE PRIMES NEEDED (%d numerator and %d D coefficients not reconstructed or not checked)' % (bad, badD))
        sys.exit(3)
    yD = [n * (lam // d) for n, d in fD]
    yN = [n * (lam // d) for n, d in fN]
    del fD, fN
    g = 0
    for y in yD:
        g = gcd(g, y)
    for y in yN:
        g = gcd(g, y)
        if g == 1:
            break
    if yD[itop] < 0:
        g = -g
    maxbits = max(max(abs(y).bit_length() for y in yD), max(abs(y).bit_length() for y in yN)) - abs(g).bit_length() + 1
    log('integral form: content %d bits; max coefficient about %d bits' % (abs(g).bit_length(), maxbits))
    # write
    unk_rows = {}
    for t, fl in enumerate(fNidx.tolist()):
        k, ab = divmod(fl, Nsh[1] * Nsh[2])
        a, b = divmod(ab, Nsh[2])
        unk_rows.setdefault(k, []).append((a, b, t))
    hdr = dict(format='M59CERT v1', export_sha256=None, struct=os.path.basename(structf),
               struct_sha256=cl.sha256_file(structf), order=st['order'],
               vars=['k3v1', 'k3v2'][:0] + ['k3v1', 'k3v3', 'k4v2', 'k4v4', 'k5v1', 'k6v2', 'T2'], params=['h', 's'],
               top=list(topD), primes=primes, lam_bits=lam.bit_length(), modulus_bits=M.bit_length())
    try:
        Ssys = json.load(open(os.path.join(HERE, 'work', 'gen.json')))['source']
        hdr['export_sha256'] = Ssys.get('export_sha256')
    except Exception:
        pass
    hsh = hashlib.sha256()
    nterms = 0
    maxb = 0
    tmp = certf + '.tmp'
    with open(tmp, 'w') as f:
        f.write('#M59CERT ' + json.dumps(hdr, separators=(',', ':')) + '\n')

        def w(s):
            hsh.update(s.encode())
            f.write(s)
        Dl = sorted((int(pD[a][0]), int(pD[a][1]), yD[a] // g) for a in range(nD) if yD[a])
        w('D %d\n' % len(Dl))
        for a, b, v in Dl:
            w('%d %d %d\n' % (a, b, v))
            maxb = max(maxb, abs(v).bit_length())
        nunk = 0
        for k in sorted(unk_rows):
            terms = sorted((a, b, yN[t] // g) for a, b, t in unk_rows[k] if yN[t])
            if not terms:
                continue
            i, m = piv_unk[nzu[k]]
            w('U %d %s %d\n' % (i, ' '.join(str(x) for x in m), len(terms)))
            for a, b, v in terms:
                w('%d %d %d\n' % (a, b, v))
                maxb = max(maxb, abs(v).bit_length())
            nterms += len(terms)
            nunk += 1
        w('END\n')
    os.replace(tmp, certf)
    log('RESULT: certificate written: %s (%d bytes), content sha256 %s; D %d terms, numerators %d terms in %d unknowns, '
        'max coefficient %d bits' % (certf, os.path.getsize(certf), hsh.hexdigest(), len(Dl), nterms, nunk, maxb))


if __name__ == '__main__':
    main()
