"""M159 brief: the m-adic Hilbert function of hT_n (= R/((I+m^(n+1)):h) at p_v, p_u), n = 6, at a random position and
three profiles (random, zero, omF = 4), mod 2^61-1. dim of h m^j T_n for j = 0..n; differences = Hilbert function.
Curvilinear length 7 would read 1,1,1,1,1,1,1. Usage: hmodule.py <rowdir> [seed]
"""
import random
import sys
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import radial_jets as RJ  # noqa: E402

n = 6
RJ.N = n
RJ.COLS = sorted((e for e in product(range(n + 1), repeat=4) if sum(e) <= n), key=lambda e: (sum(e), e))
RJ.IDX = {m: j for j, m in enumerate(RJ.COLS)}

if __name__ == "__main__":
    rows = [RJ.load(sys.argv[1], i) for i in range(24)]
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    rng = random.Random(seed)
    P = RJ.P
    q = lambda: (rng.randint(1, 97) * pow(rng.randint(1, 89), P - 2, P)) % P
    pos = (1, q(), q())
    rnd = [q() for _ in RJ.PROF]
    g0 = list(rnd)
    g0[RJ.PROF.index("omF")] = 4
    for label, prof in (("random", rnd), ("zero", [0] * 13), ("omF=4", g0)):
        for centre in ("v", "u"):
            fs = []
            for i, R in enumerate(rows):
                p0, pp = RJ.evaluate(i, R, centre, pos, prof)
                f = {m: (p0.get(m, 0) + pp.get(m, 0)) % P for m in set(p0) | set(pp)}
                fs.append({m: v for m, v in f.items() if v})
            base = RJ.multiples(fs)
            r0 = RJ.rank(base)
            dims = []
            for j in range(n + 1):
                gens = [{(*al[:3], al[3] + 1): 1} for al in RJ.COLS if sum(al) >= j and sum(al) + 1 <= n]
                dims.append(RJ.rank(base + gens) - r0)
            hf = [dims[j] - (dims[j + 1] if j + 1 < len(dims) else 0) for j in range(len(dims))]
            print(f"profile {label}, p_{centre}: dim T_{n} = {len(RJ.COLS) - r0}; dim h m^j T_{n}, j=0..{n}: {dims}; "
                  f"Hilbert function of hT_{n}: {hf}", flush=True)
