"""M138: does every kappa-homogenised generator of a core have only even kappa exponents?  Then (I^h)_D's kappa-odd
block is kappa times the kappa-even block at D - 1 (rows: odd multipliers = kappa * even multipliers of degree D - 1),
so a probe needs the even block only and K_D(odd) = kappa K_{D-1}(even).  usage: kparity.py CORE.pkl [--w ...]"""
import sys, pickle, argparse
ap = argparse.ArgumentParser(); ap.add_argument('core')
ap.add_argument('--w', default='s1v=3,s2v=5,nr2=2,nr3=4,nr4=6,nr5=8,nr6=10,nr7=12,ni2=3,ni3=5,ni4=7,ni5=9,ni6=11,ni7=13,t=1,u=1,v=1')
a = ap.parse_args()
C = pickle.load(open(a.core, 'rb')); P = C['p']
W = dict((kv.split('=')[0], int(kv.split('=')[1])) for kv in a.w.split(','))
w = [W[x] for x in C['names']]
odd = 0
for poly in C['polys']:
    ds = [sum(x * y for x, y in zip(e, w)) for e, c in poly.items() if c % P]
    top = max(ds)
    odd += any((top - d) % 2 for d in ds)
print('%s: %d generators, %d with an odd kappa exponent' % (a.core, len(C['polys']), odd))
