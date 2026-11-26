"""M101 prior-art check, test 5c (exact mod p, M40's engine via m63lib/m96lib): is the guard of test 5b,
G0 = e3_1 - 3 e3_2 + 20 h e3_3, M63's Omega_0 (Omega at s = 0, m96lib's formula) up to the factor -13440 h?
At every orbit of degree <= maxdeg of slices (h, g, 0) mod p: prints whether Omega_0 + 13440 h G0 = 0.
usage (repository root): swarm/sw run M101 swarm/M101/prior/s0_guard_omega.py p maxdeg h g [h g ...]
Last updated 2026-11-26 13:40 by the prior-art checker of M101 (Claude Opus 5.5)
"""
import sys, os
sys.path.insert(0, os.path.join(os.getcwd(), 'swarm', 'M96'))
import m96lib as m  # noqa: E402
from m96lib import L  # noqa: E402

p, maxdeg = int(sys.argv[1]), int(sys.argv[2])
hg = [int(x) % p for x in sys.argv[3:]]
ok = True
for h, g in [(hg[2 * i], hg[2 * i + 1]) for i in range(len(hg) // 2)]:
    sl = L.Slice(p, str(h), str(g), '0', verbose=True)
    cx = m.Ctx(sl)
    for ob in sorted(sl.orbits, key=lambda o: o.deg):
        if ob.deg > maxdeg or ob.coords is None:
            continue
        K = ob.K
        J = cx.jet(ob)
        v0 = J['v0']
        G0 = v0['e3_1'] - K(3) * v0['e3_2'] + K(20 * h) * v0['e3_3']
        same = (J['Om'] + K(13440 * h) * G0).is_zero()
        ok &= same
        print('  (%d,%d,0) orbit deg %d: Omega_0 = -13440 h G0: %s; G0 zero: %s; q = -2 e3_3: %s'
              % (h, g, ob.deg, same, G0.is_zero(), (J['q'] + K(2) * v0['e3_3']).is_zero()), flush=True)
print('Omega_0 = -13440 h (e3_1 - 3 e3_2 + 20 h e3_3) at every orbit tested: %s' % ok)
sys.exit(0 if ok else 3)
