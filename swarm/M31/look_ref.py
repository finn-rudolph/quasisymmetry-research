"""Look at M27's mod-p (ii-b) system (reference): degrees of each condition in each variable."""
import sys
from flint import nmod_mpoly_ctx, Ordering
path = sys.argv[1]
lines = open(path).read().split('\n')
names = lines[0].split(',')
p = int(lines[1])
ctx = nmod_mpoly_ctx.get(names, p, Ordering.degrevlex)
polys = [ctx.from_dict({}) for _ in range(0)]
body = ''.join(lines[2:]).split(',')
import re
def parse(s):
    # use python eval with generators
    env = dict(zip(names, ctx.gens()))
    return eval(s.replace('^', '**'), {'__builtins__': {}}, env)
fs = [parse(s) for s in body if s.strip()]
print('variables', names, 'p', p)
for f in fs:
    print(len(f), 'terms, total degree', f.total_degree(), 'degrees', dict(zip(names, f.degrees())))
