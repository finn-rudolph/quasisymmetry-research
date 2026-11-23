# Last updated 2026-11-23 05:18 by the cluster-result checker of X41 (Claude Opus 5.5)
"""Independently written modular cross-check of X41's RUR (rational_rur.md), for the cluster-result check of
X41/rur_exact_source_rerun. Shares no code with swarm/X41/rur_exact_source.py, rur_P_irreducibility.py or qslib:
own reading of the gzip JSON bundles and of the .ms source (sympy), own substitution, python-flint nmod_poly only.

(1) Source identities mod q: for random 62-bit primes q, in F_q[t]/(P) with X = L NX / P', Y = L NY / P',
    H = L NH / P' (L = lc(P), i.e. X = NX / p', p = P/L), each of the four source polynomials f(a2v, a3v, h0, g0) of
    cluster/inputs/regular11_p0.ms, with a2v = X g, a3v = Y g, h0 = H g, g^2 = t, equals g^parity * F(t); F must be 0.
    Zero at several random q is a CLAIM-level check of the exact identities (a cross-check of the evaluator).
(2) Irreducibility (exact): factor P mod small primes q (q not dividing lc(P), P squarefree mod q); the degrees a
    rational factor could have lie in the intersection of the subset sums of the factor degrees; {0, 806} proves P
    irreducible over Q (P primitive). Same for P(g^2) (degree 1612; {0, 1612}).
usage: python -B swarm/X41/review/rur_modq_check.py [n_primes=6]   (from the repository root)"""
import gzip, hashlib, json, random, sys, time
from fractions import Fraction
import sympy as sp
from flint import nmod_poly, fmpz_poly

T0 = time.time()
R = 'swarm/X41/runs/'
Pc = [int(c) for c in json.loads(gzip.open(R + 'rur_candidate_P.json.gz').read())['primitive_integer_coefficients']]
L = Pc[-1]
def bundle(path):
    d = json.loads(gzip.open(path).read())
    if 'serialized_json_parts' not in d:
        return d
    raw = b''
    for part in d['serialized_json_parts']:                # split bundle: parts hashed in the index file
        payload = open(R + part['file'], 'rb').read()
        assert hashlib.sha256(payload).hexdigest() == part['sha256']
        raw += gzip.decompress(payload)
    assert hashlib.sha256(raw).hexdigest() == d['serialized_sha256']
    return json.loads(raw)

N = {}
for nm in ('NX', 'NY', 'NH'):
    d = bundle(R + 'rur_smooth_%s_k1024.json.gz' % nm)
    N[nm] = [Fraction(c['value']) for c in d['coefficient_candidates']]
print('P degree %d, lc bits %d; NX, NY, NH lengths %s' % (len(Pc) - 1, L.bit_length(), [len(N[k]) for k in N]))

lines = open('swarm/X41/cluster/inputs/regular11_p0.ms').read().split('\n')
names = [v.strip() for v in lines[0].split(',')]
assert names == ['zinv', 'a2v', 'a3v', 'h0', 'g0'] and lines[1].strip() == '0', (names, lines[1])
body = ''.join(lines[2:]).replace('\n', '')
syms = sp.symbols(names)
polys = [sp.Poly(sp.sympify(s, locals=dict(zip(names, syms))), *syms) for s in body.split(',') if s.strip()]
print('source: %d polynomials; first four terms %s' % (len(polys), [len(f.terms()) for f in polys[:4]]))
rows = []
for f in polys[:4]:
    terms = f.terms()
    par = {sum(m) % 2 for m, c in terms}
    assert len(par) == 1 and all(m[0] == 0 for m, c in terms)
    rows.append((par.pop(), [(m, Fraction(int(c.p), int(c.q))) for m, c in terms]))

def check_q(q):
    if L % q == 0:
        return None
    for v in N.values():
        if any(c.denominator % q == 0 for c in v):
            return None
    P = nmod_poly(Pc, q)
    dP = P.derivative()
    g, s, _ = dP.xgcd(P)                       # s dP + _ P = g
    if g.degree() != 0:
        return None
    inv = s * nmod_poly([pow(int(g[0]), -1, q)], q)
    def red(fr):
        return nmod_poly([c.numerator * pow(c.denominator, -1, q) % q for c in fr], q)
    X, Y, H = [((red(N[k]) * (L % q)) * inv) % P for k in ('NX', 'NY', 'NH')]
    tq = nmod_poly([0, 1], q)
    out = []
    for parity, terms in rows:
        pw = {}
        def power(base, key, e):
            if (key, e) not in pw:
                pw[key, e] = pow(base, e, P) if e else nmod_poly([1], q)   # pow with modulus
            return pw[key, e]
        acc = nmod_poly([], q)
        for (ez, e2, e3, eh, eg), c in terms:
            s_ = e2 + e3 + eh + eg
            term = power(X, 'X', e2) * power(Y, 'Y', e3) % P
            term = term * power(H, 'H', eh) % P
            term = term * power(tq, 't', (s_ - parity) // 2) % P
            acc += term * (c.numerator * pow(c.denominator, -1, q) % q)
        out.append((acc % P).is_zero())
    # control: perturb X by 1 and check the first row is no longer zero
    Xb = X + 1
    parity, terms = rows[0]
    acc = nmod_poly([], q)
    for (ez, e2, e3, eh, eg), c in terms:
        s_ = e2 + e3 + eh + eg
        term = pow(Xb, e2, P) * pow(Y, e3, P) % P * pow(H, eh, P) % P * pow(tq, (s_ - parity) // 2, P) % P
        acc += term * (c.numerator * pow(c.denominator, -1, q) % q)
    return out, not (acc % P).is_zero()

nq = int(sys.argv[1]) if len(sys.argv) > 1 else 6
rng = random.Random(20261123)
done = 0
while done < nq:
    q = int(sp.nextprime(rng.randrange(2 ** 61, 2 ** 62)))
    r = check_q(q)
    if r is None:
        print('q = %d: skipped (bad reduction)' % q)
        continue
    done += 1
    print('q = %d: source rows 0-3 vanish mod (q, P): %s; control (X + 1) rejected: %s' % (q, r[0], r[1]), flush=True)

def degset(degs):
    s = {0}
    for d in degs:
        s |= {x + d for x in s}
    return s

def irreducible(coeffs, label, max_q=400):
    n = len(coeffs) - 1
    poss = set(range(n + 1))
    used = []
    q = 2
    while q < max_q and poss != {0, n}:
        q = int(sp.nextprime(q))
        if coeffs[-1] % q == 0:
            continue
        f = nmod_poly(coeffs, q)
        if f.gcd(f.derivative()).degree() != 0:
            continue
        c, fac = f.factor()
        degs = []
        for g, e in fac:
            assert e == 1
            degs.append(g.degree())
        assert sum(degs) == n
        poss &= degset(degs)
        used.append((q, sorted(degs)))
    print('%s (degree %d): possible degrees of a rational factor after %d primes: %s' % (
        label, n, len(used), sorted(poss) if len(poss) < 20 else '%d values' % len(poss)))
    for q, degs in used:
        print('   mod %d: %s' % (q, degs))
    return poss == {0, n}

assert fmpz_poly(Pc).content() == 1
ok1 = irreducible(Pc, 'P')
Pg = []
for c in Pc:
    Pg += [c, 0]
Pg = Pg[:-1]                                   # P(g^2)
ok2 = irreducible(Pg, 'P(g^2)')
print('P irreducible over Q: %s; P(g^2) irreducible over Q: %s; %.1f s' % (ok1, ok2, time.time() - T0))
