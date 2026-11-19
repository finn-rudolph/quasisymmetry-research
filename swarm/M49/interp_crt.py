"""M49 generator, steps G2 + G3: the numerators of the 5-variable kernel basis K5 (lex order) as polynomials over Q.
Entry (m, s):  Lam_s(m)(p) = N(p) / (g0^a (16 h0 + g0)^b), with a, b, the total degree n and the partial degrees of N
taken from runs/k5lex_meta.json (measured on lines; every fitted N is checked at held-out points).
G2 (per prime file of gen_points.py): solve for the coefficients of N on the support
   {h0^i g0^j s0^k: i <= DH, j <= DG, k <= DS, i + j + k <= DN, i + j + k = n mod 2}   (maxima over the entries of the
   parity class; --noparity: both parities, one class), from the first |support| points; check on the other points.
   Line mode (files written with gen_points.py --line): N restricted to the line is a polynomial in t, degree <= DN + 1.
G3: Chinese remaindering over all primes but the last, rational reconstruction of every coefficient, comparison with
   the last prime.
usage: interp_crt.py name1,name2,...,nameK out.json [--noparity] [--nmax N]
  --nmax N: only the entries whose numerator has total degree <= N (a partial certificate; small test of the 3d path).
writes runs/<out.json>: {mode, v, primes, free, entries: {"m,s": {a, b, coef: {"i,j,k" or "i": "num/den"}}}, stats}"""
import sys, os, json, time
from math import isqrt, gcd
import numpy as np
from flint import nmod_mat
import m49lib

R = m49lib.RUNS


