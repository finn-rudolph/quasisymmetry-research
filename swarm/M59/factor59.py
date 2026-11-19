# Last updated 2026-11-19 18:30 by M59
"""factor59.py: factorisation pattern of the stripped denominator D'' (monomial content and C7 removed) mod primes
(flint nmod_mpoly; a factorisation over Z with factors of total degrees d_i reduces to one mod p with the same
degrees, so an irreducible D'' mod p of full degree is irreducible over Q), and optionally over Z (--Z, flint
fmpz_mpoly; may be slow).  usage: factor59.py CERT.txt P1 [P2 ...] [--Z]"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flint import nmod_mpoly_ctx, fmpz_mpoly_ctx, Ordering
import lemmac59 as L

sys.set_int_max_str_digits(0)
D, order = L.load_D(sys.argv[1])
S, c, m = L.strip(D)
d = max(a + b for a, b in S)
for P in [int(x) for x in sys.argv[2:] if x.isdigit()]:
    ctx = nmod_mpoly_ctx.get(('h', 's'), P, Ordering.lex)
    F = ctx.from_dict({k: v % P for k, v in S.items() if v % P})
    t = time.time()
    cc, fac = F.factor()
    print('%s mod %d: total degree %d (over Q %d); factors (total degree, multiplicity): %s (%.1f s)' % (
        order, P, F.total_degree(), d, sorted([(f.total_degree(), e) for f, e in fac], reverse=True), time.time() - t),
        flush=True)
if '--Z' in sys.argv:
    ctx = fmpz_mpoly_ctx.get(('h', 's'), Ordering.lex)
    F = ctx.from_dict(S)
    t = time.time()
    cc, fac = F.factor()
    print('%s over Z: content %d bits; factors (total degree, multiplicity): %s (%.1f s)' % (
        order, abs(int(cc)).bit_length(), sorted([(f.total_degree(), e) for f, e in fac], reverse=True), time.time() - t),
        flush=True)
