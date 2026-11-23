# Referee of X41 (Claude Opus 5.5), 2026-11-23: irreducible factors of every guard recorded by X41's reductions
# (reduce.py -> runs/reduced_L11.json.gz; affine_reduce.py -> runs/affine10/11.json.gz), with sympy.
import gzip, json, sympy as sp
h0, g0 = sp.symbols('h0 g0')
for fn in ['swarm/X41/runs/reduced_L11.json.gz', 'swarm/X41/runs/affine10.json.gz', 'swarm/X41/runs/affine11.json.gz']:
    d = json.loads(gzip.open(fn).read()); facs = set()
    for g in d['guards']:
        f = sp.sympify(g.replace('^', '**'), locals={'h0': h0, 'g0': g0})
        for q, m in sp.factor_list(f)[1]: facs.add(sp.factor(q))
    print(fn, len(d['guards']), 'guards; irreducible factors:', sorted(map(str, facs)))
    for p in d.get('pivots', []):
        if isinstance(p, dict): print('   affine pivot', p['variable'], 'stage', p['stage'], p['label'], sp.factor(sp.sympify(p['coefficient'].replace('^', '**'))))
