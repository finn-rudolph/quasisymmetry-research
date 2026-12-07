"""M159 referee: negative control. Random coefficients on the supports of the depth-3 / depth-6 layers (zero profile):
first-order contact triviality at I0 must fail, and the orbit dimension at the perturbed ideal must differ.
Usage: control.py <dir with rows.pkl>"""
import pickle, random, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import ref_check as RC
import orbit_check as OC
rows = pickle.load(open(sys.argv[1] + "/rows.pkl", "rb"))
p = RC.PRIMES[0]; rng = random.Random(99); q = lambda: rng.randint(2, p - 2)
pos = (q(), q(), q())
for centre in ("v",):
    L = RC.local(rows, centre, pos, [0] * 13, p)
    P0 = [l.get(0, {}) for l in L]
    for k in (3, 6):
        R = [{m: q() for m in L[i].get(k, {})} for i in range(24)]
        F = [RC.add(P0[i], R[i], p=p) for i in range(24)]
        dF = [{m: k * x % p for m, x in R[i].items()} for i in range(24)]
        print("control random coefficients on the support of depth", k, OC.test(P0, F, dF, p))
        # random coefficients, family P0 + z^k R: first-order triviality at I0?
        Q = RC.Quot(P0, p); V, _ = RC.vf_images(P0, Q, p, True)
        tgt = []
        for f in R: tgt += Q.red(f)
        print("   first-order trivial at I0:", RC.in_rowspace(V, tgt, p))
