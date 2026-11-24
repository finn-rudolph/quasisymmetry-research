# Last updated 2026-11-23 20:01 by M83 (Claude Fable 5.2)
"""M83 cross-check of recon_gb.py's basis G (reconstructed from msolve bases modulo 28 primes) against Singular's own
Groebner basis over Q at rational points t0: G(t0), made monic, must generate the same ideal as J_3(t0) (rows from
recon_rows.py): mutual reduction to 0, and the same leading monomials.
usage: check_gb_point.py G_Q.json ROWS_Q.json t0 [t0 ...]"""
import sys, json
from fractions import Fraction
sys.path.insert(0, 'swarm/M83/work')
from chartlib import singular
GJ = json.load(open(sys.argv[1])); R = json.load(open(sys.argv[2]))
yv = ['y_a2v', 'y_a3v', 'y_s1v', 'y_nr3', 'tau']; names = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']; w = R['w']; K = R['K']; c = 3
for a in sys.argv[3:]:
    t0 = Fraction(a)
    G = []
    for m, dl, terms in GJ['G']:
        d = {}
        for e, num, den in terms:
            d[tuple(e[:5])] = d.get(tuple(e[:5]), 0) + Fraction(num, den) * t0 ** e[5]
        G.append('+'.join('(%s)%s' % (v, ''.join('*%s^%d' % (n, x) for n, x in zip(yv, e) if x)) for e, v in d.items() if v) or '0')
    J = []
    for r in R['rows']:
        D = r['D']; d = {}
        for k, e, co in r['terms']:
            i = D - sum(x * y for x, y in zip(w, e))
            key = tuple(x for j, x in enumerate(e) if j != c) + (i,)
            d[key] = d.get(key, 0) + Fraction(co) * t0 ** k
        J.append('+'.join('(%s)%s' % (v, ''.join('*%s^%d' % (n, x) for n, x in zip(yv, e) if x)) for e, v in d.items() if v) or '0')
    code = ('ring r = 0, (%s), dp;\noption(redSB);\nideal G = %s;\nideal J = %s;\nJ = J + ideal(tau^%d);\nideal sJ = std(J);\nideal sG = std(G);\n'
            'print("RES " + string(size(reduce(G, sJ))) + " " + string(size(reduce(J, sG))) + " " + string(size(sJ)) + " " + string(size(sG)) + " " + string(size(reduce(lead(sJ), std(lead(sG)))) + size(reduce(lead(sG), std(lead(sJ))))));\nquit;\n'
            % (','.join(yv), ',\n'.join(G), ',\n'.join(J), K))
    out = singular(code, timeout=600)
    res = [l for l in out.split('\n') if l.startswith('RES')]
    if not res: print('t0 = %s: NO RESULT %s' % (a, out[-300:])); continue
    g_in_j, j_in_g, nj, ng, lead = [int(x) for x in res[0].split()[1:]]
    print('t0 = %s: elements of G(t0) not in J_3(t0): %d; generators of J_3(t0) not in (G(t0)): %d; reduced bases of %d and %d elements; leading ideals equal: %s' % (a, g_in_j, j_in_g, nj, ng, lead == 0))
