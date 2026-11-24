# Last updated 2026-11-23 19:50 by M83 (Claude Fable 5.2)
"""M83 check (ii) of theorem.md Sec. 3: at rational parameter values t0 on the line, the reduced Groebner basis over Q
(Singular, dp, tau last) of the order-K boundary ideal J_K(t0) in the chart c (rows reconstructed over Q[t] by
recon_rows.py): (G1) are all its coefficients p-integral, (G2) are its leading monomials those of J_K(t0) modulo p
(computed from the same rational rows reduced modulo p). Both true => O[tau, y]/J_K(t0) is free over Z_(p) (Lemma G),
which is (T2) for every boundary point of the chart over t0 mod p.
usage: exact_point.py ROWS.json chartvar P t0 [t0 ...]"""
import sys, json, hashlib, re
from fractions import Fraction
sys.path.insert(0, 'swarm/M83/work')
from chartlib import singular
R = json.load(open(sys.argv[1])); kv = sys.argv[2]; P = int(sys.argv[3])
w = R['w']; K = R['K']; names = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']; c = names.index(kv); assert w[c] == 1
yv = ['y_' + n for i, n in enumerate(names) if i != c]; order = yv + ['tau']
def gens(t0, mod=None):
    F = []
    for r in R['rows']:
        D = r['D']; d = {}
        for k, e, co in r['terms']:
            i = D - sum(a * b for a, b in zip(w, e))
            key = (i,) + tuple(a for j, a in enumerate(e) if j != c)
            d[key] = d.get(key, 0) + Fraction(co) * t0 ** k
        terms = []
        for key, v in d.items():
            if mod: v = v.numerator * pow(v.denominator, -1, mod) % mod
            if v == 0: continue
            mono = ('*tau^%d' % key[0] if key[0] else '') + ''.join('*%s^%d' % (n, a) for n, a in zip(yv, key[1:]) if a)
            terms.append('(%s)%s' % (v, mono))
        if terms: F.append('+'.join(terms))
    return F
for a in sys.argv[4:]:
    t0 = Fraction(a)
    F0 = gens(t0); Fp = gens(t0, P)
    code0 = ('ring r = 0, (%s), dp;\noption(redSB);\nideal I = %s;\nI = I + ideal(tau^%d);\nideal Is = std(I);\nint i; for (i = 1; i <= size(Is); i++) { print("LM " + string(leadmonom(Is[i]))); print("DEN " + string(1 / leadcoef(cleardenom(Is[i] / leadcoef(Is[i]))))); print("G " + string(Is[i] / leadcoef(Is[i]))); }\nprint("dim " + string(dim(Is)) + " mult " + string(mult(Is)));\nquit;\n'
             % (','.join(order), ',\n'.join(F0), K))
    out0 = singular(code0, timeout=900)
    codep = ('ring r = %d, (%s), dp;\noption(redSB);\nideal I = %s;\nI = I + ideal(tau^%d);\nideal Is = std(I);\nint i; for (i = 1; i <= size(Is); i++) { print("LM " + string(leadmonom(Is[i]))); }\nquit;\n'
             % (P, ','.join(order), ',\n'.join(Fp), K))
    outp = singular(codep, timeout=900)
    lm0 = sorted(l[3:].strip() for l in out0.split('\n') if l.startswith('LM '))
    lmp = sorted(l[3:].strip() for l in outp.split('\n') if l.startswith('LM '))
    # p-integrality of the monic reduced basis: every denominator of every coefficient
    bad, nden, maxden = 0, 0, 1
    for l in out0.split('\n'):
        if l.startswith('G '):
            for den in re.findall(r'/(\d+)', l):
                nden += 1; maxden = max(maxden, int(den))
                if int(den) % P == 0: bad += 1
    print('t0 = %s, chart %s, K = %d: over Q %d basis elements, %s; (G2) leading monomials equal to those modulo %d: %s (sha %s); (G1) denominators divisible by %d: %d of %d (largest denominator has %d digits)'
          % (a, kv, K, len(lm0), [l for l in out0.split('\n') if l.startswith('dim')], P, lm0 == lmp and len(lm0) > 0, hashlib.sha256('\n'.join(lm0).encode()).hexdigest()[:16], P, bad, nden, len(str(maxden))), flush=True)
