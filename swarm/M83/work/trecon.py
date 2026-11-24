# Last updated 2026-11-24 10:15 by M83 (Claude Fable 5.2)
"""M83 (extension): Lemma G' (theorem.md Sec. 3) for J_k = I + theta^k of a toric chart on the line g0 = 6, over the
local rings of Spec Z_(p)[t], for all non-special t0 at once.
1. tfam.py at each prime (block-order msolve bases, guard inverse zg, variable order from M83_ORDER): the minimal
   elements (those without zg in the leading monomial).
2. Chinese remaindering + rational reconstruction to G in Q[t][chart variables, zg]; validation at hold-out primes.
3. Singular over Q(t): zg := 1/guard(t); (G'1) std(G) has the leading monomials of G; (G'2) every generator of J_k
   over Q reduces to 0 modulo G. The generators over Q: the rows reconstructed by recon_rows.py (one or two files of
   top pieces), transformed to the chart with the shifts of the FULL rows (read from the rows modulo a prime) and
   truncated modulo theta^k; their supports are compared with the truncated rows modulo a prime.
4. The leading coefficients of G in Q[t]: irreducible factors (special values); integer denominators (bad primes).
usage: trecon.py SCRATCH NAME SPEC k ROWS_Q.json[,ROWS_Q2.json] crtprimes(,) valprimes(,)"""
import sys, json, os, hashlib, pickle, subprocess
from fractions import Fraction
from math import isqrt, gcd
sys.path.insert(0, 'swarm/M83/work')
from chartlib import singular, toric_setup, toric_transform
scr, name, spec, k = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
rowfiles = sys.argv[5].split(','); crt = [int(x) for x in sys.argv[6].split(',')]; val = [int(x) for x in sys.argv[7].split(',')]
V, bd, A = toric_setup(spec)
dspec = dict(item.split('=', 1) for item in spec.split(';')); tv = dspec['th'].split('*') if 'th' in dspec else bd
B = {}
for q in crt + val:
    pk = os.path.join(scr, 'tfam_g6_%d_%s_k%d.pkl' % (q, name, k))
    if not os.path.exists(pk):
        subprocess.run([sys.executable, 'swarm/M83/work/tfam.py', os.path.join(scr, 'g6_N10_%d.json' % q), str(q), name, spec, str(k), scr, os.environ.get('M83_THREADS', '2'), os.environ.get('M83_FAM_TMO', '900')], capture_output=True, text=True)
    if not os.path.exists(pk):
        print('prime %d: no family basis (unfinished): dropped' % q, flush=True); continue
    B[q] = pickle.load(open(pk, 'rb'))
