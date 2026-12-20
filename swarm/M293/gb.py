"""M293. Groebner test on the symbolic-g equations (out/sym_*.json), g a variable.
The relation L1 (from B5 + 2/5 M3) is added as a generator; guards: H != 0, nu != 0, product of inverted g-factors != 0.
usage: gb.py <json> <char> <labels,comma> [timeout] [extra guard polynomials in Singular syntax ...]
"""
import json, sys, time
import sympy as sp
from qslib import singular
d = json.load(open(sys.argv[1]))
char = int(sys.argv[2])
labels = sys.argv[3].split(',')
timeout = int(sys.argv[4]) if len(sys.argv) > 4 else 900
extra_guards = sys.argv[5:]
vs = d['variables']
st = json.load(open(sys.argv[1].replace('.json', '_struct.json')))
loc = dict(zip(vs, sp.symbols(vs)))
D5 = sp.sympify(st['D5'], locals=loc)
L1 = [f for f, m in sp.factor_list(D5)[1] if len(f.free_symbols) > 1]
assert len(L1) == 1
L1 = sp.expand(L1[0])
print('L1 =', L1, flush=True)
polys = [d['eqs'][k] for k in labels if k != 'L1']
if 'L1' in labels:
    polys.append(str(L1).replace('**', '^'))
guards = [d['H'], d['lam']] + extra_guards
allv = vs + ['z%d' % i for i in range(len(guards))]
polys += ['Si^2+1', 'vnu*vni-1'] + ['(%s)*z%d-1' % (gd, i) for i, gd in enumerate(guards)]
script = singular.ring(char, allv, 'dp') + '\nideal I = ' + ',\n'.join(polys) + ';\noption(redSB);\nideal G = std(I);\n'
script += singular.emit('dim', 'dim(G)') + singular.emit('size', 'size(G)') + singular.emit('G', 'G')
t0 = time.time()
run = singular.run(script, timeout=timeout, max_rss_gb=2.5)
print('char', char, 'labels', labels, 'guards', len(guards), '| %.1f s |' % (time.time() - t0), run.summary(), flush=True)
if run.ok:
    G = run.values['G']
    print('dim', run.values['dim'], 'size', run.values['size'])
    print('UNIT' if G.strip() == '1' else 'BASIS ' + G[:3000])
