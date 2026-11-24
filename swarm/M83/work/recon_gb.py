# Last updated 2026-11-23 19:44 by M83 (Claude Fable 5.2)
"""M83: Lemma G' (theorem.md Sec. 3) for the order-K boundary ideal J_K of the stage-10 rows on a line, chart nr2 of
weights w, over Lambda = the local ring of Spec Z_(p)[t] at (p, t - t0), for all non-special t0 at once.
1. msolve block-order Groebner bases (jets-chart variables >> t) of J_K modulo several 31-bit primes; for every
   minimal leading monomial (in the chart variables) the basis element with the leading coefficient of least degree.
2. Chinese remaindering and rational reconstruction of these elements to G in Q[t][tau, y]; validation at other primes.
3. Singular over Q(t): (G'1) G (made monic) is a Groebner basis (std(G) has the same leading monomials);
   (G'2) every generator of J_K over Q (rows from recon_rows.py) reduces to 0 modulo G.
4. The leading coefficients lc_g(t) in Q[t]: their roots are the special values; integer denominators and contents.
(G'3) is the statement modulo p that J_K(t0) has the leading monomials of G: jk_family.py / j3_lm.py.
usage: recon_gb.py SCRATCH ROWS_Q.json K w(6 with zt) crtprimes(,) valprimes(,)"""
import sys, json, os, hashlib
from math import isqrt, gcd
sys.path.insert(0, 'swarm/M83/work')
from chartlib import chart, singular
from qslib import msolve
scr, rowsq, K = sys.argv[1], sys.argv[2], int(sys.argv[3])
w = [int(x) for x in sys.argv[4].split(',')]; crt = [int(x) for x in sys.argv[5].split(',')]; val = [int(x) for x in sys.argv[6].split(',')]
yv = ['y_a2v', 'y_a3v', 'y_s1v', 'y_nr3', 'tau']; order = yv + ['t']
def dpkey(ee): return (sum(ee), tuple(-x for x in reversed(ee)))
def basis(q):
    S = json.load(open(os.path.join(scr, 'g6_N10_%d.json' % q)))
    S['polys'] = [p_ for p_ in S['polys'] if p_['label'] != 'inv']
    yn, F, lab, Ds = chart(S, q, w, 'nr2', None, maxtau=K - 1)
    F = [f for f in F] + ['1*tau^%d' % K]
    path = os.path.join(scr, 'recon_gb_%d.ms' % q)
    msolve.write_input(path, F, q, order)
    run = msolve.run_msolve(path, timeout=600, mode='g2', threads=2, elim=5)
    assert run.answer.ok, run.answer.reason
    best = {}
    for g in run.answer.basis:
        d = {e: int(c) % q for e, c in msolve.parse_polynomial(g, order).items()}
        top = max(set(e[:5] for e in d), key=dpkey)
        dl = max(e[5] for e in d if e[:5] == top)
        if top not in best or dl < best[top][0]: best[top] = (dl, d)
    mins = [m for m in best if not any(m2 != m and all(a <= b for a, b in zip(m2, m)) for m2 in best)]
    return {m: best[m] for m in mins}
B = {q: basis(q) for q in crt + val}
keys = sorted(B[crt[0]])
assert all(sorted(B[q]) == keys and all(B[q][m][0] == B[crt[0]][m][0] for m in keys) for q in crt + val), 'structure differs between primes'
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
    for q in crt: supp |= set(B[q][m][1])
    terms = []
    for e in sorted(supp):
        a, mm = 0, 1
        for q in crt:
            c = B[q][m][1].get(e, 0); tt = (c - a) * pow(mm, -1, q) % q; a, mm = a + mm * tt, mm * q
        rr = ratrec(a)
        if rr is None: bad += 1; continue
        num, den = rr; maxbits = max(maxbits, num.bit_length(), den.bit_length()); dens.add(den)
        for q in val:
            if den % q == 0 or (num * pow(den, -1, q) - B[q][m][1].get(e, 0)) % q: bad += 1; break
        terms.append((e, num, den))
    for q in val: bad += len(set(B[q][m][1]) - supp)
    G.append((m, B[crt[0]][m][0], terms))
