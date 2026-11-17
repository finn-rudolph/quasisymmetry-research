"""M32 gx3: per-variable degrees of the equations of an msolve file (mod p)."""
import sys
from flint import nmod_mpoly_ctx, Ordering
path = sys.argv[1]
lines = open(path).read().strip().split('\n')
names = lines[0].split(','); p = int(lines[1])
ctx = nmod_mpoly_ctx.get(tuple(names), p, Ordering.degrevlex)
gi = {n: i for i, n in enumerate(names)}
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
print('vars', names)
for l in lines[2:]:
    f = parse(l.rstrip(','))
    print('%5d terms, deg %2d, degrees %s' % (len(f), f.total_degree(), list(f.degrees())))
