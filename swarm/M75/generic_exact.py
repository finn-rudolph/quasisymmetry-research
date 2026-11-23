# Last updated 2026-11-23 03:15 by M75 (Claude Fable 5.2)
"""M75 route 1: the generic statement on X41's chart, exact over Q, by linear algebra over Q[r, z, A2] only.

For m = 1, 2, 3: eliminations of macelim.py in which U_m is eliminated LAST end in the row 'U_m = 0' (after content
removal). At a kernel point over b = (r, z, A2) at which no removed non-unit content factor vanishes, that row holds,
so U_m = 0. Hence kernel vectors with U_m != 0 lie over V(prod C_s) for EVERY such elimination s. If the content sets
C_s (s = the pivot orders tried) have no common irreducible factor that involves A2, then for (r, z) off a proper closed
subset of the chart (the common A2-free factors, and the projections of the pairwise intersections of coprime factors)
no background carries a kernel vector with U_m != 0. All three m: generic injectivity of the v_s0 = 0 half of J11 at
EVERY background, exact over Q (relative to X41's reduction and qexp).
usage: generic_exact.py [seed,seed,...]   (seeds of macelim.py)"""
import sys, json
sys.path.insert(0, 'swarm/M75')
import macelim
SEEDS = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else [0, 1, 11, 12]
out = {}
for m, perms in ((1, ('321', '231')), (2, ('312', '132')), (3, ('123', '213'))):
    common = None; runs = []
    for perm in perms:
        for seed in SEEDS:
            R = macelim.run(11, perm, seed, verbose=False)
            ok = R['full'] and R['diag'][-1] == ('1*U%d' % m, [])
            C = R['contents']
            a2 = {s for s, f in C.items() if f.degrees()[2]}
            runs.append((perm, seed, ok, len(C), len(a2)))
            if not ok: continue
            common = set(C) if common is None else common & set(C)
            ca2 = {s for s in common if s in a2}
            print('m=%d perm=%s seed=%d: last row U%d = 0: %s; %d content factors (%d with A2); common so far: %d (%d with A2)' % (
                m, perm, seed, m, ok, len(C), len(a2), len(common), len(ca2)), flush=True)
    ca2 = sorted(s for s in common if 'A2' in s)
    free = sorted(s for s in common if 'A2' not in s)
    print('==> m=%d: common content factors with A2: %d %s; common A2-free factors: %s' % (m, len(ca2), [s[:60] for s in ca2], free), flush=True)
    out[m] = {'runs': runs, 'common_with_A2': ca2, 'common_A2_free': free}
json.dump(out, open('swarm/M75/runs/generic_exact.json', 'w'), indent=1)
print('GENERIC STATEMENT (exact over Q): %s' % ('PROVED: no common A2-dependent content factor for m = 1, 2, 3' if all(not out[m]['common_with_A2'] for m in out) else 'not proved by these pivot orders'))
