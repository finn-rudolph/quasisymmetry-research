# Last updated 2026-11-23 20:45 by the checkpoint reviewer of M83 (Claude Opus 5.5)
"""J_4(t0) = J_3(t0) and G(t0) = J_3(t0) at a quadratic point t0 = a, a^2 = r (non-residue) over F_p(a), from the
generator's rows mod p (chart nr2, weights (2,3,1,1,1)), Singular with minpoly."""
import json, subprocess, sys, time
P = 65521; r = next(x for x in range(2, 100) if pow(x, (P - 1) // 2, P) == P - 1)
S = json.load(open('/home/d92/Code/mhd/swarm/M83/scratch/g6_N10_65521.json')); GJ = json.load(open('/home/d92/Code/mhd/swarm/M83/scratch/G_Q_nr2_K3.json'))
w = [2, 3, 1, 1, 1]; NAMES = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']; YV = ['y_a2v', 'y_a3v', 'y_s1v', 'y_nr3', 'tau']
def mono(ey, i):
    return ''.join('*y_%s^%d' % (n, a) for j, (n, a) in enumerate(zip(NAMES, ey)) if j != 3 and a) + ('*tau^%d' % i if i else '')
res = {}
for K in (3, 4):
    J = []
    for pp in S['polys']:
        if pp['label'] == 'inv': continue
        ex = {}
        for k, e, c in pp['terms']:
            ex.setdefault(tuple(e[:5]), []).append((int(k), int(c) % P))
        D = max(sum(a * b for a, b in zip(w, e)) for e in ex)
        tt = []
        for e, kc in ex.items():
            i = D - sum(a * b for a, b in zip(w, e))
            if i < K: tt.append('(%s)%s' % ('+'.join('%d*a^%d' % (c, k) for k, c in kc), mono(e, i)))
        J.append('+'.join(tt))
    res[K] = J
G = []
for m, dl, terms in GJ['G']:
    tt = []
    for e, num, den in terms:
        tt.append('%d*a^%d%s' % (num * pow(den, -1, P) % P, e[5], ''.join('*%s^%d' % (n, x) for n, x in zip(YV, e[:5]) if x)))
    G.append('+'.join(tt))
code = 'ring R = (%d, a), (%s), dp;\nminpoly = a^2 - %d;\noption(redSB);\nideal J3 = %s;\nJ3 = J3, tau^3;\nideal J4 = %s;\nJ4 = J4, tau^4;\nideal G = %s;\n' % (P, ','.join(YV), r, ',\n'.join(res[3]), ',\n'.join(res[4]), ',\n'.join(G))
code += 'ideal S3 = std(J3); ideal S4 = std(J4); ideal SG = std(G);\nprint("Q tau^3 in J4(a): " + string(reduce(tau^3, S4) == 0) + "; G(a) not in J3(a): " + string(size(reduce(G, S3))) + "; J3(a) not in G(a): " + string(size(reduce(J3, SG))) + "; lead ideals differ: " + string(size(reduce(lead(S3), std(lead(SG)))) + size(reduce(lead(SG), std(lead(S3))))) + "; dim " + string(dim(S3)) + " mult " + string(mult(S3)));\nquit;\n'
t = time.time()
o = subprocess.run('ulimit -v 3000000; taskset -c 12-15 Singular -q', shell=True, input=code, capture_output=True, text=True, timeout=500)
print('p = %d, t0 = a, a^2 = %d:' % (P, r), [l for l in o.stdout.split('\n') if l.startswith('Q ')] or (o.stdout + o.stderr)[-800:], '%.1f s' % (time.time() - t))
