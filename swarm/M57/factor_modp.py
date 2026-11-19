# Last updated 2026-11-19 14:59 by M57
"""Irreducibility of the stripped denominator D' over Q via reduction: if D' mod P has the same total degree as D' and
is irreducible over F_P, then D' is irreducible over Q (a factorisation over Z would reduce to one over F_P with the same
degrees).  Factors D' mod each given prime (flint nmod_mpoly) and reports the factor degrees.
usage: factor_modp.py CERT.json P1 [P2 ...]"""
import sys, json, time
from flint import nmod_mpoly_ctx, Ordering
sys.set_int_max_str_digits(0)
cert = json.load(open(sys.argv[1]))
D = {(int(a), int(b)): int(c) for a, b, c in cert['D']}
va, vb = min(a for a, b in D), min(b for a, b in D)
D = {(a - va, b - vb): c for (a, b), c in D.items()}
d = max(a + b for a, b in D)
for P in map(int, sys.argv[2:]):
    ctx = nmod_mpoly_ctx.get(('h', 'g'), P, Ordering.lex)
    F = ctx.from_dict({k: c % P for k, c in D.items() if c % P})
    t = time.time()
    c, fac = F.factor()
    print('%s mod %d: total degree %d (over Q %d); factors (total degree, multiplicity): %s (%.1f s)' % (
        cert.get('order'), P, F.total_degree(), d, sorted([(f.total_degree(), e) for f, e in fac], reverse=True),
        time.time() - t), flush=True)
