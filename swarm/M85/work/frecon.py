# Last updated 2026-11-24 13:51 by M85 (Claude Fable 5.2)
"""M85: (T2) of Corollary T in FAMILY FORM (theorem.md Sec. 1): p is a nonzerodivisor on Z_(p)[t, zg, x]/J_k at every
maximal ideal above p, by Lemma G' of M83 with Lambda = Z_(p) (fraction field Q) and t a ring VARIABLE.
   G := the FULL reduced Groebner basis of J_k = I + theta^k (+ zg g(t) - 1) in Q[x, zg, t] for the monomial order of
        the modular runs (block order (dp(x, zg), dp(t)) of swarm/M83/work/tfam.py, or degrevlex of work/ffam.py),
        reconstructed from msolve bases at the CRT primes (CRT + rational reconstruction), validated coefficient by
        coefficient at the hold-out primes (65521 first).
   (G'1) Singular over Q: std(G) has the leading ideal <LM(G)>;
   (G'2) Singular over Q: every generator of J_k (the exact rows over Q[t] in chart form, truncated modulo theta^k,
         theta^k, zg g(t) - 1) reduces to 0 modulo G;
   (G'3) at the hold-out prime q the msolve basis of J_k mod q has the leading monomials of G and equals G mod q
         (the validation), so LM(J_k mod q) = <LM(G)>; no denominator of G is divisible by q (else a failure).
Then (Lemma G') Z_(q)[t, zg, x]/J_k is Z_(q)-flat at EVERY maximal ideal above q: no exceptional residue class of t.
usage: frecon.py PKLDIR[,PKLDIR2] OUTDIR NAME SPEC k ROWS_Q.json SYSDIR crtprimes(,) valprimes(,) [prefix]
   prefix: pickle name prefix, 'tfam' (default, block order) or 'ffam' (degrevlex with t last)."""
import sys, json, os, hashlib, pickle, collections, time
from fractions import Fraction
from math import isqrt, gcd
sys.path.insert(0, 'swarm/M83/work')
from chartlib import singular, toric_setup, toric_transform
from qslib import msolve
pkd = sys.argv[1].split(','); outd, name, spec, k = sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
rowfile, sysdir = sys.argv[6], sys.argv[7]
crt = [int(x) for x in sys.argv[8].split(',')]; val = [int(x) for x in sys.argv[9].split(',')]
prefix = sys.argv[10] if len(sys.argv) > 10 else 'tfam'
V, bd, A = toric_setup(spec)
dspec = dict(item.split('=', 1) for item in spec.split(';')); tv = dspec['th'].split('*') if 'th' in dspec else bd
B = {}; order = None; mo = None
for q in crt + val:
    pk = None
    for d_ in pkd:
        c_ = os.path.join(d_, '%s_g6_%d_%s_k%d.pkl' % (prefix, q, name, k))
        if os.path.exists(c_): pk = c_; break
    if pk is None: continue
    d = pickle.load(open(pk, 'rb'))
    if order is None: order = d['order']; mo = d.get('mo', 'block')
    assert d['order'] == order and d.get('mo', 'block') == mo and d['spec'] == spec and d['k'] == k, pk
    nv = len(order)
    if mo == 'block':
        def key(e): return (sum(e[:nv - 1]), tuple(-x for x in reversed(e[:nv - 1])), e[nv - 1])
    else:
        def key(e): return (sum(e), tuple(-x for x in reversed(e)))
    els = {}
    for g in d['basis']:
        p_ = {e: int(c) % q for e, c in msolve.parse_polynomial(g, order).items()}
        lm = max(p_, key=key); assert p_[lm] == 1, 'not monic'
        els[lm] = p_
    B[q] = els
