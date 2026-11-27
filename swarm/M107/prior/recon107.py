"""M107 prior-art check: how large is a boundary unit's Groebner basis over Q? (the (T2f) input of Lemma G'', 2e47fe33)
Last updated 2026-11-26 22:45 by the prior-art check of M107 (Claude Opus 5.5)

usage: swarm/sw run M107 swarm/M107/prior/recon107.py COREQ.pkl --edge s --k 4 [--wk 3,2,4] [--gw 4] [--nprimes 12]
  COREQ.pkl: coreq107.py's core over Q. For each of --nprimes 31-bit primes q (from 2^31 - 1 down), the unit of
  unit107.py --edge (theta = that parameter, the other two ring variables, guard zg^gw * (their product) - 1, plus
  theta^(k+1); unknowns Kummer-weighted) is formed from the Q rows reduced mod q, and msolve (-g 2, exact linear
  algebra) gives the reduced DRL basis mod q. The leading monomials must agree at every prime. The coefficients are
  combined by CRT and rationally reconstructed after each prime; printed: how many coefficients reconstruct and agree
  with the previous step, their largest height (bits of numerator + denominator). When all are stable from one prime
  to the next, the basis over Q is (very probably) found: Lemma G'' then needs (G'1), (G'2) checked exactly over Q and
  (G'3) at the prime of the UNIT. A measurement of the size of the char-0 half (CLAIM level; nothing is verified here).
"""
import sys, os, pickle, argparse, time
from math import gcd, isqrt
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('--edge', default=''); ap.add_argument('--xinf', default=''); ap.add_argument('--chart', type=int, default=0); ap.add_argument('--k', type=int, required=True)
ap.add_argument('--wk', default='3,2,4'); ap.add_argument('--gw', type=int, default=4)
ap.add_argument('--nprimes', type=int, default=12); ap.add_argument('--timeout', type=float, default=300)
ap.add_argument('--cores', default='4-7'); ap.add_argument('--mem', type=float, default=2.0)
ap.add_argument('--out', default='swarm/M107/scratch/recon')
ap.add_argument('--save', default='')
A = ap.parse_args()
t0 = time.time()
os.makedirs(A.out, exist_ok=True)
D = pickle.load(open(A.core, 'rb'))
assert D['p'] == 0
names = list(D['names']); pars = list(D['params']); assert pars == ['h', 's', 'g1']
unk = [n for n in names if n not in pars]; nu = len(unk)
iu = [names.index(n) for n in unk]
wk = [int(x) for x in A.wk.split(',')]
ip = [names.index(q) for q in pars]
if A.edge:
    th = A.edge; oth = [q for q in pars if q != th]
    V = unk + oth + ['zg', th]
    io = [names.index(q) for q in oth]; it = names.index(th)
else:                                   # as unit107.py --xinf W --chart C: theta = tau
    th = 'tau'; W = [int(x) for x in A.xinf.split(',')]; cc = A.chart
    others = [j for j in range(nu) if j != cc]
    V = ['tau'] + ['y_' + unk[j] for j in others] + pars + ['zg']


def is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2; r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


primes = []
q = 2 ** 31 - 1
while len(primes) < A.nprimes:
    if is_prime(q):
        primes.append(q)
    q -= 2


def unit_polys_x(q):
    polys = []
    for P in D['polys']:
        Dg = max(sum(W[j] * m[iu[j]] for j in range(nu)) for m in P)
        out = {}
        for m, (num, den) in P.items():
            wd = sum(W[j] * m[iu[j]] for j in range(nu))
            key = (Dg - wd,) + tuple(m[iu[j]] * wk[j] for j in others) + tuple(m[i] for i in ip) + (0,)
            out[key] = (out.get(key, 0) + num * pow(den, -1, q)) % q
        out = {k_: v for k_, v in out.items() if v}
        if out:
            polys.append(out)
    z = (0,) * (1 + len(others))
    polys.append({z + (1, 1, 1, A.gw): 1, z + (0, 0, 0, 0): q - 1})
    polys.append({(A.k + 1,) + (0,) * (len(V) - 1): 1})
    return polys


