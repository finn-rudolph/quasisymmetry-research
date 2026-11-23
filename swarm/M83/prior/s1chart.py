# Last updated 2026-11-23 18:20 by the prior-art checker of M83 (Claude Opus 5.5)
"""M83 prior-art test, step 4: where do the sheets go that leave the ratio chart through s1v/nr2 -> oo with the raw
coordinates finite (nr2 -> 0)? Chart of the blow-up of L = {s1v = nr2 = nr3 = 0} on s1v: s1v = sig, nr2 = sig*n,
nr3 = sig*m, i.e. ratio coordinates s1v_r = 1/n, nr3_r = m/n, nr2 = sig*n. The stage-9 rows of chart N (ratio form,
without the inverse row) are transformed and cleared of powers of n (strict transform); at a parameter point the
points with n = 0 are the candidate limits: sig != 0 means a limit with nr2 = 0 OFF L, sig = 0 a limit ON L.
With a stage-10 system as 5th argument: also M46's Lemma E with L0 = 0 at the boundary n = 0 of this chart for the
stage-10 rows (c = rad(I10 + (n)); where L0 > 0: V(I10 : c) n V(c), restricted to sig != 0).
usage: s1chart.py SYS9.json P SCRATCH t1,t2,... [SYS10.json]"""
import sys, os, json, subprocess
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); scr = sys.argv[3]; ts = [int(x) for x in sys.argv[4].split(',')]
S10 = json.load(open(sys.argv[5])) if len(sys.argv) > 5 else None
names = S['vars']; assert names == ['a2v', 'a3v', 's1v', 'nr2', 'nr3', 'zt']
def chart_rows(SS, t0):
    rows = []
    for p_ in SS['polys']:
        if p_['label'] == 'inv':
            continue
        d = {}
        for k, e, c in p_['terms']:
            v = int(c) % P * pow(t0, int(k), P) % P
            if v:
                d[tuple(e)] = (d.get(tuple(e), 0) + v) % P
        d = {e: v for e, v in d.items() if v}
        if not d:
            continue
        D = max(e[2] + e[4] - e[3] for e in d)
        terms = []
        for e, v in d.items():
            ne = D - e[2] - e[4] + e[3]
            terms.append('%d%s' % (v, ''.join('*%s^%d' % (n_, a) for n_, a in (('a2v', e[0]), ('a3v', e[1]), ('sig', e[3]), ('m', e[4]), ('n', ne)) if a)))
        rows.append('+'.join(terms))
    return rows
body = ['LIB "primdec.lib";\nLIB "elim.lib";\nproc SAT(ideal I, poly f) { def S = sat(I, f); if (typeof(S) == "list") { ideal R = S[1]; } else { ideal R = S; } return(std(R)); }']
for t0 in ts:
    rows = []
    for p_ in S['polys']:
        if p_['label'] == 'inv':
            continue
        d = {}
        for k, e, c in p_['terms']:
            v = int(c) % P * pow(t0, int(k), P) % P
            if v:
                d[tuple(e)] = (d.get(tuple(e), 0) + v) % P
        # monomial a2v^e0 a3v^e1 s1v_r^e2 nr2^e3 nr3_r^e4 -> a2v^e0 a3v^e1 n^(-e2) (sig n)^e3 m^e4 n^(-e4)
        D = max(e[2] + e[4] - e[3] for e in d if d[e])
        terms = []
        for e, v in d.items():
            if not v:
                continue
            ne = D - e[2] - e[4] + e[3]
            terms.append('%d%s' % (v, ''.join('*%s^%d' % (n_, a) for n_, a in (('a2v', e[0]), ('a3v', e[1]), ('sig', e[3]), ('m', e[4]), ('n', ne)) if a)))
        rows.append('+'.join(terms))
    body.append('ring r = %d, (a2v, a3v, sig, m, n), dp;\nideal I = %s;\nideal G = std(I);\n' % (P, ',\n'.join(rows)) +
                'ideal E = std(G + ideal(n));\nideal Eoff = SAT(E, sig);\nideal Eon = std(E + ideal(sig));\n'
                'print("t = %d: rows (generator-level strict transforms, not saturated) dim " + string(dim(G)) + " vdim " + string(vdim(G)) + "; on n = 0: dim " + string(dim(E)) + " vdim " + string(vdim(E))'
                ' + "; of which sig != 0 (nr2 = 0 off L): dim " + string(dim(Eoff)) + " vdim " + string(vdim(Eoff)) + "; sig = 0 (on L): dim " + string(dim(Eon)) + " vdim " + string(vdim(Eon)));\n' % t0 +
                (('ideal I10 = %s;\nI10 = std(I10);\nideal c = std(radical(std(I10 + ideal(n))));\nideal Ex = SAT(std(quotient(I10, c) + c), sig);\n'
                  'print("   stage 10, boundary n = 0: dim " + string(dim(c)) + "; where L0 > 0 (sig != 0): dim " + string(dim(Ex)) + " vdim " + string(vdim(Ex)));\n')
                 % ',\n'.join(chart_rows(S10, t0)) if S10 else '') + 'kill r;')
f = os.path.join(scr, 's1chart.sing'); open(f, 'w').write('\n'.join(body) + '\nquit;\n')
r = subprocess.run('ulimit -v 3000000; Singular -q < %s' % f, shell=True, capture_output=True, text=True, timeout=900)
print('\n'.join(l for l in r.stdout.split('\n') if 'redefining' not in l), r.stderr[-500:])
