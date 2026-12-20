"""Negative control for jet126.py: P* with lGG -> lGG + 1 (mod p) and a random Fix point: the e03/e12 rows must not vanish."""
import random
import jet126 as J6
for p in J6.PRIMES:
    ii, init, cv, lab = J6.pstar_point(p)
    R = J6.Ring(p, ii)
    cv2 = dict(cv); cv2['lGG'] = (cv2['lGG'] + 1) % p
    base, cv2 = J6.run(R, init, cv2, lab, solve_level4=False)
    G, C = J6.build(R, base, cv2)
    _, vals, labels = J6.rows_of(R, G, C)
    print('p = %d, P* with lGG + 1: nonzero rows %d of %d, first %s' % (p, sum(1 for v in vals if v), len(vals), [l for v, l in zip(vals, labels) if v][:4]))
    rnd = random.Random(p)
    init3 = dict(K0=1, Kb0=1, g0=rnd.randrange(1, p), gb0=rnd.randrange(1, p), q=[rnd.randrange(1, p), rnd.randrange(1, p)], qb=[rnd.randrange(1, p), rnd.randrange(1, p)])
    cv3 = {c: rnd.randrange(1, p) for c in J6.CN}
    base, cv3 = J6.run(R, init3, cv3, 'random', solve_level4=False)
    G, C = J6.build(R, base, cv3)
    _, vals, labels = J6.rows_of(R, G, C)
    print('p = %d, random point: nonzero rows %d of %d' % (p, sum(1 for v in vals if v), len(vals)))
