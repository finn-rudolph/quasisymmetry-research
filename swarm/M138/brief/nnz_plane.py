"""M138 brief writer: Macaulay sizes of X69's dense probe on the generic plane (core_plane.pkl, spec 3:1:5:2:7:4),
including the number of nonzeros of the sparse input (24 bytes each in probe_core.py's file), both parities together.
usage: nnz_plane.py CORE.pkl D1 D2"""
import sys, pickle
C = pickle.load(open(sys.argv[1], 'rb'))
W = {'s1v': 3, 'nr2': 2, 'nr3': 4, 'ni2': 3, 'ni3': 5, 't': 1, 'u': 1}
w = [W[x] for x in C['names']] + [1]          # + kappa
gens = []
for poly in C['polys']:
    ds = [sum(x * y for x, y in zip(e, w)) for e in poly]
    gens.append((max(ds), len(poly)))
Dmax = int(sys.argv[3]) if len(sys.argv) > 3 else int(sys.argv[2])
cnt = [1] + [0] * Dmax                          # number of monomials of each weighted degree
for wi in w:
    for d in range(wi, Dmax + 1):
        cnt[d] += cnt[d - wi]
for D in range(int(sys.argv[2]), Dmax + 1):
    rows = sum(cnt[D - top] for top, n in gens if top <= D)
    nnz = sum(cnt[D - top] * n for top, n in gens if top <= D)
    print('D %d: columns %d, rows %d, nonzeros %.3g (sparse input %.1f GB at 24 B), dense rows x cols / 4 at 4 B %.1f GB'
          % (D, cnt[D], rows, nnz, nnz * 24 / 2**30, rows * cnt[D] / 4 * 4 / 2**30))
