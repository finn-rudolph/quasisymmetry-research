"""M159 referee: one-orbit test for the radial family at p_v, p_u through the four-jet (mod p, random points).
I(z) = (sum_k z^k P_k) + m^5 at a general position direction; at z = 1 it is the actual system there.
(a) orbit dimension (rank of xi -> (xi(P_i) mod I)_i, xi in m*Der, xi(h) in (h)) at I0 and at I(1);
(b) is the radial velocity d/dz I(z)|_{z=1} = (sum_k k P_k)_i in the tangent space of the orbit at I(1)?
If (b) holds at generic z and the two orbit dimensions agree, the curve z -> I(z) lies in one orbit of the group of
h-preserving automorphisms of R/m^5 fixing p, and I0 (in its closure, same dimension) lies in that orbit.
Negative control: the truncated family P0 + z^3 P3 (zero profile), whose dims differ.
Usage: orbit_check.py <dir with rows.pkl> [prime-index]"""
import pickle
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import ref_check as RC  # noqa: E402


def test(P0, F, dF, p):
    Q0 = RC.Quot(P0, p)
    V0, _ = RC.vf_images(P0, Q0, p, True)
    Q1 = RC.Quot(F, p)
    V1, _ = RC.vf_images(F, Q1, p, True)
    tgt = []
    for f in dF:
        tgt += Q1.red(f)
    r0, _ = RC.in_rowspace(V0, [0] * len(V0[0]), p)
    r1, ok = RC.in_rowspace(V1, tgt, p)
    return r0, r1, ok, RC.dims(F, p)


if __name__ == "__main__":
    with open(sys.argv[1] + "/rows.pkl", "rb") as f:
        rows = pickle.load(f)
    pi = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    p = RC.PRIMES[pi]
    rng = random.Random(777 + pi)
    q = lambda: rng.randint(2, p - 2)
    pos = (q(), q(), q())
    rnd = [q() for _ in RC.PROF]
    g4 = list(rnd)
    g4[RC.jF] = 4
    for centre in ("v", "u"):
        for label, prof in (("random", rnd), ("zero", [0] * 13), ("omF=4", g4)):
            L = RC.local(rows, centre, pos, prof, p)
            P0 = [l.get(0, {}) for l in L]
            F = [RC.add(*l.values(), p=p) for l in L]
            dF = [RC.add(*({m: k * x % p for m, x in f.items()} for k, f in l.items()), p=p) for l in L]
            r0, r1, ok, dm = test(P0, F, dF, p)
            print(f"[{label}] p_{centre} prime {p}: orbit dim at I0 {r0}, at I(1) {r1}; d/dz I(z) tangent to orbit: {ok}; dims I(1) {dm}", flush=True)
            if label == "zero":
                F3 = [RC.add(P0[i], L[i].get(3, {}), p=p) for i in range(24)]
                dF3 = [{m: 3 * x % p for m, x in L[i].get(3, {}).items()} for i in range(24)]
                r0, r1, ok, dm = test(P0, F3, dF3, p)
                print(f"   control P0 + z^3 P3: orbit dim at I0 {r0}, at I_tr(1) {r1}; tangent: {ok}; dims {dm}", flush=True)
