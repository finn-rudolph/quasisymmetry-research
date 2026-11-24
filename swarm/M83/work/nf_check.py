# Last updated 2026-11-23 23:25 by M83 (Claude Fable 5.2)
"""M83 (extension): membership modulo a family basis: with the block-order Groebner basis G of J (tfam.py pickle,
modulo p, t last) read as a Groebner basis over F_p(t), is F = (given polynomial) in J over F_p(t)?  Singular
reduce over the function field. If the normal form is 0, then F(t0) lies in J(t0) for every t0 that is not a root
of a leading coefficient of G (pseudo-division multiplies only by leading coefficients).
usage: nf_check.py PICKLE "poly1" ["poly2" ...]        (Singular syntax in the chart variables, zg, zi)"""
import sys, pickle
sys.path.insert(0, 'swarm/M83/work')
from chartlib import singular
d = pickle.load(open(sys.argv[1], 'rb')); P = d['P']; order = d['order']
vs = order[:-1]
def tr(g): return g.replace(' ', '')
code = 'ring r = (%d, t), (%s), dp;\nideal G = %s;\nattrib(G, "isSB", 1);\n' % (P, ','.join(vs), ',\n'.join(tr(g) for g in d['basis']))
for i, f in enumerate(sys.argv[2:]):
    code += 'poly f%d = %s;\nprint("NF %d " + string(reduce(f%d, G) == 0));\n' % (i, f, i, i)
code += 'quit;\n'
out = singular(code, timeout=900)
res = [l for l in out.split('\n') if l.startswith('NF')]
print('basis of %d elements modulo %d (k = %d): %s' % (len(d['basis']), P, d['k'], '; '.join('%s in J over F_p(t): %s' % (f, r.split()[2] == '1') for f, r in zip(sys.argv[2:], res)) or out[-400:]))
