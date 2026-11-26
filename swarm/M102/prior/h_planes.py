"""M102: are M96's rational H points (swarm/M96/runs/tally.txt) on the loci that X38's three sections share on M69's
lines (h, s, g, g - 2h, g + 4h; Fq = 48 g s - (g - 8h)(g + 14h) for degasc/degasc_r7 only)? If pi(H) lay in their
union, the norm of det S could divide every section's denominator; a single H point off the union excludes that.
usage: python swarm/M102/prior/h_planes.py
Last updated 2026-11-26 13:14 by the M102 prior-art check (Claude Opus 5.5)
"""
H = {11: [(2, 2, 3), (3, 3, 4), (3, 5, 9), (4, 1, 1), (5, 3, 6), (6, 3, 1), (7, 5, 9), (7, 10, 2), (7, 10, 10),
          (8, 2, 10), (8, 5, 2)],
     13: [(1, 1, 1), (4, 7, 10), (7, 7, 8), (7, 10, 10), (8, 3, 6), (9, 2, 3), (11, 8, 8)],
     43: [(23, 26, 11)], 53: [(1, 3, 39)]}
off = 0
for p, pts in H.items():
    for h, g, s in pts:
        v = dict(h=h % p, s=s % p, g=g % p, g_2h=(g - 2 * h) % p, g4h=(g + 4 * h) % p,
                 Fq=(48 * g * s - (g - 8 * h) * (g + 14 * h)) % p)
        z = [k for k, x in v.items() if x == 0]
        off += not [k for k in z if k != 'Fq']
        print('p=%d (%d,%d,%d): zero among h, s, g, g-2h, g+4h, Fq: %s' % (p, h, g, s, z or 'none'))
print('H points off the union of the planes h, s, g, g - 2h, g + 4h: %d of %d' % (off, sum(map(len, H.values()))))
