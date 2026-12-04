"""T1: two_step.md formula (2) on random polynomial fields B (generic point):
dim V_n - dim W_n(3-jets) = n + 9 for n >= 6, and W_n -> 6 (Killing) eventually."""
import sys, json, random, time
sys.path.insert(0, 'swarm/X79/review/core')
from vjet import Ring, dims
p = int(sys.argv[1]) if len(sys.argv) > 1 else 40009
nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 11
for seed in (1, 2):
    rng = random.Random(seed)
    R = Ring(nmax, p)
    B = []
    for i in range(3):
        b = R.zero()
        for k in range(R.n):
            if R.deg[k] <= 3:
                b[k] = rng.randrange(p)
        B.append(b)
    for n in range(3, nmax + 1):
        t = time.time()
        d = dims(B, R, n, ks=(1, 2, 3))
        d.update(seed=seed, p=p, nplus9=n + 9, sec=round(time.time() - t, 1))
        print(json.dumps(d), flush=True)
