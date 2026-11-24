# Last updated 2026-11-23 20:45 by the checkpoint reviewer of M83 (Claude Opus 5.5)
"""Checkpoint reviewer's own re-verification of M83 check 6 (Lemma G' over Q(t)), written independently of
recon_gb.py / check_gb_point.py.  Modes:
  qt            : (G'1), (G'2) over Q(t) in Singular; lc's of G mod 65521; denominators.
  qpt t0 ...    : at rational t0: std over Q of J_3(t0) vs G(t0) (mutual containment, leading ideals)
  modp p t0 SYS : from the generator's rows mod p at t0 (not the reconstruction): J_3(t0), J_4(t0) in chart nr2;
                  tau^3 in J_4(t0)? G(t0) mod p vs J_3(t0) (mutual containment, leading ideals)."""
import sys, json, subprocess, time
from fractions import Fraction
SCR = '/home/d92/Code/mhd/swarm/M83/scratch/'
R = json.load(open(SCR + 'rows_Q_w23111_K3.json')); GJ = json.load(open(SCR + 'G_Q_nr2_K3.json'))
w = R['w']; NAMES = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']; C = 3   # chart nr2: nr2 = 1/tau, y_nr2 = 1
YV = ['y_a2v', 'y_a3v', 'y_s1v', 'y_nr3', 'tau']
def mono(ey, i):   # ey: exponents of the 5 jet variables; i: tau exponent
    s = ''.join('*y_%s^%d' % (n, a) for j, (n, a) in enumerate(zip(NAMES, ey)) if j != C and a)
    return s + ('*tau^%d' % i if i else '')
def sing(code, mem_kb=3000000, timeout=1500):
    t = time.time()
    r = subprocess.run('ulimit -v %d; taskset -c 12-15 Singular -q' % mem_kb, shell=True, input=code, capture_output=True, text=True, timeout=timeout)
    return r.stdout + r.stderr[-500:], time.time() - t
def rows_at(coef_of_t, K, rows):   # rows: list of (D, [(k, e, coeff)]) ; coef_of_t(k, coeff) -> string or None
    out = []
    for D, terms in rows:
        acc = {}
        for k, e, co in terms:
            i = D - sum(a * b for a, b in zip(w, e[:5]))
            assert i >= 0
            if i >= K: continue
            key = (tuple(e[:5]), i, k)
            acc[key] = acc.get(key, 0) + co
        out.append(acc)
    return out
mode = sys.argv[1]
if mode == 'qt':
    J = []
    for r in R['rows']:
        D = r['D']; tt = []
        for k, e, co in r['terms']:
            i = D - sum(a * b for a, b in zip(w, e))
            assert 0 <= i < 3
            tt.append('(%s)%s%s' % (co, '*t^%d' % k if k else '', mono(e, i)))
        J.append('+'.join(tt))
    G = []
    for m, dl, terms in GJ['G']:
        G.append('+'.join('(%d/%d)%s%s' % (num, den, '*t^%d' % e[5] if e[5] else '', ''.join('*%s^%d' % (n, a) for n, a in zip(YV, e[:5]) if a)) for e, num, den in terms))
    code = 'ring r = (0,t), (%s), dp;\nideal G = %s;\nint i; for (i = 1; i <= size(G); i++) { print("LC " + string(leadcoef(G[i]))); G[i] = G[i]/leadcoef(G[i]); }\n' % (','.join(YV), ',\n'.join(G))
    code += 'ideal J = %s;\nJ = J, tau^3;\nideal SG = std(G);\nideal LG = lead(G); ideal LS = lead(SG);\n' % ',\n'.join(J)
    code += 'print("A1 size G, std(G): " + string(size(G)) + " " + string(size(SG)));\n'
    code += 'print("A1 lead(std G) mod lead(G) nonzero: " + string(size(reduce(LS, std(LG)))));\n'
    code += 'print("A1 lead(G) mod lead(std G) nonzero: " + string(size(reduce(LG, std(LS)))));\n'
    code += 'print("A2 generators of J_3 not in (G): " + string(size(reduce(J, SG))) + " of " + string(ncols(J)));\n'
    code += 'quit;\n'
    out, dt = sing(code)
    print('\n'.join(l for l in out.split('\n') if l[:2] in ('A1', 'A2', 'A3')) or out[-2000:])
    print('Singular over Q(t): %.1f s' % dt)
    # leading coefficients mod 65521 (from the LC lines) and denominators
    from sympy import sympify, Poly, symbols, factor_list
    t = symbols('t'); P = 65521
    roots = set(); allden = 1
    from math import lcm
    for l in out.split('\n'):
        if l.startswith('LC '):
            ex = sympify(l[3:].strip().replace('^', '**'))
            po = Poly(ex, t, domain='QQ')
            cs = po.all_coeffs()
            for c in cs: allden = lcm(allden, Fraction(str(c)).denominator)
            num = [Fraction(str(c)) for c in cs]
            red = [(x.numerator * pow(x.denominator, -1, P)) % P for x in num]
            assert any(red), 'lc vanishes mod p identically'
            # roots mod p by brute force on the small set and by flint
            from flint import nmod_poly
            f = nmod_poly(list(reversed(red)), P)
            for fac, mult in f.factor()[1]:
                assert fac.degree() == 1, ('nonlinear factor mod p', fac)
                c = [int(x) for x in fac.coeffs()]
                roots.add((-c[0] * pow(c[1], -1, P)) % P)
    sp = {0: '0', 1: '1', 2 * pow(3, -1, P) % P: '2/3', (-3) * pow(4, -1, P) % P: '-3/4'}
    print('roots mod 65521 of the lc of G:', sorted(sp.get(x, str(x)) for x in roots), '; lcm of lc denominators divisible by p:', allden % P == 0)
    dd = 1
    for m, dl, terms in GJ['G']:
        for e, num, den in terms: dd = lcm(dd, den)
    print('lcm of all denominators of G divisible by 65521:', dd % P == 0)
