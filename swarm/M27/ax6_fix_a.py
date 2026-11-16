"""Read a reduced adapted axis system (msolve input written by ax3_adapted.py --elim 1), fix the free a_j at random
values (all, or all but the first `--free` of them) and write the specialised system."""
import sys, random, re, argparse
ap = argparse.ArgumentParser()
ap.add_argument('inp'); ap.add_argument('out')
ap.add_argument('--free', type=int, default=0)
ap.add_argument('--seed', type=int, default=1)
A = ap.parse_args()
random.seed(A.seed)
L = open(A.inp).read().split('\n')
vs = L[0].split(','); p = int(L[1])
body = '\n'.join(L[2:]).strip()
avars = [v for v in vs if re.fullmatch(r'a\d+v', v)]
fix = avars[A.free:]
extra = ['%s+%d' % (v, p - random.randrange(2, 5000)) for v in fix]
open(A.out, 'w').write(','.join(vs) + '\n' + str(p) + '\n' + body.rstrip(',') + ',\n' + ',\n'.join(extra) + '\n')
print('fixed', fix, 'free', avars[:A.free])
