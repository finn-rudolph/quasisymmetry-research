"""M67: how often is the stage-9 fibre of CORE10 not of vdim 536 mod p?  Random points of the census half
(h0 in 1..(p-1)/2, g0 s0 != 0), msolve -g 1 on core[0..4] (with the h0 g0 s0 guard), histogram of vdim, split by
the four known drop planes.  Context for the census hits with vdim != 536.
usage: swarm/sw run M67 swarm/M67/prior/s9_vdim_sample.py p N seed WORKDIR"""
import sys, os, random, collections
p, N, seed, work = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
sys.argv = ['i24_census.py', str(p), '1', work]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i24_census as C
rnd = random.Random(seed)
pts = set()
while len(pts) < N:
    pts.add((rnd.randrange(1, (p - 1) // 2 + 1), rnd.randrange(1, p), rnd.randrange(1, p)))
hist = collections.Counter()
for pt in sorted(pts):
    st, vd = C.ms(C.spec(pt), (0, 1, 2, 3, 4), pt, 's9')
    hist[(vd, 'drop' if C.drops(pt) else 'off')] += 1
print('p = %d, %d random points (seed %d): (stage-9 vdim, on a drop plane?) -> count' % (p, N, seed))
for k in sorted(hist, key=lambda k: (k[1], -(k[0] or 0))):
    print('  ', k, hist[k])
