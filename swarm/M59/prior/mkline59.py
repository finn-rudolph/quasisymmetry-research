"""line system (cert_line format) from the (AX0_2)(i) export over Q[h, s]: h = h0 + a t, s = s0 + b t;
rows: the 45 equations + T2*gM - 1 (no target: the statement is the unit ideal).
usage: mkline59.py EXPORT OUT h0 a s0 b [--zero c1,c2] [--target f]"""
import sys, json
from fractions import Fraction
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M53')
from cert_line import write_system, poly_to_line
E = json.load(open(sys.argv[1])); out = sys.argv[2]
h0, a, s0, b = (Fraction(x) for x in sys.argv[3:7])
zero = sys.argv[sys.argv.index('--zero') + 1].split(',') if '--zero' in sys.argv else []
target = sys.argv[sys.argv.index('--target') + 1] if '--target' in sys.argv else None
names = E['names']
act = E['active']
unk = [n for n in act if n not in ('h', 's') and n not in zero]
allv = ['h', 's'] + unk + ['T2'] + (['T'] if target else [])
def conv(d, mulT2=False, mulT=False):
    t = {}
    for e, c in d.items():
        e = list(map(int, e.split(',')))
        if any(e[names.index(z)] for z in zero):
            continue
        key = tuple(e[names.index(n)] for n in ['h', 's'] + unk) + ((1 if mulT2 else 0),) + (((1 if mulT else 0),) if target else ())
        t[key] = t.get(key, 0) + Fraction(c)
    return t
line = {'h': (h0, a), 's': (s0, b)}
polys, labels = [], []
for i, eq in enumerate(E['equations']):
    jet, P = poly_to_line(conv(eq), allv, line)
    if P:
        polys.append(P); labels.append('E%d' % i)
G = conv(E['gM'], mulT2=True)
G[(0,) * len(allv)] = G.get((0,) * len(allv), 0) - 1
jet, P = poly_to_line(G, allv, line); polys.append(P); labels.append('T2*gM-1')
if target:
    tf = ({tuple(1 if n == target else 0 for n in ['h', 's'] + unk) + (0, 1): Fraction(1)} if target in unk else conv(E['targets'][target], mulT=True))
    tf[(0,) * len(allv)] = tf.get((0,) * len(allv), 0) - 1
    jet, P = poly_to_line(tf, allv, line); polys.append(P); labels.append('T*%s-1' % target)
sha = write_system(out, 't', jet, polys, labels, dict(line=[str(x) for x in (h0, a, s0, b)], zero=zero, target=target))
print('vars', jet, 'polys', len(polys), 'terms', sum(len(P) for P in polys), 'max t-degree', max(k for P in polys for (k, e) in P))
