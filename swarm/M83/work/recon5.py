# Last updated 2026-11-23 21:50 by M83 (Claude Fable 5.2)
"""M83 (extension): Lemma G' (theorem.md Sec. 3) for the order-k boundary ideal J_k of the chart cv (weights w, five
jet unknowns, mu-cover if w_c > 1) on the line g0 = 6, over the local rings of Spec Z_(p)[t], for all non-special t0.
1. fam5.py at each prime (block-order msolve bases with the guard inverse zg); the minimal elements.
2. Chinese remaindering + rational reconstruction to G in Q[t][y, zg, tau]; validation at hold-out primes.
3. Singular over Q(t): zg := 1/G_guard(t); (G'1) std(G) has the leading monomials of G; (G'2) every generator of J_k
   over Q (rows of recon_rows.py, K >= k top pieces) reduces to 0 modulo G.
4. The leading coefficients of G in Q[t]: irreducible factors (special values), integer denominators (bad primes).
usage: recon5.py SCRATCH ROWS_Q.json w(5) chartvar k crtprimes(,) valprimes(,)"""
import sys, json, os, hashlib, pickle, subprocess
from math import isqrt, gcd
sys.path.insert(0, 'swarm/M83/work')
from chartlib import singular
scr, rowsq = sys.argv[1], sys.argv[2]; w = [int(x) for x in sys.argv[3].split(',')]; cv = sys.argv[4]; k = int(sys.argv[5])
crt = [int(x) for x in sys.argv[6].split(',')]; val = [int(x) for x in sys.argv[7].split(',')]
names = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']; c = names.index(cv)
B = {}
for q in crt + val:
    pk = os.path.join(scr, 'fam5_g6_%d_%s_k%d.pkl' % (q, cv, k))
    if not os.path.exists(pk):
        subprocess.run([sys.executable, 'swarm/M83/work/fam5.py', os.path.join(scr, 'g6_N10_%d.json' % q), str(q), sys.argv[3], cv, str(k), scr, os.environ.get('M83_THREADS', '2'), '600'], capture_output=True, text=True)
    B[q] = pickle.load(open(pk, 'rb'))
order = B[crt[0]]['order']; izg = order.index('zg'); nv = len(order)
def sel(q):
    return {m: v for m, v in B[q]['mins'].items() if m[izg] == 0}
keys = sorted(sel(crt[0]))
assert all(sorted(sel(q)) == keys and all(sel(q)[m][0] == sel(crt[0])[m][0] for m in keys) for q in crt + val), 'structure differs between primes'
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
print('chart %s, k = %d: minimal leading monomials (without zg) %d; reconstructed from %d primes (%d bits); largest numerator/denominator %d bits (bound %d); failures %d (must be 0)' % (cv, k, len(keys), len(crt), M.bit_length(), maxbits, Bd.bit_length(), bad), flush=True)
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
# guard polynomial over Q (small integer coefficients) from the inverse row at the first prime
S0 = json.load(open(os.path.join(scr, 'g6_N10_%d.json' % crt[0]))); q0 = crt[0]; Gd = {}
for p_ in S0['polys']:
    if p_['label'] == 'inv':
        for kk, e, cc in p_['terms']:
            if e[5] == 1: Gd[int(kk)] = (Gd.get(int(kk), 0) + int(cc)) % q0
gstr = '+'.join('(%d)*t^%d' % (cc if cc < q0 // 2 else cc - q0, kk) for kk, cc in Gd.items() if cc)
def pstr(terms):
    return '+'.join('(%d/%d)%s' % (num, den, ''.join('*%s^%d' % (n, a) for n, a in zip(order, e) if a)) for e, num, den in terms)
R = json.load(open(rowsq)); ww = R['w']; assert ww == w and R['K'] >= k
yv = ['y_' + n for i, n in enumerate(names) if i != c]
J = []
for r in R['rows']:
    D = r['D']; tt = []
    for kk, e, co in r['terms']:
        i = D - sum(a * b for a, b in zip(ww, e))
        if i >= k: continue
        tt.append('(%s)%s%s%s' % (co, '*t^%d' % kk if kk else '', '*tau^%d' % i if i else '', ''.join('*y_%s^%d' % (n, a) for j, (n, a) in enumerate(zip(names, e)) if j != c and a)))
    J.append('+'.join(tt))
code = ('ring r = (0, t), (%s), dp;\noption(redSB);\nnumber gq = %s;\npoly zgval = 1/gq;\nideal G0 = %s;\nideal G = subst(G0, zg, zgval);\n' % (','.join(order[:-1]), gstr, ',\n'.join(pstr(t_) for _, t_ in G)) +
        'int i; for (i = 1; i <= size(G); i++) { print("LC " + string(leadcoef(G[i]))); G[i] = G[i] / leadcoef(G[i]); }\n'
        'ideal G2 = std(G);\nprint("G1 sizes " + string(size(G)) + " " + string(size(G2)));\nideal L1 = lead(G); ideal L2 = lead(G2);\nattrib(L2, "isSB", 1);\nprint("G1 lead(G) in lead(std(G)): " + string(size(reduce(L1, L2)) == 0));\nideal L1s = std(L1);\nprint("G1 lead(std(G)) in lead(G): " + string(size(reduce(L2, L1s)) == 0));\n'
        'attrib(G, "isSB", 1);\nideal J = %s;\nJ = J, tau^%d;\nideal N = reduce(J, G);\nprint("G2 generators of J_k not reducing to 0 modulo G: " + string(size(N)) + " of " + string(ncols(J)));\nprint("DIM " + string(dim(G2)) + " mult " + string(mult(G2)));\nquit;\n' % (',\n'.join(J), k))
out = singular(code, timeout=1500, mem_kb=4000000)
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
    print('   %s%s' % (f.as_expr(), (' ; root %s' % (-sympify(co[1]) / co[0])) if f.degree() == 1 else ''))
s = sorted('*'.join('%s^%d' % (n, e) if e > 1 else n for n, e in zip(order, m) if e) for m in keys)
print('leading monomials of G: sha256 %s' % hashlib.sha256('\n'.join(s).encode()).hexdigest()[:16])
json.dump({'w': w, 'k': k, 'cv': cv, 'order': order, 'guard': gstr, 'G': [[list(m), [[list(e), num, den] for e, num, den in terms]] for m, terms in G]}, open(os.path.join(scr, 'G5_Q_%s_k%d.json' % (cv, k)), 'w'))