def unit_polys(q):
    if not A.edge:
        return unit_polys_x(q)
    polys = []
    for P in D['polys']:
        out = {}
        for m, (num, den) in P.items():
            key = tuple(m[i] * wk[j] for j, i in enumerate(iu)) + tuple(m[i] for i in io) + (0, m[it])
            out[key] = (out.get(key, 0) + num * pow(den, -1, q)) % q
        out = {k_: v for k_, v in out.items() if v}
        if out:
            polys.append(out)
    z = (0,) * nu
    polys.append({z + (1, 1, A.gw, 0): 1, z + (0, 0, 0, 0): q - 1})
    polys.append({z + (0, 0, 0, A.k + 1): 1})
    return polys


def ratrec(a, M):
    """balanced rational reconstruction of a mod M with |num|, den <= sqrt(M/2); None if none."""
    B = isqrt(M // 2)
    r0, r1, s0, s1 = M, a % M, 0, 1
    while r1 > B:
        qq = r0 // r1
        r0, r1 = r1, r0 - qq * r1
        s0, s1 = s1, s0 - qq * s1
    if s1 == 0 or abs(s1) > B or gcd(r1, abs(s1)) != 1:
        return None
    if s1 < 0:
        r1, s1 = -r1, -s1
    return (r1, s1)


shape = None; crt = None; M = 1; prev = None
for n, q in enumerate(primes):
    path = os.path.join(A.out, 'unit_%s_k%d_q%d.ms' % (th, A.k, q))
    info = msolve.write_input(path, unit_polys(q), q, V, keep_unused=True)
    run = msolve.run_msolve(path, timeout=A.timeout, mode='g2', threads=4, cores=A.cores, max_rss_gb=A.mem)
    try:
        G = list(run.answer.basis)
    except msolve.NoAnswerError as e:
        print('q = %d: NO ANSWER (%s): unfinished' % (q, e), flush=True); sys.exit(3)
    polys = [msolve.parse_polynomial(g, V) for g in G]
    lms = []
    for P in polys:                       # msolve's reduced basis: leading monomial = first term in DRL; normalise
        lm = max(P, key=lambda m: (sum(m), tuple(-x for x in reversed(m))))
        inv = pow(P[lm] % q, -1, q)
        for m_ in P:
            P[m_] = P[m_] * inv % q
        lms.append(lm)
    sh = [sorted(P.keys()) for P in polys]
    if shape is None:
        shape = sh; crt = [dict(P) for P in polys]; M = q
        ncoef = sum(len(P) for P in polys)
        print('q = %d: %d elements, %d coefficients, msolve %s' % (q, len(polys), ncoef, run.summary()), flush=True)
        continue
    if sh != shape:
        print('q = %d: SHAPE DIFFERS (support or leading monomials): %d elements; skipped' % (q, len(polys)), flush=True)
        continue
    for P, C in zip(polys, crt):
        for m_, c in P.items():
            a = C[m_]
            # CRT: x = a mod M, x = c mod q
            t = (c - a) * pow(M, -1, q) % q
            C[m_] = a + M * t
    M *= q
    rec = {}
    nok = 0; hmax = 0
    for i, C in enumerate(crt):
        for m_, a in C.items():
            r = ratrec(a, M)
            if r is not None:
                nok += 1
                hmax = max(hmax, abs(r[0]).bit_length() + r[1].bit_length())
                rec[(i, m_)] = r
    stable = sum(1 for k_, v in rec.items() if prev is not None and prev.get(k_) == v)
    tot = sum(len(C) for C in crt)
    print('q = %d (%d primes, %d bits): reconstructed %d / %d, stable since the previous step %d, max height %d bits; '
          'msolve %.1f s %.2f GB' % (q, n + 1, M.bit_length(), nok, tot, stable, hmax, run.seconds or 0,
                                     (run.max_rss_kb or 0) / 1048576.0), flush=True)
    if prev is not None and stable == tot:
        print('ALL STABLE after %d primes (%d bits): basis over Q found (unverified); max height %d bits' % (
            n + 1, M.bit_length(), hmax), flush=True)
        if A.save:
            G = []
            for i, C in enumerate(crt):
                G.append({m_: rec[(i, m_)] for m_ in C})
            pickle.dump({'vars': V, 'basis': G, 'primes': primes[:n + 1], 'args': vars(A)}, open(A.save, 'wb'))
            print('saved the reconstructed basis to %s' % A.save, flush=True)
        break
    prev = rec
print('done %.0f s' % (time.time() - t0), flush=True)
