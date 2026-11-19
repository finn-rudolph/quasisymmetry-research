"""M51: linear structure of the h0 = 0 core (M31 export, lin_elim as h0core.py): for each unknown v and each core
polynomial f of degree 1 in v, the factorisation of the v-coefficient (looking for chart pivots of K43 type)."""
import sys
sys.path.insert(0, 'swarm/M41')
import census
from qslib.engines.axis import lin_elim

p = 65521
ctx, names, conds = census.load_export('swarm/M31/runs/i3_L10.json', p, 10)
polys = [g for g in (f.subs({'h0': 0}) for st, f in conds) if not g.is_zero()]
core, subs, guards = lin_elim(polys, names, p, protect=('h0',), params=('g0', 's0'), parameter_pivots=True)
print('eliminated', [(v, str(c)[:30]) for v, _, c in subs])
used = sorted({names[i] for f in core for i, e in enumerate(f.degrees()) if e}, key=names.index)
unk = [n for n in used if n not in ('g0', 's0')]
for v in unk:
    j = names.index(v)
    degs = [int(f.degrees()[j]) for f in core]
    print(v, 'max deg', max(degs), 'in', sum(1 for d in degs if d), 'polys; linear in', sum(1 for d in degs if d == 1))
best = []
for v in unk:
    j = names.index(v)
    for i, f in enumerate(core):
        if f.degrees()[j] != 1:
            continue
        c = f.derivative(j)
        cu = {names[k] for k, e in enumerate(c.degrees()) if e} - {'g0', 's0'}
        if len(c) <= 40:
            fac = c.factor()[1]
            best.append((len(c), v, i, len(f), sorted(cu), [(str(q)[:50], e) for q, e in fac]))
        else:
            best.append((len(c), v, i, len(f), sorted(cu), 'big'))
best.sort()
for b in best[:25]:
    print(b)