crt = [q for q in crt if q in B]; val = [q for q in val if q in B]
order = B[crt[0]]['order']; izg = order.index('zg'); nv = len(order)
assert all(B[q]['order'] == order for q in crt + val)
def sel(q): return {m: v for m, v in B[q]['mins'].items() if m[izg] == 0}
import collections
def struct(q): return tuple(sorted((m, v[0]) for m, v in sel(q).items()))
cnt = collections.Counter(struct(q) for q in crt + val); common = cnt.most_common(1)[0][0]
dev = [q for q in crt + val if struct(q) != common]
if dev: print('primes with another structure of the minimal elements (dropped; they are bad primes or the roots collide): %s' % dev, flush=True)
crt = [q for q in crt if q not in dev]; val = [q for q in val if q not in dev]
assert crt and val, 'no primes left'
keys = sorted(sel(crt[0]))
M = 1
for q in crt: M *= q
Bd = isqrt(M // 2)
def ratrec(a):
    r0, r1, s0, s1 = M, a % M, 0, 1
    while r1 > Bd:
        qq = r0 // r1; r0, r1, s0, s1 = r1, r0 - qq * r1, s1, s0 - qq * s1
    if s1 == 0 or abs(s1) > Bd: return None
    return (r1, s1) if s1 > 0 else (-r1, -s1)
G, bad, maxbits, dens = [], 0, 0, set()
for m in keys:
    supp = set()
    for q in crt: supp |= set(sel(q)[m][1])
    terms = []
    for e in sorted(supp):
        a, mm = 0, 1
        for q in crt:
            cc = sel(q)[m][1].get(e, 0); tt = (cc - a) * pow(mm, -1, q) % q; a, mm = a + mm * tt, mm * q
        rr = ratrec(a)
        if rr is None: bad += 1; continue
        num, den = rr; maxbits = max(maxbits, num.bit_length(), den.bit_length()); dens.add(den)
        for q in val:
            if den % q == 0 or (num * pow(den, -1, q) - sel(q)[m][1].get(e, 0)) % q: bad += 1; break
        terms.append((e, num, den))
    for q in val: bad += len(set(sel(q)[m][1]) - supp)
    G.append((m, terms))
print('toric chart %s, theta = %s, k = %d, order %s: minimal leading monomials (without zg) %d; reconstructed from %d primes (%d bits); largest numerator/denominator %d bits (bound %d); failures %d (must be 0)' %
      (name, '*'.join(tv), k, ','.join(order), len(keys), len(crt), M.bit_length(), maxbits, Bd.bit_length(), bad), flush=True)
if bad:
    print('RECONSTRUCTION FAILED (more primes needed): no verification run'); sys.exit(0)
L = 1
for d_ in dens: L = L * d_ // gcd(L, d_)
def smallfac(nn):
    f, i = {}, 2
    while i * i <= nn and i < 2 * 10**6:
        while nn % i == 0: f[i] = f.get(i, 0) + 1; nn //= i
        i += 1
    if nn > 1: f[nn] = 1
    return f
print('integer denominators of G: prime factors %s; divisible by 65521: %s, by 65519: %s' % (sorted(smallfac(L)), L % 65521 == 0, L % 65519 == 0))
# full rows modulo the first prime: guard polynomial, shifts (mins) and the supports of the truncated rows
q0 = crt[0]; S0 = json.load(open(os.path.join(scr, 'g6_N10_%d.json' % q0))); Gd = {}; rows0 = []
for p_ in S0['polys']:
    if p_['label'] == 'inv':
        for kk, e, cc in p_['terms']:
            if e[5] == 1: Gd[int(kk)] = (Gd.get(int(kk), 0) + int(cc)) % q0
        continue
    d = {}
    for kk, e, cc in p_['terms']:
        key = (int(kk), tuple(e[:5])); d[key] = (d.get(key, 0) + int(cc)) % q0
    rows0.append({a: v for a, v in d.items() if v})
gstr = '+'.join('(%d)*t^%d' % (cc if cc < q0 // 2 else cc - q0, kk) for kk, cc in Gd.items() if cc)
T0, mins = toric_transform(rows0, V, bd, A, k, tv, ret_mins=True)
# rows over Q: union of the files
RQ = None
for rf in rowfiles:
    Rf = json.load(open(rf))
    if RQ is None: RQ = [dict() for _ in Rf['rows']]
    for i, r in enumerate(Rf['rows']):
        for kk, e, co in r['terms']: RQ[i][(int(kk), tuple(e))] = Fraction(co)
TQ = toric_transform(RQ, V, bd, A, k, tv, mins=mins)
miss = sum(len(set(a) ^ set(b)) for a, b in zip(T0, TQ))
print('generators of J_k over Q: %d rows, %d terms; terms whose support differs from the rows modulo %d: %d (must be 0)' % (len(TQ), sum(len(r) for r in TQ), q0, miss), flush=True)
if miss:
    print('ROWS OVER Q INCOMPLETE for this truncation: no verification run'); sys.exit(0)
def pstr(terms):
    return '+'.join('(%d/%d)%s' % (num, den, ''.join('*%s^%d' % (n, a) for n, a in zip(order, e) if a)) for e, num, den in terms)
def qstr(r):
    return '+'.join('(%s)%s%s' % (c, '*t^%d' % key[0] if key[0] else '', ''.join('*%s^%d' % (n, a) for n, a in zip(V, key[1:]) if a)) for key, c in r.items())
code = ('ring r = (0, t), (%s), dp;\noption(redSB);\nnumber gq = %s;\npoly zgval = 1/gq;\nideal G0 = %s;\nideal G = subst(G0, zg, zgval);\n' % (','.join(order[:-1]), gstr, ',\n'.join(pstr(t_) for _, t_ in G)) +
        'int i; for (i = 1; i <= size(G); i++) { print("LC " + string(leadcoef(G[i]))); G[i] = G[i] / leadcoef(G[i]); }\n'
        'ideal G2 = std(G);\nprint("G1 sizes " + string(size(G)) + " " + string(size(G2)));\nideal L1 = lead(G); ideal L2 = lead(G2);\nattrib(L2, "isSB", 1);\nprint("G1 lead(G) in lead(std(G)): " + string(size(reduce(L1, L2)) == 0));\nideal L1s = std(L1);\nprint("G1 lead(std(G)) in lead(G): " + string(size(reduce(L2, L1s)) == 0));\n'
        'attrib(G, "isSB", 1);\nideal J = %s;\nJ = J, %s;\nideal N = reduce(J, G);\nprint("G2 generators of J_k not reducing to 0 modulo G: " + string(size(N)) + " of " + string(ncols(J)));\nprint("DIM " + string(dim(G2)) + " mult " + string(mult(G2)));\nquit;\n' % (',\n'.join(qstr(r) for r in TQ if r), '*'.join('%s^%d' % (b, k) for b in tv)))
out = singular(code, timeout=3000, mem_kb=5000000)
print('\n'.join(l for l in out.split('\n') if l.startswith('G1') or l.startswith('G2') or l.startswith('DIM')) or out[-1500:])
from sympy import symbols, Poly, factor_list, sympify, fraction, together
t = symbols('t'); facs = {}
for l in out.split('\n'):
    if l.startswith('LC '):
        ex = sympify(l[3:].strip().replace('^', '**'))
        if ex.is_number: continue
        num, den = fraction(together(ex))
        for part in (num, den):
            if part.is_number: continue
            for f, mlt in factor_list(part)[1]: facs[Poly(f, t)] = 1
print('irreducible factors over Q of the leading coefficients of G (numerators and denominators):')
for f in sorted(facs, key=lambda f: (f.degree(), str(f.as_expr()))):
    co = [int(x) for x in f.all_coeffs()]
    print('   %s%s' % (str(f.as_expr()), (' ; root %s' % (-sympify(co[1]) / co[0])) if f.degree() == 1 else ''))
s = sorted('*'.join('%s^%d' % (n, e) if e > 1 else n for n, e in zip(order, m) if e) for m in keys)
print('leading monomials of G: sha256 %s' % hashlib.sha256('\n'.join(s).encode()).hexdigest()[:16])
json.dump({'spec': spec, 'k': k, 'order': order, 'guard': gstr, 'G': [[list(m), [[list(e), num, den] for e, num, den in terms]] for m, terms in G]}, open(os.path.join(scr, 'GT_Q_%s_k%d.json' % (name, k)), 'w'))