print('minimal leading monomials %d; elements reconstructed from %d primes (%d bits); largest numerator/denominator %d bits; failures %d (must be 0)' % (len(keys), len(crt), M.bit_length(), maxbits, bad))
L = 1
for d_ in dens: L = L * d_ // gcd(L, d_)
print('lcm of the integer denominators of G: %d (divisible by 65521: %s)' % (L, L % 65521 == 0))
def pstr(terms):
    return '+'.join('(%d/%d)%s' % (num, den, ''.join('*%s^%d' % (n, a) for n, a in zip(order, e) if a)) for e, num, den in terms)
R = json.load(open(rowsq)); names = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']; ww = R['w']; c = 3
J = []
for r in R['rows']:
    D = r['D']; tt = []
    for k, e, co in r['terms']:
        i = D - sum(a * b for a, b in zip(ww, e))
        tt.append('(%s)%s%s%s' % (co, '*t^%d' % k if k else '', '*tau^%d' % i if i else '', ''.join('*y_%s^%d' % (n, a) for j, (n, a) in enumerate(zip(names, e)) if j != c and a)))
    J.append('+'.join(tt))
code = ('ring r = (0, t), (%s), dp;\noption(redSB);\nideal G = %s;\nint i; for (i = 1; i <= size(G); i++) { print("LC " + string(leadcoef(G[i]))); G[i] = G[i] / leadcoef(G[i]); }\n' % (','.join(yv), ',\n'.join(pstr(t_) for _, _, t_ in G)) +
        'ideal G2 = std(G);\nprint("G1 sizes " + string(size(G)) + " " + string(size(G2)));\nideal L1 = lead(G); ideal L2 = lead(G2);\nattrib(L2, "isSB", 1);\nprint("G1 lead(G) in lead(std(G)): " + string(size(reduce(L1, L2)) == 0));\nideal L1s = std(L1);\nprint("G1 lead(std(G)) in lead(G): " + string(size(reduce(L2, L1s)) == 0));\n'
        'attrib(G, "isSB", 1);\nideal J = %s;\nJ = J + ideal(tau^%d);\nideal N = reduce(J, G);\nprint("G2 generators of J_K not reducing to 0 modulo G: " + string(size(N)) + " of " + string(ncols(J)));\nquit;\n' % (',\n'.join(J), K))
out = singular(code, timeout=1200, mem_kb=4000000)
print('\n'.join(l for l in out.split('\n') if l.startswith('G1') or l.startswith('G2')) or out[-1500:])
from sympy import symbols, Poly, factor_list, sympify
t = symbols('t'); facs = {}
for l in out.split('\n'):
    if l.startswith('LC '):
        ex = sympify(l[3:].strip().replace('^', '**'))
        if ex.is_number: continue
        for f, mlt in factor_list(ex)[1]: facs[Poly(f, t)] = 1
print('irreducible factors over Q of the leading coefficients lc_g(t):')
for f in sorted(facs, key=lambda f: (f.degree(), str(f.as_expr()))):
    co = [int(x) for x in f.all_coeffs()]
    print('   %s%s' % (f.as_expr(), (' ; root %s' % (-sympify(co[1]) / co[0])) if f.degree() == 1 else ''))
s = sorted('*'.join('%s^%d' % (n, e) if e > 1 else n for n, e in zip(yv, m) if e) for m in keys)
print('leading monomials of G: sha256 %s' % hashlib.sha256('\n'.join(s).encode()).hexdigest()[:16])
json.dump({'w': w, 'K': K, 'G': [[list(m), dl, [[list(e), num, den] for e, num, den in terms]] for m, dl, terms in G]}, open(os.path.join(scr, 'G_Q_nr2_K%d.json' % K), 'w'))
