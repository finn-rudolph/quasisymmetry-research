"""M138: exact Macaulay sizes of the kappa-EVEN block (the only one needed: every generator is even in kappa) of a
core60 pickle at weighted degrees D1..D2: columns = monomials of weighted degree D with an even kappa exponent; rows =
multiplier monomials (even kappa exponent) times generators; the dense-block bound min(rows, cols) * cols * 4 B
(32-bit probe) and rows * cols * 4 B.  usage: sizes_even.py CORE.pkl D1 D2 [--w ...]"""
import sys, pickle, argparse
ap = argparse.ArgumentParser(); ap.add_argument('core'); ap.add_argument('D1', type=int); ap.add_argument('D2', type=int)
ap.add_argument('--w', default='s1v=3,s2v=5,nr2=2,nr3=4,nr4=6,nr5=8,nr6=10,nr7=12,ni2=3,ni3=5,ni4=7,ni5=9,ni6=11,ni7=13,t=1,u=1,v=1')
a = ap.parse_args()
C = pickle.load(open(a.core, 'rb')); P = C['p']
W = dict((kv.split('=')[0], int(kv.split('=')[1])) for kv in a.w.split(','))
w = [W[x] for x in C['names']]
tops = [max(sum(x * y for x, y in zip(e, w)) for e, c in poly.items() if c % P) for poly in C['polys']]
Dm = a.D2
cnt = [1] + [0] * Dm                      # monomials in the core's variables (no kappa) by weighted degree
for wi in w:
    for d in range(wi, Dm + 1):
        cnt[d] += cnt[d - wi]
even = [sum(cnt[d - 2 * j] for j in range(d // 2 + 1)) for d in range(Dm + 1)]   # times kappa^(2j)
print('%s: %d generators, tops %d..%d' % (a.core, len(tops), min(tops), max(tops)))
for D in range(a.D1, a.D2 + 1):
    cols = even[D]; rows = sum(even[D - t] for t in tops if t <= D)
    print('D %d even block: columns %d, rows %d; dense <= min(r,c) x c x 4 B = %.0f GB; r x c x 4 B = %.0f GB'
          % (D, cols, rows, min(rows, cols) * cols * 4 / 2**30, rows * cols * 4 / 2**30))
