"""msolve input (coefficients REDUCED mod p) from an elim_explore text file (*_elimA.txt / *_elim.txt):
all COND polynomials + a Rabinowitsch polynomial 1 - tt*(product of the GUARDS)*(extra factors).
usage: ms_from_elim.py <elim.txt> <out.ms> <p> [extra factor ...]      prints EXPORTED <file>"""
import sys, re
src, out, p = sys.argv[1], sys.argv[2], int(sys.argv[3])
extra = sys.argv[4:]
names = None; guards = []; conds = []
def red(s):
    def rep(m):
        a = m.group(0)
        if '/' in a:
            x, y = a.split('/')
            return str(int(x) % p * pow(int(y) % p, -1, p) % p)
        return str(int(a) % p)
    return re.sub(r'(?<![\^\w])\d+(/\d+)?', rep, s.replace(' ', ''))
for line in open(src):
    if line.startswith('NAMES '):
        names = line[6:].strip().split(',')
    elif line.startswith('GUARDS '):
        guards = [g.strip() for g in line[7:].strip().split(';')]
    elif line.startswith('COND '):
        _, st, ps = line.split(' ', 2)
        conds.append(red(ps.strip()))
used = [n for n in names if any(re.search(r'(?<![\w])%s(?![\w])' % n, c) for c in conds + guards)]
gpoly = '*'.join('(%s)' % red(g) for g in guards + extra)
# msolve wants expanded polynomials: expand the guard product with python-flint
from flint import nmod_mpoly_ctx, Ordering
ctx = nmod_mpoly_ctx.get(['tt'] + used, p, Ordering.degrevlex)
env = dict(zip(['tt'] + used, ctx.gens()))
G = eval(gpoly.replace('^', '**'), {'__builtins__': {}}, env)
rab = str(1 - env['tt'] * G).replace(' ', '')
with open(out, 'w') as fh:
    fh.write(','.join(['tt'] + used) + '\n%d\n' % p + ',\n'.join(conds + [rab]) + '\n')
print('EXPORTED %s  (%d conditions + guard; variables %s)' % (out, len(conds), ['tt'] + used))
