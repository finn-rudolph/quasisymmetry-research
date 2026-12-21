"""M277. The parts of X162's rows (free shear + kernels ker_1, ker_2) that contain the pairs.
Run: swarm/sw run M277 swarm/M277/pair_parts.py > swarm/M277/pair_parts.txt
Used for the harmonic-separation argument in pairs.md: where a pair's frequency is not a multiple of 2 om on a
conic, its linear part in a row must vanish separately.
"""
import sys
sys.path.insert(0, "swarm/X162")
import cartesian as C

orig = C.data


def data_mixed(top, plateau):
    S, beta, I, G, om = orig(top, False)
    g, u, v = C.g, C.u, C.v
    beta = dict(beta)
    beta[1] = beta[1] + g['a'] * u + g['b'] * v
    beta[2] = beta[2] + g['c'] * (u * u - v * v) + 2 * g['d'] * u * v
    return S, beta, I, G, om


C.data = data_mixed
rows = C.raw(top=4, plateau=False)
names = C.names
idx = {s: i for i, s in enumerate(names)}


def part(f, has, hasnot=()):
    d = {mon: c for mon, c in f.to_dict().items()
         if all(mon[idx[s]] > 0 for s in has) and all(mon[idx[s]] == 0 for s in hasnot)}
    return C.ring.from_dict(d)


for key in ("Q2", "C32", "Q3"):
    f = rows[key]
    print(f"== {key}: {len(f)} terms")
    for s in "abcd":
        g_ = part(f, [s])
        txt = str(g_)
        print(f"   terms containing {s}: {len(g_)}" + (f" :: {txt[:1500]}" if len(g_) else ""))
    both = part(f, ["j2"])
    mixed = [mon for mon in both.to_dict() if any(mon[idx[s]] for s in "abcd")]
    print(f"   terms with j2: {len(both)}; of these with a pair variable: {len(mixed)}")
    quad = [mon for mon in f.to_dict() if sum(int(mon[idx[s]]) for s in "abcd") >= 2]
    print(f"   terms of degree >= 2 in the pair variables: {len(quad)}",
          sorted({tuple(int(mon[idx[s]]) for s in "abcd") for mon in quad}))