elif mode == 'qpt':
    for a in sys.argv[2:]:
        t0 = Fraction(a)
        J = []
        for r in R['rows']:
            D = r['D']; acc = {}
            for k, e, co in r['terms']:
                i = D - sum(x * y for x, y in zip(w, e))
                key = mono(e, i); acc[key] = acc.get(key, 0) + Fraction(co) * t0 ** k
            J.append('+'.join('(%s)%s' % (v, key) for key, v in acc.items() if v) or '0')
        G = []
        for m, dl, terms in GJ['G']:
            acc = {}
            for e, num, den in terms:
                key = ''.join('*%s^%d' % (n, x) for n, x in zip(YV, e[:5]) if x); acc[key] = acc.get(key, 0) + Fraction(num, den) * t0 ** e[5]
            G.append('+'.join('(%s)%s' % (v, key) for key, v in acc.items() if v) or '0')
        code = 'ring r = 0, (%s), dp;\noption(redSB);\nideal G = %s;\nideal J = %s;\nJ = J, tau^3;\nideal SJ = std(J); ideal SG = std(G);\n' % (','.join(YV), ',\n'.join(G), ',\n'.join(J))
        code += 'print("B G(t0) not in J3(t0): " + string(size(reduce(G, SJ))) + "; J3(t0) not in G(t0): " + string(size(reduce(J, SG))) + "; |std J3| " + string(size(SJ)) + "; lead ideals differ: " + string(size(reduce(lead(SJ), std(lead(SG)))) + size(reduce(lead(SG), std(lead(SJ))))) + "; vdim/dim " + string(dim(SJ)) + " mult " + string(mult(SJ)));\nquit;\n'
        out, dt = sing(code)
        print('t0 = %s:' % a, [l for l in out.split('\n') if l.startswith('B ')] or out[-800:], '%.1f s' % dt)
elif mode == 'modp':
    P = int(sys.argv[2]); t0 = int(sys.argv[3]) % P; S = json.load(open(sys.argv[4]))
    res = {}
    for K in (3, 4):
        J = []
        for pp in S['polys']:
            if pp['label'] == 'inv': continue
            acc = {}
            for k, e, c in pp['terms']:
                assert len(e) == 5 or e[5] == 0
                ey = tuple(e[:5]); acc[ey] = (acc.get(ey, 0) + int(c) * pow(t0, int(k), P)) % P
            acc = {e: v for e, v in acc.items() if v}
            D = max(sum(a * b for a, b in zip(w, e)) for e in acc)
            J.append('+'.join('%d%s' % (v, mono(e, D - sum(a * b for a, b in zip(w, e)))) for e, v in acc.items() if D - sum(a * b for a, b in zip(w, e)) < K))
        res[K] = J
    G = []
    for m, dl, terms in GJ['G']:
        acc = {}
        for e, num, den in terms:
            key = ''.join('*%s^%d' % (n, x) for n, x in zip(YV, e[:5]) if x)
            acc[key] = (acc.get(key, 0) + num * pow(den, -1, P) * pow(t0, e[5], P)) % P
        G.append('+'.join('%d%s' % (v, key) for key, v in acc.items() if v) or '0')
    code = 'ring r = %d, (%s), dp;\noption(redSB);\nideal J3 = %s;\nJ3 = J3, tau^3;\nideal J4 = %s;\nJ4 = J4, tau^4;\nideal G = %s;\n' % (P, ','.join(YV), ',\n'.join(res[3]), ',\n'.join(res[4]), ',\n'.join(G))
    code += 'ideal S3 = std(J3); ideal S4 = std(J4); ideal SG = std(G);\n'
    code += 'print("C tau^3 in J4(t0): " + string(reduce(tau^3, S4) == 0) + "; J3 not in J4: " + string(size(reduce(J3, S4))) + "; |S3| |S4| " + string(size(S3)) + " " + string(size(S4)));\n'
    code += 'print("C G(t0) not in J3(t0): " + string(size(reduce(G, S3))) + "; J3(t0) not in (G(t0)): " + string(size(reduce(J3, SG))) + "; lead ideals of J3 and G differ: " + string(size(reduce(lead(S3), std(lead(SG)))) + size(reduce(lead(SG), std(lead(S3))))));\n'
    code += 'print("C lead(G) is lead(std G): " + string(size(reduce(lead(SG), std(lead(G)))) == 0) + "; dim " + string(dim(S3)) + " mult " + string(mult(S3)));\nquit;\n'
    out, dt = sing(code)
    print('p = %d, t0 = %d:' % (P, t0), [l for l in out.split('\n') if l.startswith('C ')] or out[-800:], '%.1f s' % dt)
