"""look at a saved core: per-equation degrees in each variable, after making primitive"""
import json, sys
from flint import fmpq_mpoly_ctx, fmpz_mpoly_ctx
d = json.load(open(sys.argv[1]))
names = d['names']
C = fmpq_mpoly_ctx.get(names, 'degrevlex')
env = {n: C.gen(i) for i, n in enumerate(names)}
import re
def parse(s):
    return eval(re.sub(r'(\d+)/(\d+)', r'C.constant(__import__("flint").fmpq(\1,\2))', s.replace('^', '**')), {'C': C, '__import__': __import__}, env)
eqs = [parse(s) for s in d['equations']]
act = d['active']
idx = [names.index(n) for n in act]
print('active', act)
for e in eqs:
    degs = e.degrees()
    print('deg', e.total_degree(), 'terms', len(e), {n: int(degs[i]) for n, i in zip(act, idx)})
