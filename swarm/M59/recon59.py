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
    fN = np.flatnonzero(maskN.reshape(-1))
    nD, nN = len(pD), len(fN)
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
    if plain:
        Lden = 1
        for a in range(nD):
            q = cl.ratrec_int(int(XD[a]), M)
            if q is None:
                print('RESULT: MORE PRIMES NEEDED (plain rational reconstruction of D fails)')
                sys.exit(3)
            Lden = Lden * q[1] // gcd(Lden, q[1])
        lam = Lden
    else:
        lam = lll_multiplier([XD[a] for a in range(nD) if a != itop], M, lllk)
        if lam is None:
            print('RESULT: MORE PRIMES NEEDED (LLL gave no multiplier)')
            sys.exit(3)
    log('multiplier lambda: %d bits (%s)' % (lam.bit_length(), 'plain ratrec' if plain else 'LLL, k = %d' % lllk))

    def accept(X):
        Y = (X * lam) % M
        out = []
        for y in Y.tolist():
            y = int(y)
            if y > half:
                y -= M
            out.append(y if abs(y) < thr else None)
        return out
    yD = accept(XD)
    failD = sum(1 for y in yD if y is None)
    log('D: %d of %d coefficients accepted as y / lambda (|y| < M / 2^64)' % (nD - failD, nD))
    for rnd in range(4):
        pendD = [a for a, y in enumerate(yD) if y is None]
        if not pendD:
            break
        mu = lll_multiplier([XD[a] for a in pendD], M, min(len(pendD), max(lllk, 8)))
        if mu is None:
            break
        new = lam * mu // gcd(lam, mu)
        f = new // lam
        lam = new
        yD = [None if y is None else y * f for y in yD]
        for a in pendD:
            y = int(XD[a]) * lam % M
            if y > half:
                y -= M
            if abs(y) < thr:
                yD[a] = y
        log('D round %d: multiplier enlarged by %d bits; %d D coefficients pending' % (
            rnd + 1, f.bit_length(), sum(1 for y in yD if y is None)))
    failD = sum(1 for y in yD if y is None)
    if failD:
        print('RESULT: MORE PRIMES NEEDED (%d D coefficients)' % failD)
        sys.exit(3)
    lastD = RD[K - 1]
    del RD
    # numerators, chunked; residues gathered file by file.  A slot whose y = lam x mod M is not small keeps its CRT
    # value; afterwards the multiplier is enlarged by LLL on the failing values (extra denominators), the accepted
    # values are rescaled, and the failing ones are retried (at most 4 rounds).
    yN = [None] * nN
    pend = {}                                   # slot -> (X value, residue at the check prime)
    for c0 in range(0, nN, chunk):
        sl = fN[c0:c0 + chunk]
        R = np.zeros((K, len(sl)), dtype=np.int64)
        for k, r in enumerate(meta):
            Z = np.load(r['f'])
            R[k] = Z['N'].reshape(-1)[sl].astype(np.int64)
        X = crt_cols(R[:Ku], use)
        ys = accept(X)
        for t, y in enumerate(ys):
            if y is None:
                pend[c0 + t] = (int(X[t]), int(R[K - 1, t]))
            else:
                yN[c0 + t] = (y, int(R[K - 1, t]))
        del R, X
        log('numerator slots up to %d of %d: %d pending so far' % (c0 + len(sl), nN, len(pend)))
    rounds = 0
    while pend and rounds < 4:
        rounds += 1
        sample = [v[0] for v in list(pend.values())[:max(lllk, 8)]]
        mu = lll_multiplier(sample, M, len(sample))
        if mu is None:
            break
        new = lam * mu // gcd(lam, mu)
        f = new // lam
        gained = {}
        for slot, (Xv, rc) in pend.items():
            y = Xv * new % M
            if y > half:
                y -= M
            if abs(y) < thr:
                gained[slot] = (y, rc)
        if f == 1 or 2 * len(gained) < len(pend):
            log('round %d: LLL factor of %d bits would accept only %d of %d pending slots: not a common denominator; '
                'stop' % (rounds, f.bit_length(), len(gained), len(pend)))
            break
        lam = new
        yD = [y * f for y in yD]
        yN = [None if v is None else (v[0] * f, v[1]) for v in yN]
        for slot, v in gained.items():
            yN[slot] = v
            del pend[slot]
        log('round %d: multiplier enlarged by a factor of %d bits; %d slots still pending' % (rounds, f.bit_length(), len(pend)))
    fail = len(pend)
    il = pow(lam, -1, chk)
    for slot, v in enumerate(yN):
        if v is not None and (v[0] % chk) * il % chk != v[1] % chk:
            fail += 1
            yN[slot] = None
    yN = [None if v is None else v[0] for v in yN]
    badD = sum(1 for a, y in enumerate(yD) if (y % chk) * il % chk != int(lastD[a]) % chk)
    log('check at %d: D mismatches %d, numerator failures %d; multiplier %d bits' % (chk, badD, fail, lam.bit_length()))
    if fail or badD:
        print('RESULT: MORE PRIMES NEEDED (%d numerator and %d D coefficients not accepted or not checked)' % (fail, badD))
        sys.exit(3)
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
    for t, fl in enumerate(fN.tolist()):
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
