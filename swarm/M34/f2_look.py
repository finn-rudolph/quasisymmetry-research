import pickle
from flint import fmpq_mpoly_ctx, Ordering
d = pickle.load(open('swarm/M25/runs/stage6_real.pkl', 'rb'))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
W = {'k': 1, 'h': 1, 'a': 0, 'g': 2}
for nm in ('R1_im', 'T11_re', 'T11_im', 'D11_re', 'D11_im'):
    f = ctx.from_dict(d['polys'][nm])
    degs = dict(zip(names, f.degrees()))
    ws = set()
    for mon in d['polys'][nm]:
        w = sum(e * (W[v[0]] + int(v[1])) for v, e in zip(names, mon) if v != 'I')
        ws.add(w)
    print(nm, len(f), 'weights', ws, {v: dg for v, dg in degs.items() if dg})
    # minimal total degree in g-jets
    mg = min(sum(e for v, e in zip(names, mon) if v[0] == 'g') for mon in d['polys'][nm])
    print('    min degree in g-jets:', mg)
