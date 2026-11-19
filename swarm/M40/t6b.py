import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m40_engine import Model
import m40_red
p = 32003
M = Model(p, 9, verbose=False)
params = {'tt': (1, 0, 0)}
B = M.build(0, 6, 0, params=params, verbose=False, extra_vars=['zz'])
ctx, gens, names = B['ctx'], B['gens'], B['names']
imgs = list(ctx.gens()); imgs[names.index('e3_3')] = ctx.from_dict({})
inv = [f.compose(*imgs) for st, mon, f in B['inv']]
inv = [f for f in inv if not f.is_zero()]
R = m40_red.reduce_ff(inv, ctx, units=['e3_2'], params=['tt'])
for f in R['polys']:
    for i, d in enumerate(f.degrees()):
        if d == 1 and names[i] not in ('tt', 'e3_2', 'zz'):
            cf = f.derivative(i)
            print(names[i], 'linear in a poly with %d terms; coefficient: %s' % (len(f), str(cf)[:150]))