missing = [q for q in crt + val if q not in B]
if missing: print('primes without a basis (dropped): %s' % missing)
crt = [q for q in crt if q in B]; val = [q for q in val if q in B]
def struct(q): return tuple(sorted(B[q]))
cnt = collections.Counter(struct(q) for q in crt + val); common = cnt.most_common(1)[0][0]
dev = [q for q in crt + val if struct(q) != common]
ringord = '(dp(%d), dp(1))' % (nv - 1) if mo == 'block' else 'dp'
head = 'unit %s, theta = %s, k = %d, variables %s, order %s' % (name, '*'.join(tv), k, ','.join(order), ringord)
print('%s: %d primes; full basis %d elements; primes with another set of leading monomials (dropped): %s' % (head, len(B), len(common), dev), flush=True)
crt = [q for q in crt if q not in dev]; val = [q for q in val if q not in dev]
print('   hold-out primes with the common leading monomials: %s%s' % (val, '' if 65521 in val else '   ** 65521 IS NOT AMONG THEM: nothing is shown at 65521 **'))
assert crt and val
M = 1
for q in crt: M *= q
Bd = isqrt(M // 2)
def ratrec(a):
    r0, r1, s0, s1 = M, a % M, 0, 1
    while r1 > Bd:
        qq = r0 // r1; r0, r1, s0, s1 = r1, r0 - qq * r1, s1, s0 - qq * s1
    if s1 == 0 or abs(s1) > Bd: return None
    return (r1, s1) if s1 > 0 else (-r1, -s1)
G, bad, maxbits, dens, nterms = [], 0, 0, set(), 0
for lm in common:
    supp = set()
    for q in crt: supp |= set(B[q][lm])
    terms = []
    for e in sorted(supp):
        a, mm = 0, 1
        for q in crt:
            cc = B[q][lm].get(e, 0); tt = (cc - a) * pow(mm, -1, q) % q; a, mm = a + mm * tt, mm * q
        rr = ratrec(a); nterms += 1
        if rr is None: bad += 1; continue
        num, den = rr; maxbits = max(maxbits, num.bit_length(), den.bit_length()); dens.add(den)
        for q in val:
            if den % q == 0 or (num * pow(den, -1, q) - B[q][lm].get(e, 0)) % q: bad += 1; break
        terms.append((e, num, den))
    for q in val: bad += len(set(B[q][lm]) - supp)
    G.append((lm, terms))
print('   reconstructed over Q from %d primes (%d bits; bound %d bits): %d terms, largest numerator/denominator %d bits; failures %d (must be 0); validated at %s' %
      (len(crt), M.bit_length(), Bd.bit_length(), nterms, maxbits, bad, val), flush=True)
if bad:
    print('RECONSTRUCTION FAILED (more primes needed): no verification run; unfinished'); sys.exit(0)
L = 1
for d_ in dens: L = L * d_ // gcd(L, d_)
def smallfac(nn):
    f, i = {}, 2
    while i * i <= nn and i < 2 * 10**6:
        while nn % i == 0: f[i] = f.get(i, 0) + 1; nn //= i
        i += 1
    if nn > 1: f[nn] = 1
    return f
print('   denominators of G: prime factors %s; divisible by 65521: %s, by 65519: %s' % (sorted(smallfac(L)), L % 65521 == 0, L % 65519 == 0))
# generators of J_k over Q
q0 = crt[0]; S0 = json.load(open(os.path.join(sysdir, 'g6_N10_%d.json' % q0))); rows0 = []
for p_ in S0['polys']:
    if p_['label'] == 'inv': continue
    d = {}
    for kk, e, cc in p_['terms']:
        key_ = (int(kk), tuple(e[:5])); d[key_] = (d.get(key_, 0) + int(cc)) % q0
    rows0.append({a: v for a, v in d.items() if v})
T0, mins = toric_transform(rows0, V, bd, A, k, tv, ret_mins=True)
Rf = json.load(open(rowfile)); RQ = [dict() for _ in Rf['rows']]
for i, r in enumerate(Rf['rows']):
    for kk, e, co in r['terms']: RQ[i][(int(kk), tuple(e))] = Fraction(co)
TQ = toric_transform(RQ, V, bd, A, k, tv, mins=mins)
miss = sum(len(set(a) ^ set(b)) for a, b in zip(T0, TQ))
print('   generators of J_k over Q: %d rows, %d terms; terms whose support differs from the rows modulo %d: %d (must be 0); guard g = 8t^2 + 6t' % (len(TQ), sum(len(r) for r in TQ), q0, miss), flush=True)
if miss:
    print('ROWS OVER Q INCOMPLETE for this truncation: no verification run'); sys.exit(0)
def pstr(terms):
    return '+'.join('(%d/%d)%s' % (num, den, ''.join('*%s^%d' % (n, a) for n, a in zip(order, e) if a)) for e, num, den in terms)
def qstr(r):
    return '+'.join('(%s)%s%s' % (c, '*t^%d' % key_[0] if key_[0] else '', ''.join('*%s^%d' % (n, a) for n, a in zip(V, key_[1:]) if a)) for key_, c in r.items())
gens = [qstr(r) for r in TQ if r] + ['*'.join('%s^%d' % (b, k) for b in tv), 'zg*(8*t^2+6*t)-1']
gstr = ',\n'.join(pstr(t_) for _, t_ in G)
json.dump({'spec': spec, 'k': k, 'order': order, 'mo': mo, 'G': [[list(m), [[list(e), str(num), str(den)] for e, num, den in terms]] for m, terms in G]},
          open(os.path.join(outd, 'GF_Q_%s_k%d_%s.json' % (name, k, mo)), 'w'))
print('   G: sha256 %s (of the Singular string)' % hashlib.sha256(gstr.encode()).hexdigest()[:16], flush=True)
t0 = time.time()
code = ('ring r = 0, (%s), %s;\nideal G = %s;\nint i; int mon = 1; for (i = 1; i <= ncols(G); i++) { if (leadcoef(G[i]) != 1) { mon = 0; } }\nprint("G0 all leading coefficients 1: " + string(mon));\n' % (','.join(order), ringord, gstr) +
        'ideal J = %s;\nattrib(G, "isSB", 1);\nideal N = reduce(J, G);\nprint("G2 generators of J_k not reducing to 0 modulo G: " + string(size(N)) + " of " + string(ncols(J)));\n' % ',\n'.join(gens) +
        'attrib(G, "isSB", 0);\nideal G2 = std(G);\nprint("G1 sizes " + string(size(G)) + " " + string(size(G2)));\nideal L1 = lead(G); ideal L2 = lead(G2);\nattrib(L2, "isSB", 1);\nprint("G1 lead(G) in lead(std(G)): " + string(size(reduce(L1, L2)) == 0));\nideal L1s = std(L1);\nprint("G1 lead(std(G)) in lead(G): " + string(size(reduce(L2, L1s)) == 0));\n'
        'print("DIM " + string(dim(G2)) + " mult " + string(mult(G2)));\nquit;\n')
out = singular(code, timeout=float(os.environ.get('M85_SING_TMO', 3000)), mem_kb=int(os.environ.get('M85_SING_KB', 5000000)))
keep = [l for l in out.split('\n') if l.startswith(('G0', 'G1', 'G2', 'DIM'))]
print('   Singular over Q (%.0f s):\n      %s' % (time.time() - t0, '\n      '.join(keep) if keep else out[-1500:]), flush=True)
ok = ('G0 all leading coefficients 1: 1' in out and 'G2 generators of J_k not reducing to 0 modulo G: 0 of' in out and 'G1 lead(G) in lead(std(G)): 1' in out and 'G1 lead(std(G)) in lead(G): 1' in out)
# second engine for (G'3) at 65521 and 65519, in Singular alone (no msolve output is trusted here):
#   S := std(J_k mod q) for degrevlex (Singular); Gq := G mod q.
#   (a) reduce(Gq, S) = 0: Gq lies in J_k mod q;  (b) in the ring of G's order: std(Gq) has the leading ideal of Gq
#   (Gq is a Groebner basis);  (c) reduce(J_k mod q, Gq) = 0.  Then (Gq) = J_k mod q and LM(J_k mod q) = <LM(G)>.
g3 = {}
if os.environ.get('M85_G3_SING', '1') == '1' and ok:
    for q in [v_ for v_ in val if v_ in (65521, 65519)]:
        def pmod(r):
            return '+'.join('%d%s%s' % (int(c.numerator) * pow(int(c.denominator), -1, q) % q, '*t^%d' % key_[0] if key_[0] else '', ''.join('*%s^%d' % (n, a) for n, a in zip(V, key_[1:]) if a)) for key_, c in r.items() if int(c.numerator) % q)
        gq = ',\n'.join('+'.join('%d%s' % (num * pow(den, -1, q) % q, ''.join('*%s^%d' % (n, a) for n, a in zip(order, e) if a)) for e, num, den in terms if num % q) for _, terms in G)
        jq = '%s, %s, zg*(8*t^2+6*t)-1' % (',\n'.join(pmod(r) for r in TQ if r), '*'.join('%s^%d' % (b, k) for b in tv))
        code = ('ring r1 = %d, (%s), dp;\nideal J = %s;\nideal S = std(J);\nideal Gq = %s;\nprint("G3a " + string(size(reduce(Gq, S))) + " of " + string(ncols(Gq)));\n' % (q, ','.join(order), jq, gq) +
                'ring r2 = %d, (%s), %s;\nideal Gq = imap(r1, Gq); ideal J = imap(r1, J);\nideal G2 = std(Gq);\nideal L1 = lead(Gq); ideal L2 = lead(G2); attrib(L2, "isSB", 1); ideal L1s = std(L1);\n' % (q, ','.join(order), ringord) +
                'print("G3b " + string(size(reduce(L1, L2)) == 0) + " " + string(size(reduce(L2, L1s)) == 0));\nattrib(Gq, "isSB", 1);\nprint("G3c " + string(size(reduce(J, Gq))) + " of " + string(ncols(J)));\nquit;\n')
        t0 = time.time()
        try:
            out3 = singular(code, timeout=float(os.environ.get('M85_G3_TMO', 900)), mem_kb=int(os.environ.get('M85_SING_KB', 5000000)))
        except Exception as ex:
            out3 = 'no answer (%s)' % type(ex).__name__
        k3 = {l.split()[0]: l for l in out3.split('\n') if l.startswith('G3')}
        g3[q] = ('G3a 0 of' in k3.get('G3a', '') and k3.get('G3b', '') == 'G3b 1 1' and 'G3c 0 of' in k3.get('G3c', ''))
        print("      (G'3) at %d by Singular alone: G mod q in J_k mod q: %s; G mod q is a Groebner basis: %s; J_k mod q in (G mod q): %s; (%.0f s)%s" %
              (q, k3.get('G3a', '?')[4:] + ' not reducing to 0' if 'G3a' in k3 else 'no answer', k3.get('G3b', 'no answer')[4:], k3.get('G3c', '?')[4:] + ' not reducing to 0' if 'G3c' in k3 else 'no answer', time.time() - t0,
               '' if g3[q] else '   ** not confirmed by the second engine: %s **' % out3[-200:].replace('\n', ' | ')), flush=True)
print('FRECON %s k=%d: %s' % (name, k, ('(T2) in family form HOLDS at %s: Z_(q)[t, zg, x]/J_%d has no q-torsion at any maximal ideal above q (no exceptional residue class)' % (' and '.join(str(v_) for v_ in val if v_ < 10**6), k)) if ok else 'NOT verified (see the lines above)'))