def ratrec(r, M):
    bound = isqrt(M // 2)
    r0, r1, s0, s1 = M, r % M, 0, 1
    while r1 > bound:
        q = r0 // r1
        r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    if s1 == 0 or abs(s1) > bound:
        return None
    if s1 < 0:
        r1, s1 = -r1, -s1
    return (r1, s1) if gcd(r1, s1) == 1 else None


def powtab(x, n, P):
    out = [np.ones_like(x)]
    for _ in range(n):
        out.append(out[-1] * x % P)
    return np.array(out)                       # (n + 1) x npts


def main():
    argv = sys.argv[1:]
    nopar = '--noparity' in argv
    nmax = None
    if '--nmax' in argv:
        i = argv.index('--nmax')
        nmax = int(argv[i + 1])
        del argv[i:i + 2]
    argv = [a for a in argv if not a.startswith('--')]
    names, outname = argv[0].split(','), argv[1]
    meta = json.load(open(os.path.join(R, 'k5lex_meta.json')))
    keys = list(meta['entries'])
    ent = [meta['entries'][k] for k in keys]
    allpos = np.arange(len(keys))
    if nmax is not None:
        allpos = np.array([i for i, e in enumerate(ent) if e['n'] <= nmax])
        keys = [keys[i] for i in allpos]; ent = [ent[i] for i in allpos]
    a = np.array([e['a'] for e in ent]); b = np.array([e['b'] for e in ent]); n = np.array([e['n'] for e in ent])
    t0 = time.time()
    files = [np.load(os.path.join(R, nm + '.npz.out')) for nm in names]
    line = len(files[0]['v']) > 0
    assert all((len(f['v']) > 0) == line for f in files)
    assert all(int(f['stray']) == 0 and not f['chk'].any() for f in files), 'gen_points reported stray values or violations'
    cls = np.zeros(len(ent), dtype=int) if (line or nopar) else n % 2
    supp = {}
    for c in sorted(set(cls.tolist())):
        sel = [e for e, cc in zip(ent, cls) if cc == c]
        DN = max(e['n'] for e in sel)
        if line:
            supp[c] = [(i,) for i in range(DN + 2)]
        else:
            DH, DG, DS = max(e['dh'] for e in sel), max(e['dg'] for e in sel), max(e['ds'] for e in sel)
            supp[c] = [(i, j, k) for i in range(DH + 1) for j in range(DG + 1) for k in range(DS + 1)
                       if i + j + k <= DN and (nopar or (i + j + k) % 2 == c)]
    print('mode %s, %d prime files, %d entries, support sizes %s' % ('line' if line else '3d', len(files), len(ent), {c: len(u) for c, u in supp.items()}), flush=True)
    primes, coefs = [], []
    for f in files:
        P = int(f['P']); primes.append(P)
        pts = f['pts'].astype(np.int64); vals = f['vals'].astype(np.int64)[:, allpos]
        h, g, s = pts[:, 0], pts[:, 1], pts[:, 2]
        w = (16 * h + g) % P
        gp, wp = powtab(g, int(a.max()), P), powtab(w, int(b.max()), P)
        Y = vals * gp[a, :].T % P * wp[b, :].T % P                      # npts x E: values of the numerators
        X = [f['t'].astype(np.int64)] if line else [h, g, s]
        per = {}
        for c, U in supp.items():
            nu = len(U)
            assert len(pts) >= nu + 5, 'need more points: %d < %d + 5' % (len(pts), nu)
            V = np.ones((len(pts), nu), dtype=np.int64)
            for q, x in enumerate(X):
                pw = powtab(x, max(u[q] for u in U), P)
                V = V * pw[[u[q] for u in U], :].T % P
            ecols = np.nonzero(cls == c)[0]
            Vi = nmod_mat(V[:nu].tolist(), P).inv()
            Cm = Vi * nmod_mat(Y[:nu][:, ecols].tolist(), P)
            Cn = np.array([[int(x) for x in row] for row in Cm.table()], dtype=np.int64)     # nu x len(ecols)
            pred = np.array([[int(x) for x in row] for row in (nmod_mat(V[nu:].tolist(), P) * Cm).table()], dtype=np.int64)
            badc = int((pred != Y[nu:][:, ecols]).any(axis=0).sum())
            per[c] = (ecols, Cn)
            print('  P = %d class %d: %d unknowns, %d entries, %d check points, entries failing the check: %d   %.0fs'
                  % (P, c, nu, len(ecols), len(pts) - nu, badc, time.time() - t0), flush=True)
            assert badc == 0, 'support too small or wrong parity for some entries'
        coefs.append(per)
    # ---- G3
    use = primes[:-1] if len(primes) > 1 else primes
    M = 1
    for P in use:
        M *= P
    out = {}
    nco = nfail = 0
    hb = 0
    for c, U in supp.items():
        ecols = coefs[0][c][0]
        nz = np.zeros(coefs[0][c][1].shape, dtype=bool)
        for per in coefs:
            nz |= per[c][1] != 0
        for col, e in enumerate(ecols):
            cf = {}
            for r in np.nonzero(nz[:, col])[0]:
                x, m = 0, 1
                for P, per in zip(use, coefs):
                    rr = int(per[c][1][r, col])
                    x = x + m * ((rr - x) * pow(m, -1, P) % P)
                    m *= P
                q = ratrec(x, M)
                nco += 1
                good = q is not None
                if good and len(primes) > 1:
                    Pl = primes[-1]
                    good = q[1] % Pl != 0 and (q[0] * pow(q[1], -1, Pl) - int(coefs[-1][c][1][r, col])) % Pl == 0
                if not good:
                    nfail += 1
                    continue
                hb = max(hb, abs(q[0]).bit_length() + q[1].bit_length())
                cf[','.join(map(str, U[r]))] = '%d/%d' % q
            out[keys[e]] = {'a': int(a[e]), 'b': int(b[e]), 'coef': cf}
    stats = {'coefficients': nco, 'failed': nfail, 'max_bits_num_plus_den': hb, 'modulus_bits': M.bit_length(),
             'checked_against_prime': primes[-1] if len(primes) > 1 else None}
    print('G3: %d non-zero coefficients, %d failed (not reconstructed from %d primes or wrong at the check prime), max bits(num) + bits(den) = %d, modulus %d bits   %.0fs'
          % (nco, nfail, len(use), hb, M.bit_length(), time.time() - t0))
    json.dump({'mode': 'line' if line else '3d', 'v': [int(x) for x in files[0]['v']], 'primes': primes, 'free': meta['free'], 'nmax': nmax,
               'entries': out, 'stats': stats}, open(os.path.join(R, outname), 'w'))
    print('RESULT:', 'certificate written' if nfail == 0 else 'MORE PRIMES NEEDED (or an error)')


if __name__ == '__main__':
    main()
