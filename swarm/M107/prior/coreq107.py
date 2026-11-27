"""M107 prior-art check: M48's model-J stage-10 core of (AX0)(i) built OVER Q (the exact rows every lift needs).
Last updated 2026-11-26 22:35 by the prior-art check of M107 (Claude Opus 5.5)

usage: swarm/sw run M107 swarm/M107/prior/coreq107.py --out FILE.pkl [--check swarm/M107/scratch/core_65521.pkl]
X29's exporter supports characteristic 0 (fmpq_mpoly); j48.build_raw passes the prime through, and j48.eliminate is
generic except strip_par_content (monic via the inverse mod p), which is replaced here by the same operation over Q
(divide by the parameter-monomial content, make the leading coefficient 1). The pivot sequence is printed and
compared with the mod-p build's. --check: reduce every Q row modulo the check pickle's prime and compare with the
mod-p core row by row (as sets of normalised polynomials). Prints coefficient heights and the primes of the
denominators (factored up to 10^6).
"""
import argparse, os, pickle, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT); os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M48'))
from flint import fmpq, fmpz
import j48


def strip_par_content_q(f, C, pset):
    if not f:
        return f, None
    tc = f.term_content()
    e = list(tc.monoms()[0])
    pe = tuple(v if j in pset else 0 for j, v in enumerate(e))
    if any(pe):
        f = f / C.from_dict({pe: 1})
    lc = f.leading_coefficient()
    if lc != 1:
        f = f * (1 / lc)
    return f, (pe if any(pe) else None)


j48.strip_par_content = strip_par_content_q

ap = argparse.ArgumentParser()
ap.add_argument('--out', required=True)
ap.add_argument('--check', default='')
ap.add_argument('--stage', type=int, default=10)
A = ap.parse_args()
t0 = time.time()
Cr, names, eqs, par_idx, info = j48.build_raw(A.stage, 'sym', 'sym', 0, quiet=True)
print('raw over Q: %d eqs, %d terms, %.0f s, RSS %d MB' % (len(eqs), sum(len(e) for e in eqs), time.time() - t0,
                                                          j48.rss_mb()), flush=True)
core, pivots, guards, nonmono = j48.eliminate(eqs, Cr, names, par_idx, order='top', verbose=False, t0=t0)
assert not nonmono, nonmono
used = j48.active(core, names)
pars = [names[j] for j in par_idx if names[j] in used]
order = [n for n in used if n not in pars] + pars
pset = {names.index(n) for n in pars}
core = j48.dedupe([strip_par_content_q(f, Cr, pset)[0] for f in core])
pos = [names.index(n) for n in order]
rows = []
for f in core:
    d = {}
    for m, c in f.to_dict().items():
        assert all(m[j] == 0 for j in range(len(names)) if j not in pos)
        d[tuple(m[j] for j in pos)] = c
    rows.append(d)
print('core over Q: %d rows, guards %s, %.0f s, RSS %d MB' % (len(rows), guards, time.time() - t0, j48.rss_mb()),
      flush=True)
print('pivots: %s' % [(a, b) for a, b, c in pivots])
nb, db = 0, 0
for d in rows:
    for c in d.values():
        nb = max(nb, int(abs(c.p)).bit_length()); db = max(db, int(c.q).bit_length())
print('heights: numerators <= %d bits, denominators <= %d bits' % (nb, db))
L = 1
for d in rows:
    for c in d.values():
        q = int(c.q)
        from math import gcd
        L = L * q // gcd(L, q)
sieve = bytearray([1]) * 10 ** 6
sieve[0:2] = b'\x00\x00'
for i in range(2, 1000):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
small = [q for q in range(2, 10 ** 6) if sieve[q] and L % q == 0]
rest = L
for q in small:
    while rest % q == 0:
        rest //= q
print('lcm of denominators: %d bits; primes < 10^6 dividing it: %s; cofactor %s' % (
    L.bit_length(), small, 'none' if rest == 1 else '%d bits' % rest.bit_length()))
for i, d in enumerate(rows):
    print('row %2d: %6d terms, max numerator %d bits' % (i, len(d), max(int(abs(c.p)).bit_length() for c in d.values())))
pickle.dump({'p': 0, 'names': order, 'params': pars, 'polys': [{m: (int(c.p), int(c.q)) for m, c in d.items()}
                                                                for d in rows],
             'pivots': pivots, 'guards': guards}, open(A.out, 'wb'))
if A.check:
    Dp = pickle.load(open(A.check, 'rb'))
    p = Dp['p']
    assert list(Dp['names']) == order, (Dp['names'], order)
    def red(d):
        out = {m: (num % p) * pow(den % p, -1, p) % p for m, (num, den) in d.items()}
        out = {m: v for m, v in out.items() if v}
        lm = max(out)                       # normalise: any fixed monomial; use the largest exponent tuple
        inv = pow(out[lm], -1, p)
        return frozenset((m, v * inv % p) for m, v in out.items())
    Q = {red({m: (int(c.p), int(c.q)) for m, c in d.items()}) for d in rows}
    P = set()
    for d in Dp['polys']:
        out = {m: int(c) % p for m, c in d.items() if int(c) % p}
        lm = max(out); inv = pow(out[lm], -1, p)
        P.add(frozenset((m, v * inv % p) for m, v in out.items()))
    print('check against %s (p = %d): Q rows reduced %d, mod-p rows %d, equal as sets: %s' % (
        A.check, p, len(Q), len(P), Q == P))
print('done %.0f s' % (time.time() - t0))
