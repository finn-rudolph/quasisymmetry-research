"""The reduced zero-strain umbilic system of q_s0h0b.py modulo a prime, as msolve inputs (Rabinowitsch for U_re and U_im)."""
import sys
exec(open('swarm/M25/q_s0h0b.py').read().split("vars_ = ['k4'")[0])
from flint import nmod_mpoly_ctx
p = int(sys.argv[1]) if len(sys.argv) > 1 else 65521
vars_ = ['k4', 'k3', 'k2', 'k1', 'tt', 'ww', 'a0', 'g0']
pctx = nmod_mpoly_ctx.get(vars_, p, Ordering.degrevlex)
pv = dict(zip(vars_, pctx.gens()))
def conv(f):
    d = {}
    for m, c in f.to_dict().items():
        mm = dict(zip(names, m))
        assert all(mm[x] == 0 for x in names if x not in vars_), [x for x in names if mm[x] and x not in vars_]
        key = tuple(mm.get(x, 0) for x in vars_)
        d[key] = (d.get(key, 0) + int(c.p) * pow(int(c.q), -1, p)) % p
    return pctx.from_dict({kk: c for kk, c in d.items() if c})
base = [conv(out[nm]) for nm in out if nm not in ('Ure', 'Uim')]
gd = pv['ww'] * pv['a0'] * pv['g0'] * (pv['a0']**2 + 1) - 1
for nm in ('Ure', 'Uim'):
    path = 'swarm/M25/runs/q_s0h0_%s_p%d.ms' % (nm, p)
    with open(path, 'w') as fh:
        fh.write(','.join(vars_) + '\n%d\n' % p)
        fh.write(',\n'.join(str(f).replace(' ', '') for f in base + [gd, pv['tt'] * conv(out[nm]) - 1]) + '\n')
    print('EXPORTED', path)
