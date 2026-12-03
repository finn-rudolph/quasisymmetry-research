"""M136 referee: stratum 4 at the top, a second solver (Singular, exact over F_p), and the cofactor structure.

Input: the S4 equations of the lane's generator (stratum.py TOP 4 ... --dumpeqs), i.e. N2, N4, N6, E1, E2, E3,
D5, D6, D7 in (gam, bet, omF, lFF, lGG) after hF, rho, hFF are solved from KC1 = KC2 = KC3 = 0.
(a) Rabinowitsch: 1 in <eqs, 1 - z gam bet KC4> (Singular std, exact): no point of the stratum system with
    gam bet KC4 != 0.
(b) KC4 divides every equation (N, E once, D twice): recomputed with Singular's division.
Usage: swarm/sw run M136 swarm/M136/review/s4_singular.py EQDUMP P
"""
import pickle, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from qslib import singular

eq = pickle.load(open(sys.argv[1], 'rb'))
p = int(sys.argv[2])
names = eq['names']
keep = [n for n in names if n not in eq['subs'] and n not in eq['fix']]
kidx = [names.index(n) for n in keep]


def proj(d):
    out = {}
    for e, c in d.items():
        assert all(e[i] == 0 for i in range(len(names)) if i not in kidx)
        out[tuple(e[i] for i in kidx)] = c
    return out


V = keep + ['z']
polys = [proj(f) for f in eq['eqs']]
tgt = proj(eq['target'])
text = [singular.ring(p, V, 'dp')]
for lb, f in zip(eq['labels'], polys):
    text.append('poly %s = %s;' % (lb, singular.poly({e + (0,): c for e, c in f.items()}, V, p)))
text.append('poly T = %s;' % singular.poly({e + (0,): c for e, c in tgt.items()}, V, p))
labs = eq['labels']
text.append('ideal I = %s, 1 - z*gam*bet*T;' % ', '.join(labs))
text.append('option(redSB); ideal G = std(I);')
text.append(singular.emit('rab_unit', '(size(G) == 1) and (G[1] == 1)'))
text.append('ideal TT = T; TT = std(TT);')
for lb in labs:
    text.append('poly q_%s = %s; int k_%s = 0;' % (lb, lb, lb))
    text.append('while (reduce(q_%s, TT) == 0 && q_%s != 0) { q_%s = division(q_%s, ideal(T))[1][1,1]; k_%s++; }' % ((lb,) * 5))
    text.append(singular.emit('pow_' + lb, 'k_%s' % lb))
# the cofactor system alone (no target), guard gam bet only
text.append('ideal C = %s, 1 - z*gam*bet;' % ', '.join('q_%s' % lb for lb in labs))
text.append('ideal GC = std(C);')
text.append(singular.emit('cof_unit', '(size(GC) == 1) and (GC[1] == 1)'))
r = singular.run('\n'.join(text), timeout=600, max_rss_gb=0.9)
print('p = %d, unknowns %s, equations %s' % (p, keep, labs))
print(r.summary())
if not r.ok:
    sys.exit(3)
v = r.values
print('(a) Singular std: 1 in <eqs, 1 - z gam bet KC4>: %s' % v['rab_unit'])
print('(b) power of KC4 dividing each equation: %s' % {lb: v['pow_' + lb] for lb in labs})
print('(c) cofactors with guard gam bet only: unit: %s' % v['cof_unit'])
