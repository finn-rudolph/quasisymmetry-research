"""M32 gx4: specialise variables of an msolve file (mod p):  gx4_fix.py in.ms out.ms var=value [var=value ...]
(value 'r' = random).  Used to bound the dimension of a solution set: if the system with k generic variables fixed is
the unit ideal, the solution set has dimension < k."""
import sys, random
from flint import nmod_mpoly_ctx, Ordering
src, dst = sys.argv[1], sys.argv[2]
lines = open(src).read().strip().split('\n')
names = lines[0].split(','); p = int(lines[1])
ctx = nmod_mpoly_ctx.get(tuple(names), p, Ordering.degrevlex)
G = list(ctx.gens()); gi = {n: i for i, n in enumerate(names)}
def parse(s):
    d = {}
    for term in s.replace('-', '+-').split('+'):
        if not term:
            continue
        e = [0] * len(names); c = 1
        for fac in term.split('*'):
            if fac.lstrip('-')[0].isdigit():
                c = c * int(fac) % p
            elif '^' in fac:
                v, k = fac.split('^'); e[gi[v]] += int(k)
            else:
                e[gi[fac]] += 1
        key = tuple(e); d[key] = (d.get(key, 0) + c) % p
    return ctx.from_dict(d)
polys = [parse(l.rstrip(',')) for l in lines[2:]]
rnd = random.Random(2026)
imgs = list(G); fixed = {}
for item in sys.argv[3:]:
    v, val = item.split('=')
    val = rnd.randrange(1, p) if val == 'r' else int(val) % p
    imgs[gi[v]] = ctx.from_dict({(0,) * len(names): val}); fixed[v] = val
out = []
for f in polys:
    f = f.compose(*imgs)
    if not f.is_zero():
        out.append(f)
keep = [n for n in names if n not in fixed]
with open(dst, 'w') as fh:
    fh.write(','.join(keep) + '\n%d\n' % p + ',\n'.join(str(f).replace(' ', '') for f in out) + '\n')
print('fixed', fixed, '->', len(out), 'equations in', len(keep), 'variables; max terms', max(len(f) for f in out))
